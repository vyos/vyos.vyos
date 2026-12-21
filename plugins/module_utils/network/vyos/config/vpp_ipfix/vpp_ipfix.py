# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos_vpp_ipfix config file.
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
)

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.facts import Facts
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.vpp_ipfix import (
    Vpp_ipfixTemplate,
)


class Vpp_ipfix(ResourceModule):
    """
    The vyos_vpp_ipfix config class
    """

    def __init__(self, module):
        super(Vpp_ipfix, self).__init__(
            empty_fact_val={},
            facts_module=Facts(module),
            module=module,
            resource="vpp_ipfix",
            tmplt=Vpp_ipfixTemplate(),
        )
        self.parsers = ["active_timeout", "inactive_timeout"]
        self.collector_parsers = [
            "collector.port",
            "collector.path_mtu",
            "collector.source_address",
            "collector.template_interval",
            "collector.udp_checksum",
        ]
        self.interface_parsers = ["interface.direction", "interface.flow_variant"]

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
            # vpp ipfix is a single configuration: deleted removes all of it
            if have:
                self.commands.append("delete vpp ipfix")
            return

        # replaced and overridden both replace the whole ipfix configuration
        merge = self.state in ("merged", "rendered")
        self.compare(
            parsers=self.parsers,
            want=dict_merge(have, want) if merge else want,
            have=have,
        )
        self._compare_records(want, have, merge)
        self._compare_entities("collector", "collectors", "address", want, have, merge)
        self._compare_entities("interface", "interfaces", "name", want, have, merge)

    def _compare_records(self, want, have, merge):
        wantr = set(want.get("flowprobe_record") or [])
        haver = set(have.get("flowprobe_record") or [])
        for value in sorted(wantr - haver):
            self.addcmd({"flowprobe_record": value}, "flowprobe_record", False)
        if not merge:
            for value in sorted(haver - wantr):
                self.addcmd({"flowprobe_record": value}, "flowprobe_record", True)

    def _compare_entities(self, node, key, ident, want, have, merge):
        """Compare collectors or interfaces, one entry at a time by address or name."""
        parsers = self.collector_parsers if node == "collector" else self.interface_parsers
        wants = {item[ident]: item for item in want.get(key) or []}
        haves = {item[ident]: item for item in have.get(key) or []}
        for name, wentry in sorted(wants.items()):
            hentry = haves.get(name)
            first = len(self.commands)
            self.compare(
                parsers=parsers,
                want=dict_merge(hentry, wentry) if merge and hentry else wentry,
                have=hentry or {ident: name},
            )
            if hentry is None and len(self.commands) == first:
                # a new entry whose options render nothing (none given, or only
                # udp_checksum false) still needs its node
                self.addcmd({ident: name}, node, False)
        if not merge:
            for name in sorted(set(haves) - set(wants)):
                self.addcmd({ident: name}, node, True)
