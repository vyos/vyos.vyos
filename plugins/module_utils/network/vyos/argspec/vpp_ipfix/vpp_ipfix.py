# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The arg spec for the vyos_vpp_ipfix module
"""


class Vpp_ipfixArgs(object):  # pylint: disable=R0903
    """The arg spec for the vyos_vpp_ipfix module"""

    argument_spec = {
        "config": {
            "type": "dict",
            "options": {
                "active_timeout": {"type": "int"},
                "inactive_timeout": {"type": "int"},
                "flowprobe_record": {
                    "type": "list",
                    "elements": "str",
                    "choices": ["l2", "l3", "l4"],
                },
                "collectors": {
                    "type": "list",
                    "elements": "dict",
                    "options": {
                        "address": {"type": "str", "required": True},
                        "port": {"type": "int"},
                        "path_mtu": {"type": "int"},
                        "source_address": {"type": "str"},
                        "template_interval": {"type": "int"},
                        "udp_checksum": {"type": "bool"},
                    },
                },
                "interfaces": {
                    "type": "list",
                    "elements": "dict",
                    "options": {
                        "name": {"type": "str", "required": True},
                        "direction": {"type": "str", "choices": ["rx", "tx", "both"]},
                        "flow_variant": {"type": "str", "choices": ["l2", "ipv4", "ipv6"]},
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
