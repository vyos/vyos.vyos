#
# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
#

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos_vpp_nat config file.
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
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.vpp_nat import (
    Vpp_natTemplate,
)


# the NAT sections under vpp nat, each with its interface lists and its numbered rule sets
SECTIONS = ("cgnat",)
LISTS = {"cgnat": ("interfaces.inside", "interfaces.outside")}
RULE_SETS = {"cgnat": ("rules", "exclude.rules")}


def _by_number(rules):
    return {rule["number"]: rule for rule in rules or []}


class Vpp_nat(ResourceModule):
    """
    The vyos_vpp_nat config class
    """

    def __init__(self, module):
        super(Vpp_nat, self).__init__(
            empty_fact_val={},
            facts_module=Facts(module),
            module=module,
            resource="vpp_nat",
            tmplt=Vpp_natTemplate(),
        )
        # parser groups come from the template names: <section>.<list> for an interface
        # list, <section>.<rule set>.<option> for a rule option, the rest of a section's
        # parsers are its single values (timeouts)
        names = [p["name"] for p in Vpp_natTemplate.PARSERS]
        self.rule_parsers = {}
        self.scalar_parsers = {}
        for section in SECTIONS:
            rule_nodes = ["%s.%s" % (section, path) for path in RULE_SETS[section]]
            lists = ["%s.%s" % (section, path) for path in LISTS[section]]
            for node in rule_nodes:
                depth = node.count(".") + 1
                self.rule_parsers[node] = [
                    n for n in names if n.startswith(node + ".") and n.count(".") == depth
                ]
            self.scalar_parsers[section] = [
                n
                for n in names
                if n.startswith(section + ".")
                and n not in lists
                and n not in rule_nodes
                and not any(n.startswith(node + ".") for node in rule_nodes)
            ]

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
            self._deleted(want, have)
            return

        self._validate_descriptions(want)
        merge = self.state in ("merged", "rendered")
        for section in SECTIONS:
            wsec, hsec = want.get(section), have.get(section)
            if wsec is None:
                # overridden replaces all of vpp nat: a section not given is deleted
                if self.state == "overridden" and hsec:
                    self.commands.append("delete vpp nat " + section.replace("_", "-"))
                continue
            self._compare_section(section, wsec, hsec or {}, merge)

    def _deleted(self, want, have):
        """Delete the given sections, or all of vpp nat without config.

        A section given empty (cgnat: {}) is dropped from want, so the sections to delete
        are read from the validated parameters, where a given section is a dict and an
        omitted one is None. Config given without any section deletes nothing."""
        config = self._module.params.get("config")
        if config is None:
            if have:
                self.commands.append("delete vpp nat")
            return
        for section in SECTIONS:
            if config.get(section) is not None and have.get(section):
                self.commands.append("delete vpp nat " + section.replace("_", "-"))

    def _validate_descriptions(self, want):
        """Descriptions are rendered single-quoted, so a value containing a single quote
        leaves the quote unclosed and the CLI waits for more input. VyOS does not accept
        the character in values either: fail before building any command."""
        bad = []
        for section in SECTIONS:
            for path in RULE_SETS[section]:
                for rule in get_from_dict(want.get(section) or {}, path) or []:
                    value = rule.get("description")
                    if value and "'" in value:
                        bad.append(value)
        if bad:
            self._module.fail_json(
                msg="descriptions containing a single quote cannot be rendered, and VyOS "
                "does not accept the character in values: %s" % ", ".join(repr(v) for v in bad),
            )

    def _compare_section(self, section, want, have, merge):
        """Compare one NAT section: its single values, interface lists and rule sets."""
        wfull = {section: dict_merge(have, want) if merge and have else want}
        hfull = {section: have}
        self.compare(parsers=self.scalar_parsers[section], want=wfull, have=hfull)
        for path in LISTS[section]:
            self._compare_list("%s.%s" % (section, path), wfull, hfull, merge)
        for path in RULE_SETS[section]:
            self._compare_rules(
                "%s.%s" % (section, path),
                get_from_dict(want, path),
                get_from_dict(have, path),
                merge,
            )

    def _compare_list(self, parser, want, have, merge):
        """Compare a list-valued option one item at a time."""
        wanted = set(get_from_dict(want, parser) or [])
        existing = set(get_from_dict(have, parser) or [])
        for item in sorted(wanted - existing):
            self.addcmd(self._nest(parser, item), parser, False)
        if not merge:
            for item in sorted(existing - wanted):
                self.addcmd(self._nest(parser, item), parser, True)

    def _compare_rules(self, node, wrules, hrules, merge):
        """Compare one numbered rule set, one rule at a time."""
        wanted, existing = _by_number(wrules), _by_number(hrules)
        for number, wrule in sorted(wanted.items()):
            hrule = existing.get(number)
            first = len(self.commands)
            self.compare(
                parsers=self.rule_parsers[node],
                want=dict_merge(hrule, wrule) if merge and hrule else wrule,
                have=hrule or {"number": number},
            )
            if hrule is None and len(self.commands) == first:
                # a new rule whose options render nothing still needs its node
                self.addcmd({"number": number}, node, False)
        if not merge:
            for number in sorted(set(existing) - set(wanted)):
                self.addcmd({"number": number}, node, True)

    @staticmethod
    def _nest(path, value):
        """{a: {b: value}} for the dotted path a.b."""
        data = value
        for part in reversed(path.split(".")):
            data = {part: data}
        return data
