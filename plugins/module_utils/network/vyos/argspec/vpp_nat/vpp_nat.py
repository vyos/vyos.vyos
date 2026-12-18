# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The arg spec for the vyos_vpp_nat module
"""

PROTOCOLS = ["all", "icmp", "tcp", "udp"]


class Vpp_natArgs(object):  # pylint: disable=R0903
    """The arg spec for the vyos_vpp_nat module"""

    argument_spec = {
        "config": {
            "type": "dict",
            "options": {
                "cgnat": {
                    "type": "dict",
                    "options": {
                        "interfaces": {
                            "type": "dict",
                            "options": {
                                "inside": {"type": "list", "elements": "str"},
                                "outside": {"type": "list", "elements": "str"},
                            },
                        },
                        "rules": {
                            "type": "list",
                            "elements": "dict",
                            "options": {
                                "number": {"type": "int", "required": True},
                                "description": {"type": "str"},
                                "inside_prefix": {"type": "str"},
                                "outside_prefix": {"type": "str"},
                            },
                        },
                        "exclude": {
                            "type": "dict",
                            "options": {
                                "rules": {
                                    "type": "list",
                                    "elements": "dict",
                                    "options": {
                                        "number": {"type": "int", "required": True},
                                        "description": {"type": "str"},
                                        "local_address": {"type": "str"},
                                        "local_port": {"type": "int"},
                                        "protocol": {"type": "str", "choices": PROTOCOLS},
                                    },
                                },
                            },
                        },
                        "timeout": {
                            "type": "dict",
                            "options": {
                                "icmp": {"type": "int"},
                                "tcp_established": {"type": "int"},
                                "tcp_transitory": {"type": "int"},
                                "udp": {"type": "int"},
                            },
                        },
                    },
                },
            },
        },
        "running_config": {"type": "str"},
        "state": {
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
            "type": "str",
        },
    }  # pylint: disable=C0301
