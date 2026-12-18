# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

from unittest.mock import patch

from ansible_collections.vyos.vyos.plugins.modules import vyos_vpp_nat
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


CGNAT = dict(
    exclude=dict(
        rules=[
            dict(
                number=10,
                description="SSH to the jump host",
                local_address="100.64.0.10",
                local_port=22,
                protocol="tcp",
            ),
            dict(number=20, local_address="100.64.0.11"),
        ],
    ),
    interfaces=dict(inside=["eth1", "eth2"], outside=["eth0"]),
    rules=[
        dict(
            number=10,
            description="Subscribers",
            inside_prefix="100.64.0.0/24",
            outside_prefix="203.0.113.0/28",
        ),
        dict(number=20, inside_prefix="100.65.0.0/24", outside_prefix="198.51.100.0/28"),
    ],
    timeout=dict(icmp=30, udp=120),
)


class TestVyosVppNatModule(TestVyosModule):
    module = vyos_vpp_nat

    def setUp(self):
        super(TestVyosVppNatModule, self).setUp()

        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_get_resource_connection_facts = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.facts.facts.get_resource_connection",
        )
        self.get_resource_connection_facts = self.mock_get_resource_connection_facts.start()

        self.mock_get_device_data = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.vpp_nat.vpp_nat.Vpp_natFacts.get_device_data",
        )
        self.get_device_data = self.mock_get_device_data.start()

    def tearDown(self):
        super(TestVyosVppNatModule, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_get_resource_connection_facts.stop()
        self.mock_get_device_data.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_vpp_nat_config.cfg"

        def load_from_file(*args, **kwargs):
            return load_fixture(filename)

        self.get_device_data.side_effect = load_from_file

    def test_vyos_vpp_nat_merged_idempotent(self):
        set_module_args(dict(config=dict(cgnat=CGNAT), state="merged"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_nat_merged(self):
        set_module_args(
            dict(
                config=dict(
                    cgnat=dict(
                        interfaces=dict(inside=["eth3"]),
                        rules=[
                            dict(number=10, outside_prefix="192.0.2.0/28"),
                            dict(number=30, inside_prefix="100.66.0.0/24"),
                        ],
                        exclude=dict(rules=[dict(number=20, local_port=80, protocol="tcp")]),
                        timeout=dict(tcp_established=3600),
                    ),
                ),
                state="merged",
            ),
        )
        commands = [
            "set vpp nat cgnat timeout tcp-established 3600",
            "set vpp nat cgnat interface inside eth3",
            "set vpp nat cgnat rule 10 outside-prefix 192.0.2.0/28",
            "set vpp nat cgnat rule 30 inside-prefix 100.66.0.0/24",
            "set vpp nat cgnat exclude rule 20 local-port 80",
            "set vpp nat cgnat exclude rule 20 protocol tcp",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_nat_merged_into_empty(self):
        set_module_args(
            dict(
                config=dict(
                    cgnat=dict(
                        interfaces=dict(inside=["eth1"], outside=["eth0"]),
                        rules=[
                            dict(
                                number=10,
                                description="Subscribers",
                                inside_prefix="100.64.0.0/24",
                                outside_prefix="203.0.113.0/28",
                            ),
                        ],
                        exclude=dict(rules=[dict(number=5)]),
                    ),
                ),
                state="merged",
            ),
        )
        commands = [
            "set vpp nat cgnat interface inside eth1",
            "set vpp nat cgnat interface outside eth0",
            "set vpp nat cgnat rule 10 description 'Subscribers'",
            "set vpp nat cgnat rule 10 inside-prefix 100.64.0.0/24",
            "set vpp nat cgnat rule 10 outside-prefix 203.0.113.0/28",
            "set vpp nat cgnat exclude rule 5",
        ]
        self.execute_module(
            changed=True,
            commands=commands,
            filename="vyos_vpp_nat_config_empty.cfg",
        )

    def test_vyos_vpp_nat_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    cgnat=dict(
                        interfaces=dict(inside=["eth1"], outside=["eth0"]),
                        rules=[
                            dict(
                                number=10,
                                inside_prefix="100.64.0.0/24",
                                outside_prefix="203.0.113.0/28",
                            ),
                        ],
                        exclude=dict(
                            rules=[dict(number=20, local_address="100.64.0.12")],
                        ),
                        timeout=dict(icmp=30),
                    ),
                ),
                state="replaced",
            ),
        )
        commands = [
            "delete vpp nat cgnat timeout udp",
            "delete vpp nat cgnat interface inside eth2",
            "delete vpp nat cgnat rule 10 description",
            "delete vpp nat cgnat rule 20",
            "set vpp nat cgnat exclude rule 20 local-address 100.64.0.12",
            "delete vpp nat cgnat exclude rule 10",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_nat_replaced_idempotent(self):
        set_module_args(dict(config=dict(cgnat=CGNAT), state="replaced"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_nat_overridden(self):
        set_module_args(
            dict(
                config=dict(
                    cgnat=dict(
                        interfaces=dict(inside=["eth1"], outside=["eth0"]),
                        rules=[
                            dict(
                                number=20,
                                inside_prefix="100.65.0.0/24",
                                outside_prefix="198.51.100.0/28",
                            ),
                        ],
                    ),
                ),
                state="overridden",
            ),
        )
        commands = [
            "delete vpp nat cgnat timeout icmp",
            "delete vpp nat cgnat timeout udp",
            "delete vpp nat cgnat interface inside eth2",
            "delete vpp nat cgnat rule 10",
            "delete vpp nat cgnat exclude rule 10",
            "delete vpp nat cgnat exclude rule 20",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_vpp_nat_overridden_idempotent(self):
        set_module_args(dict(config=dict(cgnat=CGNAT), state="overridden"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_nat_deleted_all(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(changed=True, commands=["delete vpp nat"])

    def test_vyos_vpp_nat_deleted_section(self):
        set_module_args(dict(config=dict(cgnat=dict()), state="deleted"))
        self.execute_module(changed=True, commands=["delete vpp nat cgnat"])

    def test_vyos_vpp_nat_deleted_no_section(self):
        # config given without a section deletes nothing, rather than all of vpp nat
        set_module_args(dict(config=dict(cgnat=None), state="deleted"))
        self.execute_module(changed=False, commands=[])

    def test_vyos_vpp_nat_deleted_idempotent(self):
        set_module_args(dict(state="deleted"))
        self.execute_module(
            changed=False,
            commands=[],
            filename="vyos_vpp_nat_config_empty.cfg",
        )

    def test_vyos_vpp_nat_description_quote(self):
        set_module_args(
            dict(
                config=dict(cgnat=dict(rules=[dict(number=10, description="it's")])),
                state="merged",
            ),
        )
        result = self.execute_module(failed=True)
        self.assertIn("single quote", result["msg"])

    def test_vyos_vpp_nat_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    cgnat=dict(
                        rules=[
                            dict(
                                number=10,
                                inside_prefix="100.64.0.0/24",
                                outside_prefix="203.0.113.0/28",
                            ),
                        ],
                        timeout=dict(udp=120),
                    ),
                ),
                state="rendered",
            ),
        )
        commands = [
            "set vpp nat cgnat timeout udp 120",
            "set vpp nat cgnat rule 10 inside-prefix 100.64.0.0/24",
            "set vpp nat cgnat rule 10 outside-prefix 203.0.113.0/28",
        ]
        result = self.execute_module(changed=False)
        self.assertEqual(sorted(result["rendered"]), sorted(commands))

    def test_vyos_vpp_nat_gathered(self):
        set_module_args(dict(state="gathered"))
        result = self.execute_module(changed=False)
        self.assertEqual(result["gathered"], dict(cgnat=CGNAT))

    def test_vyos_vpp_nat_parsed(self):
        set_module_args(
            dict(running_config=load_fixture("vyos_vpp_nat_config.cfg"), state="parsed"),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["parsed"], dict(cgnat=CGNAT))

    def test_vyos_vpp_nat_parsed_literals(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_vpp_nat_config_literals.cfg"),
                state="parsed",
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(
            result["parsed"],
            dict(
                cgnat=dict(
                    interfaces=dict(inside=["1e3"], outside=["010"]),
                    rules=[dict(number=5, description="0x10", inside_prefix="100.64.0.0/10")],
                ),
            ),
        )
