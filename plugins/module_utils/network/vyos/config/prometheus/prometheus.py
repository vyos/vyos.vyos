# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos_prometheus config file.
It is in this file where the current configuration (as dict)
is compared to the provided configuration (as dict) and the command set
necessary to bring the current configuration to its desired end-state is
created.
"""

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module import (
    ResourceModule,
)
from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.utils import (
    dict_merge,
    get_from_dict,
)

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.facts import Facts
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.prometheus import (
    PrometheusTemplate,
)


EXPORTERS = ("node_exporter", "frr_exporter", "blackbox_exporter", "vpp_exporter")
MODULES = ("dns", "icmp")
# list-valued options: compared one item at a time
LIST_PARSERS = (
    "node_exporter.listen_addresses",
    "frr_exporter.listen_addresses",
    "frr_exporter.collector.ospf_instances",
    "blackbox_exporter.listen_addresses",
    "vpp_exporter.stat_groups",
)


class Prometheus(ResourceModule):
    """
    The vyos_prometheus config class
    """

    def __init__(self, module):
        super(Prometheus, self).__init__(
            empty_fact_val={},
            facts_module=Facts(module),
            module=module,
            resource="prometheus",
            tmplt=PrometheusTemplate(),
        )
        # parser groups come from the template: <exporter>.<option> for an exporter,
        # blackbox_exporter.<dns|icmp>.<option> for one blackbox module
        names = [p["name"] for p in PrometheusTemplate.PARSERS]
        module_prefixes = tuple("blackbox_exporter.%s" % m for m in MODULES)
        self.exporter_parsers = {
            e: [
                n
                for n in names
                if n.startswith(e + ".")
                and not n.startswith(module_prefixes)
                and n not in LIST_PARSERS
            ]
            for e in EXPORTERS
        }
        self.list_parsers = {
            e: [n for n in LIST_PARSERS if n.startswith(e + ".")] for e in EXPORTERS
        }
        self.module_parsers = {
            m: [n for n in names if n.startswith("blackbox_exporter.%s." % m)] for m in MODULES
        }

    def execute_module(self):
        """Execute the module

        :rtype: A dictionary
        :returns: The result from module execution
        """
        if self.state not in ["parsed", "gathered"]:
            self.generate_commands()
            self.run_commands()
        return self.result

    def generate_commands(self):
        """Generate configuration commands to send based on
        want, have and desired state.
        """
        want = self.want or {}
        have = self.have or {}

        if self.state == "deleted":
            # the Prometheus configuration is a single resource: deleted removes all of it
            if have:
                self.commands.append("delete service monitoring prometheus")
            return

        # replaced and overridden both replace the whole Prometheus configuration
        merge = self.state in ("merged", "rendered")
        for exporter in EXPORTERS:
            self._compare_exporter(exporter, want.get(exporter), have.get(exporter), merge)

    def _compare_exporter(self, exporter, want, have, merge):
        """Compare one exporter; enable false, or omitting it when replacing, deletes it."""
        if want is None or want.get("enable") is False:
            if have and (want is not None or not merge):
                self.addcmd({}, exporter, True)
            return
        first = len(self.commands)
        wfull = {exporter: dict_merge(have, want) if merge and have else want}
        hfull = {exporter: have or {}}
        self.compare(parsers=self.exporter_parsers[exporter], want=wfull, have=hfull)
        for parser in self.list_parsers[exporter]:
            self._compare_list(parser, wfull, hfull, merge)
        if exporter == "blackbox_exporter":
            for kind in MODULES:
                self._compare_modules(kind, want, have or {}, merge)
        if have is None and len(self.commands) == first:
            # a new exporter whose options render nothing still needs its node
            self.addcmd({}, exporter, False)

    def _compare_list(self, parser, want, have, merge):
        """Compare a list-valued option one item at a time."""
        wanted = set(get_from_dict(want, parser) or [])
        existing = set(get_from_dict(have, parser) or [])
        for item in sorted(wanted - existing, key=str):
            self.addcmd(self._nest(parser, item), parser, False)
        if not merge:
            for item in sorted(existing - wanted, key=str):
                self.addcmd(self._nest(parser, item), parser, True)

    def _compare_modules(self, kind, want, have, merge):
        """Compare the blackbox modules of one kind, one module at a time by name."""
        node = "blackbox_exporter." + kind
        wants = self._index_modules(kind, (want.get("modules") or {}).get(kind) or [])
        haves = {m["name"]: m for m in (have.get("modules") or {}).get(kind) or []}
        for name, wentry in sorted(wants.items()):
            hentry = haves.get(name)
            first = len(self.commands)
            self.compare(
                parsers=self.module_parsers[kind],
                want=dict_merge(hentry, wentry) if merge and hentry else wentry,
                have=hentry or {"name": name},
            )
            if hentry is None and len(self.commands) == first:
                # a new module whose options render nothing still needs its node
                self.addcmd({"name": name}, node, False)
        if not merge:
            for name in sorted(set(haves) - set(wants)):
                self.addcmd({"name": name}, node, True)

    def _index_modules(self, kind, entries):
        """Index the requested modules of one kind by name; empty or repeated names fail."""
        index = {}
        for entry in entries:
            name = entry.get("name")
            if not name:
                self._module.fail_json(
                    msg="blackbox_exporter modules %s: every entry needs a non-empty name" % kind,
                )
            if name in index:
                self._module.fail_json(
                    msg="blackbox_exporter modules %s: name %s is given more than once"
                    % (kind, name),
                )
            index[name] = entry
        return index

    @staticmethod
    def _nest(path, value):
        """{a: {b: value}} for the dotted path a.b."""
        data = value
        for part in reversed(path.split(".")):
            data = {part: data}
        return data
