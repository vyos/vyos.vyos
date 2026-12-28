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

from ansible_collections.vyos.vyos.plugins.modules import vyos_bgp_address_family
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


class TestVyosBgpafModule14(TestVyosModule):
    module = vyos_bgp_address_family

    def setUp(self):
        super(TestVyosBgpafModule14, self).setUp()
        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_execute_show_command = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts."
            + "bgp_address_family.bgp_address_family.Bgp_address_familyFacts.get_device_data",
        )
        self.execute_show_command = self.mock_execute_show_command.start()
        self.mock_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.bgp_address_family.bgp_address_family.get_os_version",
        )
        self.test_version = "1.4"
        self.get_os_version = self.mock_get_os_version.start()
        self.get_os_version.return_value = self.test_version
        self.mock_facts_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.bgp_address_family.bgp_address_family.get_os_version",
        )
        self.get_facts_os_version = self.mock_facts_get_os_version.start()
        self.get_facts_os_version.return_value = self.test_version
        self.maxDiff = None

    def tearDown(self):
        super(TestVyosBgpafModule14, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_execute_show_command.stop()
        self.mock_get_os_version.stop()
        self.mock_facts_get_os_version.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_bgp_address_family_config_14.cfg"

        def load_from_file(*args, **kwargs):
            output = load_fixture(filename)
            return output

        self.execute_show_command.side_effect = load_from_file

    def test_vyos_bgp_address_family_merged_idempotent(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_address_family_merged(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", summary_only=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ospfv3", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.10.21.25",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    distribute_list=[dict(action="export", acl=10)],
                                    route_server_client=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    filter_list=[
                                        dict(action="export", path_list="list01"),
                                    ],
                                    capability=dict(orf="send"),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-setipv4-unicast aggregate-address 192.0.2.0/24 summary-only",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv4-unicast filter-list export list01",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv4-unicast capability orf prefix-list send",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast distribute-list export 10",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast route-server-client",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_replaced_idempotent(self):
        set_module_args(
            dict(
                state="replaced",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_address_family_replaced(self):
        set_module_args(
            dict(
                state="replaced",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", summary_only=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ospfv3", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.10.21.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="import", route_map="map01")],
                                ),
                                dict(
                                    afi="ipv6",
                                    distribute_list=[dict(action="export", acl=10)],
                                    route_server_client=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    filter_list=[
                                        dict(action="export", path_list="list01"),
                                    ],
                                    capability=dict(orf="send"),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp neighbor 203.0.113.5 address-family ipv6-unicast",
            "delete protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration",
            "delete protocols bgp address-family ipv6-unicast redistribute ripng",
            "delete protocols bgp address-family ipv4-unicast network 192.2.13.0/24",
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 summary-only",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv4-unicast route-map import map01",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast distribute-list export 10",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast route-server-client",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv4-unicast filter-list export list01",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv4-unicast capability orf prefix-list send",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_overridden_idempotent(self):
        set_module_args(
            dict(
                state="overridden",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_address_family_overridden(self):
        set_module_args(
            dict(
                state="overridden",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ospfv3", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.10.21.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="import", route_map="map01")],
                                ),
                                dict(
                                    afi="ipv6",
                                    distribute_list=[dict(action="export", acl=10)],
                                    route_server_client=True,
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp neighbor 203.0.113.5 address-family",
            "delete protocols bgp neighbor 192.0.2.25 address-family",
            "delete protocols bgp address-family ipv6-unicast redistribute ripng",
            "delete protocols bgp address-family ipv4 aggregate-address",
            "delete protocols bgp address-family ipv4-unicast network 192.2.13.0/24",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv4-unicast route-map import map01",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast distribute-list export 10",
            "set protocols bgp neighbor 192.10.21.25 address-family ipv6-unicast route-server-client",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_deleted(self):
        set_module_args(
            dict(
                state="deleted",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp address-family ipv4-unicast",
            "delete protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast",
            "delete protocols bgp neighbor 203.0.113.5 address-family",
        ]

        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_rendered(self):
        set_module_args(
            dict(
                state="rendered",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        rendered_cmds = [
            "set protocols bgp system-as 65536",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 route-map map01",
            "set protocols bgp address-family ipv4-unicast network 192.2.13.0/24 backdoor",
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-set",
            "set protocols bgp address-family ipv6-unicast redistribute ripng metric 20",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast route-map export map01",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration inbound",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv6-unicast attribute-unchanged next-hop",
        ]
        result = self.execute_module(changed=False)
        self.assertEqual(
            sorted(result["rendered"]),
            sorted(rendered_cmds),
            result["rendered"],
        )

    def test_vyos_bgp_address_family_parsed(self):
        commands = [
            "set protocols bgp system-as 65536",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 route-map map01",
            "set protocols bgp address-family ipv4-unicast network 192.2.13.0/24 backdoor",
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-set",
            "set protocols bgp address-family ipv6-unicast redistribute ripng metric 20",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast route-map export map01",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration inbound",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv6-unicast attribute-unchanged next-hop",
        ]

        parsed_str = "\n".join(commands)
        set_module_args(dict(running_config=parsed_str, state="parsed"))
        result = self.execute_module(changed=False)
        parsed_list = {
            "as_number": 65536,
            "address_family": [
                {
                    "afi": "ipv4",
                    "networks": [
                        {"prefix": "192.1.13.0/24", "route_map": "map01"},
                        {"prefix": "192.2.13.0/24", "backdoor": True},
                    ],
                    "aggregate_address": [{"prefix": "192.0.2.0/24", "as_set": True}],
                },
                {
                    "afi": "ipv6",
                    "redistribute": [{"protocol": "ripng", "metric": 20}],
                },
            ],
            "neighbors": [
                {
                    "neighbor_address": "192.0.2.25",
                    "address_family": [
                        {"afi": "ipv4", "soft_reconfiguration": True},
                    ],
                },
                {
                    "neighbor_address": "203.0.113.5",
                    "address_family": [
                        {
                            "afi": "ipv6",
                            "attribute_unchanged": {"next_hop": True},
                        },
                    ],
                },
            ],
        }
        self.assertEqual(sorted(parsed_list), sorted(result["parsed"]))

    def test_vyos_bgp_address_family_gathered(self):
        set_module_args(dict(state="gathered"))
        result = self.execute_module(changed=False)
        gather_list = {
            "as_number": 65536,
            "address_family": [
                {
                    "afi": "ipv4",
                    "networks": [
                        {"prefix": "192.1.13.0/24", "route_map": "map01"},
                        {"prefix": "192.2.13.0/24", "backdoor": True},
                    ],
                    "aggregate_address": [{"prefix": "192.0.2.0/24", "as_set": True}],
                },
                {
                    "afi": "ipv6",
                    "redistribute": [{"protocol": "ripng", "metric": 20}],
                },
            ],
            "neighbors": [
                {
                    "neighbor_address": "192.0.2.25",
                    "address_family": [
                        {"afi": "ipv4", "soft_reconfiguration": True},
                    ],
                },
                {
                    "neighbor_address": "203.0.113.5",
                    "address_family": [
                        {
                            "afi": "ipv6",
                            "attribute_unchanged": {"next_hop": True},
                        },
                    ],
                },
            ],
        }
        self.assertEqual(sorted(gather_list), sorted(result["gathered"]))

    def test_vyos_bgp_address_family_replaced_asn(self):
        set_module_args(
            dict(
                state="replaced",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_address_family_overridden_asn(self):
        set_module_args(
            dict(
                state="overridden",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        self.execute_module(changed=False, commands=[])

    def test_vyos_bgp_address_family_replaced_asn2(self):
        set_module_args(
            dict(
                state="replaced",
                config=dict(
                    as_number=65540,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "set protocols bgp system-as 65540",
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-set",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 route-map map01",
            "set protocols bgp address-family ipv4-unicast network 192.2.13.0/24 backdoor",
            "set protocols bgp address-family ipv6-unicast redistribute ripng metric 20",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast route-map export map01",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration inbound",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv6-unicast attribute-unchanged next-hop",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_overridden_asn2(self):
        set_module_args(
            dict(
                state="overridden",
                config=dict(
                    as_number=65540,
                    address_family=[
                        dict(
                            afi="ipv4",
                            aggregate_address=[dict(prefix="192.0.2.0/24", as_set=True)],
                            networks=[
                                dict(prefix="192.1.13.0/24", route_map="map01"),
                                dict(prefix="192.2.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng", metric=20)],
                        ),
                    ],
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.25",
                            address_family=[
                                dict(
                                    afi="ipv4",
                                    route_map=[dict(action="export", route_map="map01")],
                                    soft_reconfiguration=True,
                                ),
                            ],
                        ),
                        dict(
                            neighbor_address="203.0.113.5",
                            address_family=[
                                dict(
                                    afi="ipv6",
                                    attribute_unchanged=dict(next_hop=True),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp address-family ipv4 aggregate-address",
            "delete protocols bgp address-family ipv4 network",
            "delete protocols bgp address-family ipv6 redistribute",
            "delete protocols bgp neighbor 192.0.2.25 address-family",
            "delete protocols bgp neighbor 203.0.113.5 address-family",
            "set protocols bgp system-as 65540",
            "set protocols bgp address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-set",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 route-map map01",
            "set protocols bgp address-family ipv4-unicast network 192.2.13.0/24 backdoor",
            "set protocols bgp address-family ipv6-unicast redistribute ripng metric 20",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast route-map export map01",
            "set protocols bgp neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration inbound",
            "set protocols bgp neighbor 203.0.113.5 address-family ipv6-unicast attribute-unchanged next-hop",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_af_neighbor_vpn_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[
                                dict(
                                    afi="ipv4-vpn",
                                    route_reflector_client=True,
                                    nexthop_self=True,
                                ),
                                dict(afi="ipv6-vpn", route_reflector_client=True),
                            ],
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-vpn nexthop-self",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-vpn route-reflector-client",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv6-vpn route-reflector-client",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_af_neighbor_vpn_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_address_family_vpn_parsed_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65536,
                "neighbors": [
                    {
                        "neighbor_address": "192.0.2.1",
                        "address_family": [
                            {"afi": "ipv4", "route_reflector_client": True},
                            {
                                "afi": "ipv4-vpn",
                                "nexthop_self": True,
                                "route_reflector_client": True,
                            },
                        ],
                    },
                ],
            },
        )

    def test_vyos_bgp_af_neighbor_bare_family_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4"), dict(afi="ipv4-vpn")],
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-vpn",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_af_neighbor_bare_family_replaced(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(neighbor_address="192.0.2.1", address_family=[dict(afi="ipv6")]),
                    ],
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv6-unicast",
            ],
            filename="vyos_bgp_address_family_bare_config_14.cfg",
        )

    def test_vyos_bgp_af_neighbor_default_originate_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4", default_originate=True)],
                        ),
                        dict(
                            neighbor_address="192.0.2.2",
                            address_family=[dict(afi="ipv4", default_originate="RM-DEF")],
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast default-originate",
                "set protocols bgp neighbor 192.0.2.2 address-family ipv4-unicast default-originate route-map RM-DEF",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_af_neighbor_default_originate_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture(
                    "vyos_bgp_address_family_default_originate_parsed_14.cfg",
                ),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65536,
                "neighbors": [
                    {
                        "neighbor_address": "192.0.2.1",
                        "address_family": [{"afi": "ipv4", "default_originate": True}],
                    },
                    {
                        "neighbor_address": "192.0.2.2",
                        "address_family": [{"afi": "ipv4", "default_originate": "RM-DEF"}],
                    },
                ],
            },
        )

    def test_vyos_bgp_af_neighbor_default_originate_route_map_to_plain(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4", default_originate=True)],
                        ),
                    ],
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast default-originate",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast default-originate",
            ],
            filename="vyos_bgp_address_family_default_originate_config_14.cfg",
        )

    def test_vyos_bgp_af_neighbor_default_originate_parsed_names_stay_strings(self):
        set_module_args(
            dict(
                running_config=load_fixture(
                    "vyos_bgp_address_family_default_originate_names_parsed_14.cfg",
                ),
                state="parsed",
            ),
        )
        self.assertEqual(
            self.execute_module(changed=False)["parsed"],
            {
                "as_number": 65536,
                "neighbors": [
                    {
                        "neighbor_address": "192.0.2.1",
                        "address_family": [{"afi": "ipv4", "default_originate": "123"}],
                    },
                    {
                        "neighbor_address": "192.0.2.2",
                        "address_family": [{"afi": "ipv4", "default_originate": "True"}],
                    },
                ],
            },
        )

    def test_vyos_bgp_af_neighbor_default_originate_false_merged(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4", default_originate=False)],
                        ),
                    ],
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast default-originate",
            ],
            filename="vyos_bgp_address_family_default_originate_config_14.cfg",
        )

    def test_vyos_bgp_af_neighbor_false_options_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4", nexthop_self=False)],
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_af_neighbor_default_originate_numeric_name_rendered(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    neighbors=[
                        dict(
                            neighbor_address="192.0.2.1",
                            address_family=[dict(afi="ipv4", default_originate=123)],
                        ),
                    ],
                ),
                state="rendered",
            ),
        )
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast default-originate route-map 123",
                "set protocols bgp system-as 65536",
            ],
        )

    def _options_config(self, ipv4=None):
        if ipv4 is None:
            ipv4 = dict(
                afi="ipv4",
                attribute_unchanged=dict(as_path=True, med=True),
                capability=dict(orf="send"),
                nexthop_self=True,
                remove_private_as=True,
                route_map=[dict(action="export", route_map="RM1")],
            )
        return dict(
            as_number=65536,
            neighbors=[
                dict(
                    neighbor_address="192.0.2.1",
                    address_family=[ipv4, dict(afi="ipv4-vpn", unsupress_map="UM1")],
                ),
            ],
        )

    def test_vyos_bgp_af_neighbor_options_parsed(self):
        set_module_args(
            dict(
                running_config=load_fixture("vyos_bgp_address_family_options_config_14.cfg"),
                state="parsed",
            ),
        )
        self.assertEqual(self.execute_module(changed=False)["parsed"], self._options_config())

    def test_vyos_bgp_af_neighbor_options_merged_idempotent(self):
        set_module_args(dict(config=self._options_config(), state="merged"))
        self.execute_module(
            changed=False,
            commands=[],
            filename="vyos_bgp_address_family_options_config_14.cfg",
        )

    def test_vyos_bgp_af_neighbor_options_rendered(self):
        set_module_args(dict(config=self._options_config(), state="rendered"))
        self.assertEqual(
            sorted(self.execute_module(changed=False)["rendered"]),
            [
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast attribute-unchanged as-path",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast attribute-unchanged med",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast capability orf prefix-list send",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast nexthop-self",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast remove-private-as",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast route-map export RM1",
                "set protocols bgp neighbor 192.0.2.1 address-family ipv4-vpn unsuppress-map UM1",
                "set protocols bgp system-as 65536",
            ],
        )

    def test_vyos_bgp_af_neighbor_false_removes_only_that_option(self):
        set_module_args(
            dict(
                config=self._options_config(
                    dict(
                        afi="ipv4",
                        attribute_unchanged=dict(as_path=False),
                        nexthop_self=False,
                        remove_private_as=False,
                    ),
                ),
                state="merged",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast attribute-unchanged as-path",
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast nexthop-self",
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast remove-private-as",
            ],
            filename="vyos_bgp_address_family_options_config_14.cfg",
        )

    def test_vyos_bgp_af_neighbor_attribute_unchanged_replaced(self):
        set_module_args(
            dict(
                config=self._options_config(
                    dict(
                        afi="ipv4",
                        attribute_unchanged=dict(as_path=True),
                        capability=dict(orf="send"),
                        nexthop_self=True,
                        remove_private_as=True,
                        route_map=[dict(action="export", route_map="RM1")],
                    ),
                ),
                state="replaced",
            ),
        )
        self.execute_module(
            changed=True,
            commands=[
                "delete protocols bgp neighbor 192.0.2.1 address-family ipv4-unicast attribute-unchanged med",
            ],
            filename="vyos_bgp_address_family_options_config_14.cfg",
        )


class TestVyosBgpafOpsModule14(TestVyosModule):
    module = vyos_bgp_address_family

    def setUp(self):
        super(TestVyosBgpafOpsModule14, self).setUp()
        self.mock_get_resource_connection_config = patch(
            "ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module_base.get_resource_connection",
        )
        self.get_resource_connection_config = self.mock_get_resource_connection_config.start()

        self.mock_execute_show_command = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts."
            + "bgp_address_family.bgp_address_family.Bgp_address_familyFacts.get_device_data",
        )
        self.execute_show_command = self.mock_execute_show_command.start()
        self.mock_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.bgp_address_family.bgp_address_family.get_os_version",
        )
        self.test_version = "1.4"
        self.get_os_version = self.mock_get_os_version.start()
        self.get_os_version.return_value = self.test_version
        self.mock_facts_get_os_version = patch(
            "ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.bgp_address_family.bgp_address_family.get_os_version",
        )
        self.get_facts_os_version = self.mock_facts_get_os_version.start()
        self.get_facts_os_version.return_value = self.test_version
        self.maxDiff = None

    def tearDown(self):
        super(TestVyosBgpafOpsModule14, self).tearDown()
        self.mock_get_resource_connection_config.stop()
        self.mock_execute_show_command.stop()
        self.mock_get_os_version.stop()
        self.mock_facts_get_os_version.stop()

    def load_fixtures(self, commands=None, filename=None):
        if filename is None:
            filename = "vyos_bgp_af_ops_config_14.cfg"

        def load_from_file(*args, **kwargs):
            output = load_fixture(filename)
            return output

        self.execute_show_command.side_effect = load_from_file

    def test_vyos_bgp_address_family_merged(self):
        set_module_args(
            dict(
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            networks=[
                                dict(prefix="192.3.13.0/24", backdoor=True),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ospfv3", metric=20)],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "set protocols bgp address-family ipv4-unicast network 192.3.13.0/24 backdoor",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_replaced(self):
        set_module_args(
            dict(
                state="replaced",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            networks=[
                                dict(prefix="192.1.13.0/24", backdoor=True),
                            ],
                            redistribute=[
                                dict(protocol="ospf", metric=25),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[
                                dict(protocol="ospfv3", metric=20),
                                dict(protocol="ripng"),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp address-family ipv6-unicast redistribute ripng metric",
            "delete protocols bgp address-family ipv4-unicast network 192.2.13.0/24",
            "delete protocols bgp address-family ipv4-unicast redistribute rip",
            "set protocols bgp address-family ipv4-unicast redistribute ospf metric 25",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 backdoor",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_overridden(self):
        set_module_args(
            dict(
                state="overridden",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            networks=[
                                dict(prefix="192.1.13.0/24", backdoor=True),
                            ],
                            redistribute=[
                                dict(protocol="ospf", metric=25),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[
                                dict(protocol="ospfv3", metric=20),
                                dict(protocol="ripng"),
                            ],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp address-family ipv6-unicast redistribute ripng metric",
            "delete protocols bgp address-family ipv4-unicast network 192.2.13.0/24",
            "delete protocols bgp address-family ipv4-unicast redistribute rip",
            "set protocols bgp address-family ipv4-unicast redistribute ospf metric 25",
            "set protocols bgp address-family ipv4-unicast network 192.1.13.0/24 backdoor",
            "set protocols bgp address-family ipv6-unicast redistribute ospfv3 metric 20",
        ]
        self.execute_module(changed=True, commands=commands)

    def test_vyos_bgp_address_family_deleted(self):
        set_module_args(
            dict(
                state="deleted",
                config=dict(
                    as_number=65536,
                    address_family=[
                        dict(
                            afi="ipv4",
                            networks=[
                                dict(prefix="192.2.13.0/24"),
                            ],
                        ),
                        dict(
                            afi="ipv6",
                            redistribute=[dict(protocol="ripng")],
                        ),
                    ],
                ),
            ),
        )
        commands = [
            "delete protocols bgp address-family ipv4-unicast",
            "delete protocols bgp address-family ipv6-unicast",
        ]

        self.execute_module(changed=True, commands=commands)
