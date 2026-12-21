# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

from unittest.mock import patch

from ansible_collections.vyos.vyos.plugins.modules import vyos_vpp_ipfix
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


IPFIX = dict(
    active_timeout=30,
    inactive_timeout=300,
    flowprobe_record=["l3", "l4"],
    collectors=[
        dict(
            address="192.0.2.10",
            path_mtu=1400,
            port=4739,
            source_address="192.0.2.1",
            template_interval=60,
            udp_checksum=True,
        ),
    ],
    interfaces=[
        dict(name="eth1", direction="rx", flow_variant="ipv6"),
        dict(name="eth2"),
    ],
)


class TestVyosVppIpfixModule(TestVyosModule):
    module = vyos_vpp_ipfix

    def setUp(self):
        super(TestVyosVppIpfixModule, self).setUp()

        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_get_resource_connection_facts = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.facts.facts.get_resource_connection",
        )
        self.get_resource_connection_facts = self.mock_get_resource_connection_facts.start()

        self.mock_get_device_data = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.vpp_ipfix.vpp_ipfix.Vpp_ipfixFacts.get_device_data",
        )
        self.get_device_data = self.mock_get_device_data.start()

    def tearDown(self):
        super(TestVyosVppIpfixModule, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_get_resource_connection_facts.stop()
        self.mock_get_device_data.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_vpp_ipfix_config.cfg"

        def load_from_file(*args, **kwargs):
            return load_fixture(filename)

        self.get_device_data.side_effect = load_from_file

    def test_vyos_vpp_ipfix_merged_idempotent(self):
        set_module_args(dict(config=IPFIX, state="merged"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_ipfix_merged(self):
        set_module_args(
            dict(
                config=dict(
                    active_timeout=60,
                    flowprobe_record=["l2"],
                    collectors=[dict(address="192.0.2.10", port=2055, udp_checksum=False)],
                    interfaces=[
                        dict(name="eth1", direction="both"),
                        dict(name="eth3", flow_variant="l2"),
                    ],
                ),
                state="merged",
            ),
        )
        commands = [
            "set vpp ipfix active-timeout 60",
            "set vpp ipfix flowprobe-record l2",
            "set vpp ipfix collector 192.0.2.10 port 2055",
            "delete vpp ipfix collector 192.0.2.10 udp-checksum",
            "set vpp ipfix interface eth1 direction both",
            "set vpp ipfix interface eth3 flow-variant l2",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_merged_new_entries_without_options(self):
        # a new collector or interface without options still gets its node
        set_module_args(
            dict(
                config=dict(
                    collectors=[dict(address="192.0.2.20")],
                    interfaces=[dict(name="eth3")],
                ),
                state="merged",
            ),
        )
        commands = [
            "set vpp ipfix collector 192.0.2.20",
            "set vpp ipfix interface eth3",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_new_collector_with_disabled_option(self):
        # a new collector whose only option is udp_checksum false still gets its node
        for state in ("merged", "replaced"):
            with self.subTest(state=state):
                config = dict(IPFIX, collectors=[dict(address="192.0.2.20", udp_checksum=False)])
                set_module_args(dict(config=config, state=state))
                commands = ["set vpp ipfix collector 192.0.2.20"]
                if state == "replaced":
                    commands.append("delete vpp ipfix collector 192.0.2.10")
                self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_merged_into_empty(self):
        set_module_args(dict(config=IPFIX, state="merged"))
        commands = [
            "set vpp ipfix active-timeout 30",
            "set vpp ipfix inactive-timeout 300",
            "set vpp ipfix flowprobe-record l3",
            "set vpp ipfix flowprobe-record l4",
            "set vpp ipfix collector 192.0.2.10 port 4739",
            "set vpp ipfix collector 192.0.2.10 path-mtu 1400",
            "set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1",
            "set vpp ipfix collector 192.0.2.10 template-interval 60",
            "set vpp ipfix collector 192.0.2.10 udp-checksum",
            "set vpp ipfix interface eth1 direction rx",
            "set vpp ipfix interface eth1 flow-variant ipv6",
            "set vpp ipfix interface eth2",
        ]
        self.execute_module(
            changed=True,
            commands=commands,
            filename="vyos_vpp_ipfix_config_empty.cfg",
        )

    def test_vyos_vpp_ipfix_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    flowprobe_record=["l3"],
                    collectors=[dict(address="2001:db8::10", source_address="2001:db8::1")],
                    interfaces=[dict(name="eth1")],
                ),
                state="replaced",
            ),
        )
        commands = [
            "delete vpp ipfix active-timeout",
            "delete vpp ipfix inactive-timeout",
            "delete vpp ipfix flowprobe-record l4",
            "set vpp ipfix collector 2001:db8::10 source-address 2001:db8::1",
            "delete vpp ipfix collector 192.0.2.10",
            "delete vpp ipfix interface eth1 direction",
            "delete vpp ipfix interface eth1 flow-variant",
            "delete vpp ipfix interface eth2",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_replaced_entry_options(self):
        # options of a kept collector that are not given are deleted
        config = dict(IPFIX, collectors=[dict(address="192.0.2.10", port=4739)])
        set_module_args(dict(config=config, state="replaced"))
        commands = [
            "delete vpp ipfix collector 192.0.2.10 path-mtu",
            "delete vpp ipfix collector 192.0.2.10 source-address",
            "delete vpp ipfix collector 192.0.2.10 template-interval",
            "delete vpp ipfix collector 192.0.2.10 udp-checksum",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_replaced_idempotent(self):
        set_module_args(dict(config=IPFIX, state="replaced"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_ipfix_overridden(self):
        # overridden behaves like replaced: the whole configuration is replaced
        set_module_args(
            dict(
                config=dict(
                    collectors=[dict(address="192.0.2.10", source_address="192.0.2.1")],
                    interfaces=[dict(name="eth2")],
                ),
                state="overridden",
            ),
        )
        commands = [
            "delete vpp ipfix active-timeout",
            "delete vpp ipfix inactive-timeout",
            "delete vpp ipfix flowprobe-record l3",
            "delete vpp ipfix flowprobe-record l4",
            "delete vpp ipfix collector 192.0.2.10 port",
            "delete vpp ipfix collector 192.0.2.10 path-mtu",
            "delete vpp ipfix collector 192.0.2.10 template-interval",
            "delete vpp ipfix collector 192.0.2.10 udp-checksum",
            "delete vpp ipfix interface eth1",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_ipfix_overridden_idempotent(self):
        set_module_args(dict(config=IPFIX, state="overridden"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_ipfix_deleted(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(changed=True, commands=["delete vpp ipfix"])

    def test_vyos_vpp_ipfix_deleted_idempotent(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(
            changed=False,
            commands=[],
            filename="vyos_vpp_ipfix_config_empty.cfg",
        )

    def test_vyos_vpp_ipfix_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    collectors=[dict(address="192.0.2.10", source_address="192.0.2.1")],
                    interfaces=[dict(name="eth1", flow_variant="ipv6")],
                ),
                state="rendered",
            ),
        )
        commands = [
            "set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1",
            "set vpp ipfix interface eth1 flow-variant ipv6",
        ]
        result = self.execute_module(changed=False)
        self.assertEqual(sorted(result["rendered"]), sorted(commands))

    def test_vyos_vpp_ipfix_gathered(self):
        set_module_args(dict(state="gathered"))
        result = self.execute_module(changed=False)
        self.assertEqual(result["gathered"], IPFIX)

    def test_vyos_vpp_ipfix_parsed(self):
        set_module_args(
            dict(running_config=load_fixture("vyos_vpp_ipfix_config.cfg"), state="parsed"),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["parsed"], IPFIX)

    def test_vyos_vpp_ipfix_parsed_literals(self):
        # IPv6 addresses, unknown collector options and names that Python reads as
        # literals (1_0 = 10, 1e3 = 1000.0) all parse to the exact strings
        set_module_args(
            dict(
                running_config=load_fixture("vyos_vpp_ipfix_config_literals.cfg"),
                state="parsed",
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(
            result["parsed"],
            dict(
                collectors=[dict(address="2001:db8::10", source_address="2001:db8::1")],
                interfaces=[
                    dict(name="010", direction="tx"),
                    dict(name="1_0", flow_variant="l2"),
                    dict(name="1e3"),
                ],
            ),
        )
