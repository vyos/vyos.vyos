# (c) 2016 Red Hat Inc.
#
# This file is part of Ansible
#
# Ansible is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Ansible is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Ansible.  If not, see <http://www.gnu.org/licenses/>.

# Make coding more python3-ish
from __future__ import absolute_import, division, print_function


__metaclass__ = type

from unittest.mock import patch

from ansible_collections.vyos.vyos.plugins.modules import vyos_bgp_global
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


class TestVyosBgpglobalModule(TestVyosModule):
    module = vyos_bgp_global

    def setUp(self):
        super(TestVyosBgpglobalModule, self).setUp()

        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_execute_show_command_config = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.bgp_global.bgp_global.Bgp_global._get_config",
        )
        self.execute_show_command_config = self.mock_execute_show_command_config.start()

        self.mock_get_resource_connection_facts = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.facts.facts.get_resource_connection",
        )
        self.get_resource_connection_facts = self.mock_get_resource_connection_facts.start()

        self.mock_execute_show_command = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.bgp_global.bgp_global.Bgp_globalFacts.get_device_data",
        )

        self.execute_show_command = self.mock_execute_show_command.start()
        self.mock_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.bgp_global.bgp_global.get_os_version",
        )
        self.test_version = "1.4"
        self.get_os_version = self.mock_get_os_version.start()
        self.get_os_version.return_value = self.test_version
        self.mock_facts_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.bgp_global.bgp_global.get_os_version",
        )
        self.get_facts_os_version = self.mock_facts_get_os_version.start()
        self.get_facts_os_version.return_value = self.test_version
        self.maxDiff = None

    def tearDown(self):
        super(TestVyosBgpglobalModule, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_get_resource_connection_facts.stop()
        self.mock_execute_show_command.stop()
        self.mock_execute_show_command_config.stop()
        self.mock_get_os_version.stop()
        self.mock_facts_get_os_version.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_bgp_global_config_14.cfg"

        def load_from_file(*args, **kwargs):
            output = load_fixture(filename)
            return output

        self.execute_show_command.side_effect = load_from_file
        self.execute_show_command_config.side_effect = load_from_file

    def test_vyos_bgp_global_merged_idempotent(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    neighbor=[
                        dict(
                            address="10.0.0.4",
                            disable_connected_check=True,
                            timers=dict(holdtime=30, keepalive=10),
                        ),
                        dict(
                            address="192.168.0.2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="192.168.0.1",
                        ),
                        dict(
                            address="2001:db8::2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="2001:db8::1",
                        ),
                    ],
                    bgp_params=dict(
                        bestpath=dict(as_path="confed", compare_routerid=True),
                        default=dict(no_ipv4_unicast=True),
                        router_id="10.1.1.1",
                    ),
                ),
                state="merged",
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_global_merged(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    neighbor=[
                        dict(
                            address="2001:db8::2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="2001:db8::1",
                        ),
                    ],
                    bgp_params=dict(
                        confederation=[dict(peers=20), dict(identifier=66)],
                        router_id="10.1.1.1",
                    ),
                ),
                state="merged",
            ),
        )
        commands = [
            "set protocols bgp parameters confederation peers 20",
            "set protocols bgp parameters confederation identifier 66",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_global_replaced_idempotent(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    neighbor=[
                        dict(
                            address="10.0.0.4",
                            disable_connected_check=True,
                            timers=dict(holdtime=30, keepalive=10),
                        ),
                        dict(
                            address="192.168.0.2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="192.168.0.1",
                        ),
                        dict(
                            address="2001:db8::2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="2001:db8::1",
                        ),
                    ],
                    bgp_params=dict(
                        bestpath=dict(as_path="confed", compare_routerid=True),
                        default=dict(no_ipv4_unicast=True),
                        router_id="10.1.1.1",
                    ),
                ),
                state="replaced",
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_global_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    timers=dict(holdtime=30, keepalive=10),
                    neighbor=[
                        dict(
                            address="200.11.155.3",
                        ),
                        dict(
                            address="2001:db8::2",
                            remote_as="65535",
                            default_originate="map01",
                        ),
                    ],
                    bgp_params=dict(
                        log_neighbor_changes=True,
                        no_client_to_client_reflection=True,
                        confederation=[dict(peers=20), dict(identifier=66)],
                        router_id="10.1.1.1",
                    ),
                ),
                state="replaced",
            ),
        )
        commands = [
            "delete protocols bgp parameters bestpath compare-routerid",
            "delete protocols bgp parameters bestpath as-path confed",
            "delete protocols bgp neighbor 2001:db8::2 update-source 2001:db8::1",
            "delete protocols bgp neighbor 2001:db8::2 ebgp-multihop 2",
            "delete protocols bgp neighbor 192.168.0.2",
            "delete protocols bgp neighbor 10.0.0.4",
            "set protocols bgp parameters log-neighbor-changes",
            "set protocols bgp parameters no-client-to-client-reflection",
            "set protocols bgp parameters confederation peers 20",
            "set protocols bgp parameters confederation identifier 66",
            "set protocols bgp timers holdtime 30",
            "set protocols bgp timers keepalive 10",
        ]
        self.execute_module(changed=True, commands=commands)

    #
    def test_vyos_bgp_global_purged(self):
        set_module_args(dict(config=dict(as_number="65536"), state="purged"))
        #
        commands = ["delete protocols bgp"]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_global_replaced_af(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    timers=dict(holdtime=30, keepalive=10),
                    neighbor=[
                        dict(
                            address="200.11.155.3",
                        ),
                        dict(
                            address="2001:db8::2",
                            remote_as="65535",
                            default_originate="map01",
                        ),
                    ],
                    bgp_params=dict(
                        log_neighbor_changes=True,
                        no_client_to_client_reflection=True,
                        confederation=[dict(peers=20), dict(identifier=66)],
                        router_id="10.1.1.1",
                    ),
                ),
                state="replaced",
            ),
        )
        result = self.execute_module(failed=True, filename="vyos_bgp_global_af_config_14.cfg")
        self.assertIn(
            "Use the _bgp_address_family module to delete the address_family under neighbor 5001::64, before replacing/deleting the neighbor.",
            result["msg"],
        )

    def test_vyos_bgp_global_missing_as_number(self):
        set_module_args(
            dict(
                config=dict(neighbor=[dict(address="192.0.2.1", remote_as=65002)]),
                state="merged",
            ),
        )
        result = self.execute_module(failed=True)
        self.assertIn("as_number is required", result["msg"])

    def test_vyos_bgp_global_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number="65536",
                    neighbor=[
                        dict(
                            address="10.0.0.4",
                            disable_connected_check=True,
                            timers=dict(holdtime=30, keepalive=10),
                        ),
                        dict(
                            address="192.168.0.2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="192.168.0.1",
                        ),
                        dict(
                            address="2001:db8::2",
                            ebgp_multihop=2,
                            remote_as="65535",
                            update_source="2001:db8::1",
                        ),
                    ],
                    bgp_params=dict(
                        bestpath=dict(as_path="confed", compare_routerid=True),
                        default=dict(no_ipv4_unicast=True),
                        router_id="10.1.1.1",
                    ),
                ),
                state="rendered",
            ),
        )
        rendered_cmds = [
            "set protocols bgp system-as 65536",
            "set protocols bgp neighbor 10.0.0.4 disable-connected-check",
            "set protocols bgp neighbor 10.0.0.4 timers holdtime 30",
            "set protocols bgp neighbor 10.0.0.4 timers keepalive 10",
            "set protocols bgp neighbor 192.168.0.2 ebgp-multihop 2",
            "set protocols bgp neighbor 192.168.0.2 remote-as 65535",
            "set protocols bgp neighbor 192.168.0.2 update-source 192.168.0.1",
            "set protocols bgp neighbor 2001:db8::2 ebgp-multihop 2",
            "set protocols bgp neighbor 2001:db8::2 remote-as 65535",
            "set protocols bgp neighbor 2001:db8::2 update-source 2001:db8::1",
            "set protocols bgp parameters bestpath as-path confed",
            "set protocols bgp parameters bestpath compare-routerid",
            "set protocols bgp parameters router-id 10.1.1.1",
        ]
        result = self.execute_module(changed=False)
        self.assertEqual(
            sorted(result["rendered"]),
            sorted(rendered_cmds),
            result["rendered"],
        )

    def test_vyos_bgp_global_parsed(self):
        commands = [
            "set protocols bgp system-as 65536",
            "set protocols bgp neighbor 10.0.0.4 disable-connected-check",
            "set protocols bgp neighbor 10.0.0.4 timers holdtime 30",
            "set protocols bgp neighbor 10.0.0.4 timers keepalive 10",
            "set protocols bgp neighbor 192.168.0.2 ebgp-multihop 2",
            "set protocols bgp neighbor 192.168.0.2 remote-as 65535",
            "set protocols bgp neighbor 192.168.0.2 update-source 192.168.0.1",
            "set protocols bgp neighbor 2001:db8::2 ebgp-multihop 2",
            "set protocols bgp neighbor 2001:db8::2 remote-as 65535",
            "set protocols bgp neighbor 2001:db8::2 update-source 2001:db8::1",
            "set protocols bgp parameters bestpath as-path confed",
            "set protocols bgp parameters bestpath compare-routerid",
            "set protocols bgp parameters default no-ipv4-unicast",
            "set protocols bgp parameters router-id 10.1.1.1",
        ]
        parsed_str = "\n".join(commands)
        set_module_args(dict(running_config=parsed_str, state="parsed"))
        result = self.execute_module(changed=False)
        parsed_list = {
            "as_number": 65536,
            "bgp_params": {
                "bestpath": {"as_path": "confed", "compare_routerid": True},
                "default": {"no_ipv4_unicast": True},
                "router_id": "10.1.1.1",
            },
            "neighbor": [
                {
                    "address": "10.0.0.4",
                    "disable_connected_check": True,
                    "timers": {"holdtime": 30, "keepalive": 10},
                },
                {
                    "address": "192.168.0.2",
                    "ebgp_multihop": 2,
                    "remote_as": 65535,
                    "update_source": "192.168.0.1",
                },
                {
                    "address": "2001:db8::2",
                    "ebgp_multihop": 2,
                    "remote_as": 65535,
                    "update_source": "2001:db8::1",
                },
            ],
        }
        self.assertEqual(sorted(parsed_list), sorted(result["parsed"]))

    def test_vyos_bgp_global_gathered(self):
        set_module_args(dict(state="gathered"))
        result = self.execute_module(changed=False)
        gather_list = {
            "as_number": 65536,
            "bgp_params": {
                "bestpath": {"as_path": "confed", "compare_routerid": True},
                "default": {"no_ipv4_unicast": True},
                "router_id": "10.1.1.1",
            },
            "neighbor": [
                {
                    "address": "10.0.0.4",
                    "disable_connected_check": True,
                    "timers": {"holdtime": 30, "keepalive": 10},
                },
                {
                    "address": "192.168.0.2",
                    "ebgp_multihop": 2,
                    "remote_as": 65535,
                    "update_source": "192.168.0.1",
                },
                {
                    "address": "2001:db8::2",
                    "ebgp_multihop": 2,
                    "remote_as": 65535,
                    "update_source": "2001:db8::1",
                },
            ],
        }
        self.assertEqual(sorted(gather_list), sorted(result["gathered"]))

    def test_vyos_bgp_global_reflection_flags_independent(self):
        self.get_os_version.return_value = "1.5"
        set_module_args(
            dict(
                config=dict(as_number=65001, bgp_params=dict(log_neighbor_changes=True)),
                state="rendered",
            ),
        )
        cmds = self.execute_module(changed=False)["rendered"]
        self.assertIn("set protocols bgp parameters log-neighbor-changes", cmds)
        self.assertFalse(any("no-client-to-client-reflection" in c for c in cmds))

        set_module_args(
            dict(
                config=dict(as_number=65001, bgp_params=dict(no_client_to_client_reflection=True)),
                state="rendered",
            ),
        )
        cmds = self.execute_module(changed=False)["rendered"]
        self.assertIn("set protocols bgp parameters no-client-to-client-reflection", cmds)
        self.assertFalse(any("log-neighbor-changes" in c for c in cmds))

    def test_vyos_bgp_global_peer_group_rendered(self):
        self.get_os_version.return_value = "1.5"
        group = dict(address="RR-CLIENTS", peer_group=True, remote_as=65001, update_source="lo")
        member = dict(address="192.0.2.1", peer_group_name="RR-CLIENTS")
        set_module_args(
            dict(config=dict(as_number=65001, neighbor=[group, member]), state="rendered"),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 peer-group RR-CLIENTS",
                "set protocols bgp peer-group RR-CLIENTS remote-as 65001",
                "set protocols bgp peer-group RR-CLIENTS update-source lo",
                "set protocols bgp system-as 65001",
            ],
        )

    def test_vyos_bgp_global_peer_group_replaced(self):
        self.get_os_version.return_value = "1.5"
        self.get_facts_os_version.return_value = "1.5"
        group = dict(address="RR-CLIENTS", peer_group=True, remote_as=65001)
        member = dict(address="192.0.2.1", peer_group_name="RR-CLIENTS")
        set_module_args(
            dict(config=dict(as_number=65001, neighbor=[group, member]), state="replaced"),
        )
        self.execute_module(
            changed=True,
            commands=["delete protocols bgp peer-group RR-CLIENTS update-source lo"],
            filename="vyos_bgp_global_peer_group_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_af_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[dict(address="PG1", peer_group=True, remote_as=65001)],
                ),
                state="replaced",
            ),
        )
        result = self.execute_module(
            failed=True,
            filename="vyos_bgp_global_peer_group_af_config_14.cfg",
        )
        self.assertIn("address-family settings of peer-group PG10 with vyos_config", result["msg"])

    def test_vyos_bgp_global_peer_group_af_exact_name(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[dict(address="PG10", peer_group=True, remote_as=65001)],
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=["delete protocols bgp peer-group PG1"],
            filename="vyos_bgp_global_peer_group_af_config_14.cfg",
        )

    def test_vyos_bgp_global_bestpath_multipath_relax_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    bgp_params=dict(bestpath=dict(as_path="multipath-relax")),
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp parameters bestpath as-path multipath-relax",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_global_bestpath_multipath_relax_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_global_parsed_multipath_relax_config_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {"as_number": 65536, "bgp_params": {"bestpath": {"as_path": "multipath-relax"}}},
        )

    def test_vyos_bgp_global_remote_as_external_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbor=[dict(address="192.0.2.1", remote_as="external")],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 remote-as external",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_global_remote_as_external_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_global_parsed_remote_as_config_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65536,
                "neighbor": [
                    {"address": "192.0.2.1", "remote_as": "external"},
                    {"address": "192.0.2.2", "remote_as": 65002},
                ],
            },
        )

    def test_vyos_bgp_global_bestpath_as_path_change(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    bgp_params=dict(bestpath=dict(as_path="multipath-relax")),
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp parameters bestpath as-path confed",
                "set protocols bgp parameters bestpath as-path multipath-relax",
            ],
        )

    def test_vyos_bgp_global_interface_v6only_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbor=[
                        dict(
                            address="eth1",
                            interface=dict(
                                v6only=dict(remote_as="external", peer_group="RR-CLIENTS"),
                            ),
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor eth1 interface v6only peer-group RR-CLIENTS",
                "set protocols bgp neighbor eth1 interface v6only remote-as external",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_global_interface_v6only_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbor=[
                        dict(address="eth1", interface=dict(v6only=dict(remote_as=65002))),
                        dict(address="RR-CLIENTS", peer_group=True, remote_as="external"),
                    ],
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor eth1 interface v6only peer-group RR-CLIENTS",
                "set protocols bgp neighbor eth1 interface v6only remote-as 65002",
            ],
            filename="vyos_bgp_global_v6only_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_named_like_option(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbor=[dict(address="route_map", peer_group=True, remote_as=65536)],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp peer-group route_map remote-as 65536",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_global_peer_group_bare_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_global_peer_group_bare_config_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65001,
                "neighbor": [
                    {"address": "192.0.2.1", "peer_group_name": "RR-CLIENTS"},
                    {"address": "AFONLY", "peer_group": True},
                    {"address": "BARE", "peer_group": True},
                    {"address": "RR-CLIENTS", "peer_group": True, "remote_as": 65001},
                ],
            },
        )

    def test_vyos_bgp_global_peer_group_bare_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="192.0.2.1", peer_group_name="RR-CLIENTS"),
                        dict(address="AFONLY", peer_group=True),
                        dict(address="RR-CLIENTS", peer_group=True, remote_as=65001),
                    ],
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=["delete protocols bgp peer-group BARE"],
            filename="vyos_bgp_global_peer_group_bare_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_af_only_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="192.0.2.1", peer_group_name="RR-CLIENTS"),
                        dict(address="BARE", peer_group=True),
                        dict(address="RR-CLIENTS", peer_group=True, remote_as=65001),
                    ],
                ),
                state="replaced",
            ),
        )
        result = self.execute_module(
            failed=True,
            filename="vyos_bgp_global_peer_group_bare_config_14.cfg",
        )
        self.assertIn(
            "address-family settings of peer-group AFONLY with vyos_config",
            result["msg"],
        )

    def test_vyos_bgp_global_peer_group_bare_rendered(self):
        set_module_args(
            dict(
                config=dict(as_number=65001, neighbor=[dict(address="BARE", peer_group=True)]),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            ["set protocols bgp peer-group BARE", "set protocols bgp system-as 65001"],
        )

    def test_vyos_bgp_global_peer_group_bare_merged(self):
        set_module_args(
            dict(
                config=dict(as_number=65001, neighbor=[dict(address="NEW", peer_group=True)]),
                state="merged",
            ),
        )
        self.execute_module(
            changed=True,
            commands=["set protocols bgp peer-group NEW"],
            filename="vyos_bgp_global_peer_group_bare_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_bare_merged_idempotent(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="192.0.2.1", peer_group_name="RR-CLIENTS"),
                        dict(address="AFONLY", peer_group=True),
                        dict(address="BARE", peer_group=True),
                        dict(address="RR-CLIENTS", peer_group=True, remote_as=65001),
                    ],
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=False,
            filename="vyos_bgp_global_peer_group_bare_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_same_name_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="eth1", interface=dict(v6only=dict(remote_as="external"))),
                        dict(address="eth1", peer_group=True, remote_as="external"),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor eth1 interface v6only remote-as external",
                "set protocols bgp peer-group eth1 remote-as external",
                "set protocols bgp system-as 65001",
            ],
        )

    def test_vyos_bgp_global_peer_group_same_name_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_global_peer_group_same_name_config_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65001,
                "neighbor": [
                    {"address": "eth1", "interface": {"v6only": {"remote_as": "external"}}},
                    {"address": "eth1", "peer_group": True, "remote_as": "external"},
                ],
            },
        )

    def test_vyos_bgp_global_peer_group_same_name_merged_idempotent(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="eth1", interface=dict(v6only=dict(remote_as="external"))),
                        dict(address="eth1", peer_group=True, remote_as="external"),
                    ],
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=False,
            filename="vyos_bgp_global_peer_group_same_name_config_14.cfg",
        )

    def test_vyos_bgp_global_peer_group_same_name_replaced(self):
        # the address-family settings of neighbor eth1 do not block deleting peer-group eth1
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[
                        dict(address="eth1", interface=dict(v6only=dict(remote_as="external"))),
                    ],
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=["delete protocols bgp peer-group eth1"],
            filename="vyos_bgp_global_peer_group_same_name_config_14.cfg",
        )

    def test_vyos_bgp_global_neighbor_same_name_replaced_af(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[dict(address="eth1", peer_group=True, remote_as="external")],
                ),
                state="replaced",
            ),
        )
        result = self.execute_module(
            failed=True,
            filename="vyos_bgp_global_peer_group_same_name_config_14.cfg",
        )
        self.assertIn("address_family under neighbor eth1", result["msg"])

        self.assertIn("address_family under neighbor eth1", result["msg"])

    def test_vyos_bgp_global_remote_as_invalid(self):
        for value in (0, 4294967295, True, [65001], 65001.5, "65001x"):
            for neighbor in (
                dict(address="192.0.2.1", remote_as=value),
                dict(address="eth1", interface=dict(v6only=dict(remote_as=value))),
            ):
                with self.subTest(value=value, neighbor=neighbor["address"]):
                    set_module_args(
                        dict(
                            config=dict(as_number=65536, neighbor=[neighbor]),
                            state="rendered",
                        ),
                    )
                    result = self.execute_module(failed=True)
                    self.assertIn("remote_as must be an AS number", result["msg"])

    def test_vyos_bgp_global_peer_group_disabled_settings_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65001,
                    neighbor=[dict(address="BARE", peer_group=True, passive=False)],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            ["set protocols bgp peer-group BARE", "set protocols bgp system-as 65001"],
        )

    def test_vyos_bgp_global_description_multiword_rendered(self):
        self.get_os_version.return_value = "1.5"
        group = dict(address="RR-CLIENTS", peer_group=True, description="Route reflector clients")
        member = dict(address="192.0.2.1", description="Core uplink A")
        set_module_args(
            dict(config=dict(as_number=65001, neighbor=[group, member]), state="rendered"),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 description 'Core uplink A'",
                "set protocols bgp peer-group RR-CLIENTS description 'Route reflector clients'",
                "set protocols bgp system-as 65001",
            ],
        )

    def test_vyos_bgp_global_description_multiword_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_global_description_config_14.cfg"),
                state="parsed",
            ),
        )
        neighbors = self.execute_module(changed=False)["parsed"]["neighbor"]
        self.assertEqual(
            {n["address"]: n.get("description") for n in neighbors},
            {"192.0.2.1": "Core uplink A", "RR-CLIENTS": "Route reflector clients"},
        )

    def test_vyos_bgp_global_description_multiword_merged_idempotent(self):
        self.get_os_version.return_value = "1.5"
        self.get_facts_os_version.return_value = "1.5"
        group = dict(
            address="RR-CLIENTS",
            peer_group=True,
            remote_as=65001,
            description="Route reflector clients",
        )
        member = dict(
            address="192.0.2.1",
            peer_group_name="RR-CLIENTS",
            description="Core uplink A",
        )
        set_module_args(
            dict(config=dict(as_number=65001, neighbor=[group, member]), state="merged"),
        )
        self.execute_module(
            changed=False,
            commands=[],
            filename="vyos_bgp_global_description_config_14.cfg",
        )

    def test_vyos_bgp_global_description_single_quote_rejected(self):
        group = dict(address="RR-CLIENTS", peer_group=True, description="Owner's clients")
        member = dict(address="192.0.2.1", description="it's uplink A")
        set_module_args(
            dict(config=dict(as_number=65001, neighbor=[group, member]), state="rendered"),
        )
        result = self.execute_module(failed=True)
        self.assertIn("single quote", result["msg"])
        self.assertIn("Owner's clients", result["msg"])
        self.assertIn("it's uplink A", result["msg"])

    def test_vyos_bgp_global_description_single_quote_ignored_when_deleting(self):
        # deleted removes the whole instance: a description it never renders must not fail it
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbor=[dict(address="192.0.2.1", description="Owner's uplink")],
                ),
                state="deleted",
            ),
        )
        self.execute_module(changed=True)
