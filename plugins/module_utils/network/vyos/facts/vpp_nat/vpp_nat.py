# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos vpp_nat fact class
It is in this file the configuration is collected from the device
for a given resource, parsed, and the facts tree is populated
based on the configuration.
"""

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common import utils

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.vpp_nat.vpp_nat import (
    Vpp_natArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.vpp_nat import (
    Vpp_natTemplate,
)


def _rules(section):
    """The rules of a section, keyed by number while parsing, as a list sorted by number."""
    return sorted((section or {}).values(), key=lambda rule: int(rule["number"]))


class Vpp_natFacts(object):
    """The vyos vpp_nat facts class"""

    def __init__(self, module, subspec="config", options="options"):
        self._module = module
        self.argument_spec = Vpp_natArgs.argument_spec

    def get_device_data(self, connection):
        return connection.get("show configuration commands | grep 'vpp nat'")

    def populate_facts(self, connection, ansible_facts, data=None):
        """Populate the facts for Vpp_nat network resource
        :param connection: the device connection
        :param ansible_facts: Facts dictionary
        :param data: previously collected conf
        :rtype: dictionary
        :returns: facts
        """
        if not data:
            data = self.get_device_data(connection)

        lines = [line.replace("'", "") for line in data.splitlines()]
        objs = Vpp_natTemplate(lines=lines, module=self._module).parse()

        cgnat = objs.get("cgnat")
        if cgnat:
            interfaces = cgnat.get("interfaces") or {}
            for side in ("inside", "outside"):
                if side in interfaces:
                    interfaces[side] = sorted(interfaces[side].values())
            if "rules" in cgnat:
                cgnat["rules"] = _rules(cgnat["rules"])
            exclude = cgnat.get("exclude") or {}
            if "rules" in exclude:
                exclude["rules"] = _rules(exclude["rules"])

        facts = {"vpp_nat": {}}
        if objs:
            params = utils.validate_config(self.argument_spec, {"config": objs})
            facts["vpp_nat"] = utils.remove_empties(params["config"])

        ansible_facts["ansible_network_resources"].update(facts)
        return ansible_facts
