# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos prometheus fact class
It is in this file the configuration is collected from the device
for a given resource, parsed, and the facts tree is populated
based on the configuration.
"""

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common import utils

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.prometheus.prometheus import (
    PrometheusArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.prometheus import (
    PrometheusTemplate,
)


EXPORTERS = ("node_exporter", "frr_exporter", "blackbox_exporter", "vpp_exporter")


def _values(node, key):
    """Turn a parsed {value: value} map into a sorted list."""
    if key in node:
        node[key] = sorted(node[key].values())


class PrometheusFacts(object):
    """The vyos prometheus facts class"""

    def __init__(self, module, subspec="config", options="options"):
        self._module = module
        self.argument_spec = PrometheusArgs.argument_spec

    def get_device_data(self, connection):
        return connection.get("show configuration commands | grep 'service monitoring prometheus'")

    def populate_facts(self, connection, ansible_facts, data=None):
        """Populate the facts for Prometheus network resource
        :param connection: the device connection
        :param ansible_facts: Facts dictionary
        :param data: previously collected conf
        :rtype: dictionary
        :returns: facts
        """
        if not data:
            data = self.get_device_data(connection)

        lines = [line.replace("'", "") for line in data.splitlines()]
        objs = PrometheusTemplate(lines=lines, module=self._module).parse()

        for exporter in EXPORTERS:
            if exporter not in objs:
                continue
            node = objs[exporter]
            node["enable"] = True
            _values(node, "listen_addresses")
            _values(node, "stat_groups")
            _values(node.get("collector") or {}, "ospf_instances")
            modules = node.get("modules") or {}
            for kind in ("dns", "icmp"):
                if kind in modules:
                    modules[kind] = sorted(modules[kind].values(), key=lambda m: m["name"])

        facts = {"prometheus": {}}
        if objs:
            params = utils.validate_config(self.argument_spec, {"config": objs})
            facts["prometheus"] = utils.remove_empties(params["config"])

        ansible_facts["ansible_network_resources"].update(facts)
        return ansible_facts
