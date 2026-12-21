# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

from unittest.mock import patch

from ansible_collections.vyos.vyos.plugins.modules import vyos_prometheus
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


PROMETHEUS = dict(
    node_exporter=dict(
        enable=True,
        listen_addresses=["192.0.2.1", "2001:db8::1"],
        port=9101,
        vrf="MGMT",
        collectors=dict(textfile=True),
    ),
    frr_exporter=dict(
        enable=True,
        port=9343,
        collector=dict(
            bgp=dict(peer_description="plain-text", peer_group=True),
            ospf_instances=[1, 2],
            pim=True,
        ),
    ),
    blackbox_exporter=dict(
        enable=True,
        listen_addresses=["192.0.2.1"],
        modules=dict(
            dns=[
                dict(
                    name="resolve",
                    query_name="vyos.io",
                    query_type="A",
                    preferred_ip_protocol="ipv4",
                ),
            ],
            icmp=[dict(name="ping", timeout=3, ip_protocol_fallback=True)],
        ),
    ),
    vpp_exporter=dict(enable=True),
)


class TestVyosPrometheusModule(TestVyosModule):
    module = vyos_prometheus

    def setUp(self):
        super(TestVyosPrometheusModule, self).setUp()

        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_get_resource_connection_facts = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.facts.facts.get_resource_connection",
        )
        self.get_resource_connection_facts = self.mock_get_resource_connection_facts.start()

        self.mock_get_device_data = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.prometheus.prometheus.PrometheusFacts.get_device_data",
        )
        self.get_device_data = self.mock_get_device_data.start()

    def tearDown(self):
        super(TestVyosPrometheusModule, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_get_resource_connection_facts.stop()
        self.mock_get_device_data.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_prometheus_config.cfg"

        def load_from_file(*args, **kwargs):
            return load_fixture(filename)

        self.get_device_data.side_effect = load_from_file

    def test_vyos_prometheus_merged_idempotent(self):
        set_module_args(dict(config=PROMETHEUS, state="merged"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_prometheus_merged(self):
        set_module_args(
            dict(
                config=dict(
                    node_exporter=dict(
                        port=9102,
                        listen_addresses=["198.51.100.1"],
                        collectors=dict(textfile=False),
                    ),
                    frr_exporter=dict(collector=dict(ospf_instances=[3], detailed_routes=True)),
                    blackbox_exporter=dict(
                        modules=dict(
                            dns=[dict(name="resolve", timeout=10)],
                            icmp=[dict(name="ping6")],
                        ),
                    ),
                    vpp_exporter=dict(stat_groups=["nat44", "acl"]),
                ),
                state="merged",
            ),
        )
        commands = [
            "set service monitoring prometheus node-exporter port 9102",
            "delete service monitoring prometheus node-exporter collectors textfile",
            "set service monitoring prometheus node-exporter listen-address 198.51.100.1",
            "set service monitoring prometheus frr-exporter collector detailed-routes",
            "set service monitoring prometheus frr-exporter collector ospf-instance 3",
            "set service monitoring prometheus blackbox-exporter modules dns name resolve timeout 10",
            "set service monitoring prometheus blackbox-exporter modules icmp name ping6",
            "set service monitoring prometheus vpp-exporter stat-group acl",
            "set service monitoring prometheus vpp-exporter stat-group nat44",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_prometheus_merged_disable_exporter(self):
        # enable false deletes the exporter even when merging
        set_module_args(
            dict(config=dict(frr_exporter=dict(enable=False, port=9343)), state="merged"),
        )
        self.execute_module(
            changed=True,
            commands=["delete service monitoring prometheus frr-exporter"],
        )

    def test_vyos_prometheus_merged_exporters_with_defaults(self):
        # an exporter listed with only enable, or only false flags, still gets its node
        set_module_args(
            dict(
                config=dict(
                    node_exporter=dict(enable=True),
                    frr_exporter=dict(collector=dict(pim=False)),
                    vpp_exporter=dict(enable=True),
                ),
                state="merged",
            ),
        )
        commands = [
            "set service monitoring prometheus node-exporter",
            "set service monitoring prometheus frr-exporter",
            "set service monitoring prometheus vpp-exporter",
        ]
        self.execute_module(
            changed=True,
            commands=commands,
            filename="vyos_prometheus_config_empty.cfg",
        )

    def test_vyos_prometheus_merged_into_empty(self):
        set_module_args(dict(config=PROMETHEUS, state="merged"))
        commands = [
            "set service monitoring prometheus node-exporter port 9101",
            "set service monitoring prometheus node-exporter vrf MGMT",
            "set service monitoring prometheus node-exporter collectors textfile",
            "set service monitoring prometheus node-exporter listen-address 192.0.2.1",
            "set service monitoring prometheus node-exporter listen-address 2001:db8::1",
            "set service monitoring prometheus frr-exporter port 9343",
            "set service monitoring prometheus frr-exporter collector bgp peer-group",
            "set service monitoring prometheus frr-exporter collector bgp peer-description plain-text",
            "set service monitoring prometheus frr-exporter collector pim",
            "set service monitoring prometheus frr-exporter collector ospf-instance 1",
            "set service monitoring prometheus frr-exporter collector ospf-instance 2",
            "set service monitoring prometheus blackbox-exporter listen-address 192.0.2.1",
            "set service monitoring prometheus blackbox-exporter modules dns name resolve query-name vyos.io",
            "set service monitoring prometheus blackbox-exporter modules dns name resolve query-type A",
            "set service monitoring prometheus blackbox-exporter modules dns name resolve preferred-ip-protocol ipv4",
            "set service monitoring prometheus blackbox-exporter modules icmp name ping timeout 3",
            "set service monitoring prometheus blackbox-exporter modules icmp name ping ip-protocol-fallback",
            "set service monitoring prometheus vpp-exporter",
        ]
        self.execute_module(
            changed=True,
            commands=commands,
            filename="vyos_prometheus_config_empty.cfg",
        )

    def test_vyos_prometheus_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    node_exporter=dict(port=9101),
                    blackbox_exporter=dict(
                        modules=dict(
                            dns=[dict(name="resolve", query_name="vyos.io")],
                            icmp=[dict(name="ping-v6", preferred_ip_protocol="ipv6")],
                        ),
                    ),
                ),
                state="replaced",
            ),
        )
        commands = [
            "delete service monitoring prometheus node-exporter vrf",
            "delete service monitoring prometheus node-exporter collectors textfile",
            "delete service monitoring prometheus node-exporter listen-address 192.0.2.1",
            "delete service monitoring prometheus node-exporter listen-address 2001:db8::1",
            "delete service monitoring prometheus frr-exporter",
            "delete service monitoring prometheus blackbox-exporter listen-address 192.0.2.1",
            "delete service monitoring prometheus blackbox-exporter modules dns name resolve query-type",
            "delete service monitoring prometheus blackbox-exporter modules dns name resolve preferred-ip-protocol",
            "set service monitoring prometheus blackbox-exporter modules icmp name ping-v6 preferred-ip-protocol ipv6",
            "delete service monitoring prometheus blackbox-exporter modules icmp name ping",
            "delete service monitoring prometheus vpp-exporter",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_prometheus_replaced_idempotent(self):
        set_module_args(dict(config=PROMETHEUS, state="replaced"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_prometheus_overridden(self):
        # overridden behaves like replaced: the whole configuration is replaced
        set_module_args(
            dict(config=dict(vpp_exporter=dict(enable=True)), state="overridden"),
        )
        commands = [
            "delete service monitoring prometheus node-exporter",
            "delete service monitoring prometheus frr-exporter",
            "delete service monitoring prometheus blackbox-exporter",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_prometheus_overridden_idempotent(self):
        set_module_args(dict(config=PROMETHEUS, state="overridden"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_prometheus_deleted(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(changed=True, commands=["delete service monitoring prometheus"])

    def test_vyos_prometheus_deleted_idempotent(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(
            changed=False,
            commands=[],
            filename="vyos_prometheus_config_empty.cfg",
        )

    def test_vyos_prometheus_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    node_exporter=dict(port=9101),
                    vpp_exporter=dict(stat_groups=["interfaces"]),
                ),
                state="rendered",
            ),
        )
        commands = [
            "set service monitoring prometheus node-exporter port 9101",
            "set service monitoring prometheus vpp-exporter stat-group interfaces",
        ]
        result = self.execute_module(changed=False)
        self.assertEqual(sorted(result["rendered"]), sorted(commands))

    def test_vyos_prometheus_gathered(self):
        set_module_args(dict(state="gathered"))
        result = self.execute_module(changed=False)
        self.assertEqual(result["gathered"], PROMETHEUS)

    def test_vyos_prometheus_parsed(self):
        set_module_args(
            dict(running_config=load_fixture("vyos_prometheus_config.cfg"), state="parsed"),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["parsed"], PROMETHEUS)

    def test_vyos_prometheus_parsed_literals(self):
        # names that Python reads as literals (1e3, 010, 0x10) and unknown exporter
        # options parse to the exact strings and to an enabled exporter
        set_module_args(
            dict(
                running_config=load_fixture("vyos_prometheus_config_literals.cfg"),
                state="parsed",
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(
            result["parsed"],
            dict(
                node_exporter=dict(enable=True, vrf="0x10"),
                blackbox_exporter=dict(
                    enable=True,
                    modules=dict(
                        dns=[dict(name="1e3", query_name="vyos.io")],
                        icmp=[dict(name="010")],
                    ),
                ),
            ),
        )

    def test_vyos_prometheus_module_name_empty(self):
        set_module_args(
            dict(
                config=dict(
                    blackbox_exporter=dict(modules=dict(dns=[dict(name="", timeout=3)])),
                ),
                state="merged",
            ),
        )
        result = self.execute_module(failed=True)
        self.assertEqual(
            result["msg"],
            "blackbox_exporter modules dns: every entry needs a non-empty name",
        )

    def test_vyos_prometheus_module_name_repeated(self):
        set_module_args(
            dict(
                config=dict(
                    blackbox_exporter=dict(
                        modules=dict(
                            icmp=[dict(name="ping", timeout=3), dict(name="ping", timeout=5)],
                        ),
                    ),
                ),
                state="replaced",
            ),
        )
        result = self.execute_module(failed=True)
        self.assertEqual(
            result["msg"],
            "blackbox_exporter modules icmp: name ping is given more than once",
        )
