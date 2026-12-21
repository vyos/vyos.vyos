# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The arg spec for the vyos_prometheus module
"""

PROBE_OPTIONS = {
    "timeout": {"type": "int"},
    "preferred_ip_protocol": {"type": "str", "choices": ["ipv4", "ipv6"]},
    "ip_protocol_fallback": {"type": "bool"},
}

STAT_GROUPS = [
    "interfaces",
    "err",
    "buffer-pools",
    "system",
    "workers",
    "nodes",
    "memory",
    "nat44",
    "acl",
]


class PrometheusArgs(object):  # pylint: disable=R0903
    """The arg spec for the vyos_prometheus module"""

    argument_spec = {
        "config": {
            "type": "dict",
            "options": {
                "node_exporter": {
                    "type": "dict",
                    "options": {
                        "enable": {"type": "bool"},
                        "listen_addresses": {"type": "list", "elements": "str"},
                        "port": {"type": "int"},
                        "vrf": {"type": "str"},
                        "collectors": {
                            "type": "dict",
                            "options": {"textfile": {"type": "bool"}},
                        },
                    },
                },
                "frr_exporter": {
                    "type": "dict",
                    "options": {
                        "enable": {"type": "bool"},
                        "listen_addresses": {"type": "list", "elements": "str"},
                        "port": {"type": "int"},
                        "vrf": {"type": "str"},
                        "collector": {
                            "type": "dict",
                            "options": {
                                "bgp": {
                                    "type": "dict",
                                    "options": {
                                        "accept_filtered_prefixes": {"type": "bool"},
                                        "advertised_prefixes": {"type": "bool"},
                                        "peer_description": {
                                            "type": "str",
                                            "choices": ["json", "plain-text"],
                                        },
                                        "peer_group": {"type": "bool"},
                                        "peer_hostname": {"type": "bool"},
                                        "peer_type": {"type": "bool"},
                                    },
                                },
                                "bgp_l2_vpn": {"type": "bool"},
                                "detailed_routes": {"type": "bool"},
                                "ospf_instances": {"type": "list", "elements": "int"},
                                "pim": {"type": "bool"},
                            },
                        },
                    },
                },
                "blackbox_exporter": {
                    "type": "dict",
                    "options": {
                        "enable": {"type": "bool"},
                        "listen_addresses": {"type": "list", "elements": "str"},
                        "port": {"type": "int"},
                        "vrf": {"type": "str"},
                        "modules": {
                            "type": "dict",
                            "options": {
                                "dns": {
                                    "type": "list",
                                    "elements": "dict",
                                    "options": dict(
                                        {
                                            "name": {"type": "str", "required": True},
                                            "query_name": {"type": "str"},
                                            "query_type": {"type": "str"},
                                        },
                                        **PROBE_OPTIONS,
                                    ),
                                },
                                "icmp": {
                                    "type": "list",
                                    "elements": "dict",
                                    "options": dict(
                                        {"name": {"type": "str", "required": True}},
                                        **PROBE_OPTIONS,
                                    ),
                                },
                            },
                        },
                    },
                },
                "vpp_exporter": {
                    "type": "dict",
                    "options": {
                        "enable": {"type": "bool"},
                        "port": {"type": "int"},
                        "vrf": {"type": "str"},
                        "stat_groups": {
                            "type": "list",
                            "elements": "str",
                            "choices": STAT_GROUPS,
                        },
                    },
                },
            },
        },
        "running_config": {"type": "str"},
        "state": {
            "type": "str",
            "choices": [
                "merged",
                "replaced",
                "overridden",
                "deleted",
                "gathered",
                "rendered",
                "parsed",
            ],
            "default": "merged",
        },
    }  # pylint: disable=C0301
