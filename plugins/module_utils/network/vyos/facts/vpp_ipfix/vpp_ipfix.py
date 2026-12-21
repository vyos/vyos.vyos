# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos vpp_ipfix fact class
It is in this file the configuration is collected from the device
for a given resource, parsed, and the facts tree is populated
based on the configuration.
"""

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common import utils

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.vpp_ipfix.vpp_ipfix import (
    Vpp_ipfixArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.vpp_ipfix import (
    Vpp_ipfixTemplate,
)


class Vpp_ipfixFacts(object):
    """The vyos vpp_ipfix facts class"""

    def __init__(self, module, subspec="config", options="options"):
        self._module = module
        self.argument_spec = Vpp_ipfixArgs.argument_spec

    def get_device_data(self, connection):
        return connection.get("show configuration commands | grep 'vpp ipfix'")

    def populate_facts(self, connection, ansible_facts, data=None):
        """Populate the facts for Vpp_ipfix network resource
        :param connection: the device connection
        :param ansible_facts: Facts dictionary
        :param data: previously collected conf
        :rtype: dictionary
        :returns: facts
        """
        if not data:
            data = self.get_device_data(connection)

        lines = [line.replace("'", "") for line in data.splitlines()]
        objs = Vpp_ipfixTemplate(lines=lines, module=self._module).parse()

        if "flowprobe_record" in objs:
            objs["flowprobe_record"] = sorted(objs["flowprobe_record"].values())
        for key, name in (("collectors", "address"), ("interfaces", "name")):
            if key in objs:
                objs[key] = sorted(objs[key].values(), key=lambda item: item[name])

        facts = {"vpp_ipfix": {}}
        if objs:
            params = utils.validate_config(self.argument_spec, {"config": objs})
            facts["vpp_ipfix"] = utils.remove_empties(params["config"])

        ansible_facts["ansible_network_resources"].update(facts)
        return ansible_facts
