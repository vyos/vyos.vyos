# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The Vpp_ipfix parser templates file. This contains
a list of parser definitions and associated functions that
facilitates both facts gathering and native command generation for
the given network resource.
"""

import re

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.network_template import (
    NetworkTemplate,
)


class Vpp_ipfixTemplate(NetworkTemplate):
    def __init__(self, lines=None, module=None):
        prefix = {"set": "set", "remove": "delete"}
        super(Vpp_ipfixTemplate, self).__init__(
            lines=lines,
            tmplt=self,
            prefix=prefix,
            module=module,
        )

    # Device lines reach the parser with their quotes removed (see the facts class).
    # The first matching parser wins for each line, so the catch-alls of a level come
    # after the parsers for its options. Each parser's compval is relative to the entity
    # its setval renders: the ipfix node, a collector or an interface. Addresses and
    # names are rendered with tojson so that netcommon keeps them as strings.
    # fmt: off
    PARSERS = [
        # set vpp ipfix active-timeout <seconds>
        {
            "name": "active_timeout",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+active-timeout
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "setval": "vpp ipfix active-timeout {{ active_timeout }}",
            "remval": "vpp ipfix active-timeout",
            "result": {"active_timeout": "{{ value }}"},
        },
        # set vpp ipfix inactive-timeout <seconds>
        {
            "name": "inactive_timeout",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+inactive-timeout
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "setval": "vpp ipfix inactive-timeout {{ inactive_timeout }}",
            "remval": "vpp ipfix inactive-timeout",
            "result": {"inactive_timeout": "{{ value }}"},
        },
        # set vpp ipfix flowprobe-record <l2|l3|l4>  (one line per value)
        {
            "name": "flowprobe_record",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+flowprobe-record
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "setval": "vpp ipfix flowprobe-record {{ flowprobe_record }}",
            "remval": "vpp ipfix flowprobe-record {{ flowprobe_record }}",
            "result": {"flowprobe_record": {"{{ value | tojson }}": "{{ value | tojson }}"}},
        },
        # set vpp ipfix collector <address> port <port>
        {
            "name": "collector.port",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                \s+port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "port",
            "setval": "vpp ipfix collector {{ address }} port {{ port }}",
            "remval": "vpp ipfix collector {{ address }} port",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {
                        "address": "{{ address | tojson }}",
                        "port": "{{ value }}",
                    },
                },
            },
        },
        # set vpp ipfix collector <address> path-mtu <bytes>
        {
            "name": "collector.path_mtu",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                \s+path-mtu
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "path_mtu",
            "setval": "vpp ipfix collector {{ address }} path-mtu {{ path_mtu }}",
            "remval": "vpp ipfix collector {{ address }} path-mtu",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {
                        "address": "{{ address | tojson }}",
                        "path_mtu": "{{ value }}",
                    },
                },
            },
        },
        # set vpp ipfix collector <address> source-address <address>
        {
            "name": "collector.source_address",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                \s+source-address
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "source_address",
            "setval": "vpp ipfix collector {{ address }} source-address {{ source_address }}",
            "remval": "vpp ipfix collector {{ address }} source-address",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {
                        "address": "{{ address | tojson }}",
                        "source_address": "{{ value | tojson }}",
                    },
                },
            },
        },
        # set vpp ipfix collector <address> template-interval <seconds>
        {
            "name": "collector.template_interval",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                \s+template-interval
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "template_interval",
            "setval": "vpp ipfix collector {{ address }} template-interval {{ template_interval }}",
            "remval": "vpp ipfix collector {{ address }} template-interval",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {
                        "address": "{{ address | tojson }}",
                        "template_interval": "{{ value }}",
                    },
                },
            },
        },
        # set vpp ipfix collector <address> udp-checksum
        {
            "name": "collector.udp_checksum",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                \s+(?P<value>udp-checksum)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "udp_checksum",
            "setval": "vpp ipfix collector {{ address }} udp-checksum",
            "remval": "vpp ipfix collector {{ address }} udp-checksum",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {
                        "address": "{{ address | tojson }}",
                        "udp_checksum": "{{ True if value is defined }}",
                    },
                },
            },
        },
        # set vpp ipfix collector <address>  (any other collector line)
        {
            "name": "collector",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+collector
                \s+(?P<address>\S+)
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "vpp ipfix collector {{ address }}",
            "remval": "vpp ipfix collector {{ address }}",
            "result": {
                "collectors": {
                    "{{ address | tojson }}": {"address": "{{ address | tojson }}"},
                },
            },
        },
        # set vpp ipfix interface <name> direction <rx|tx|both>
        {
            "name": "interface.direction",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+interface
                \s+(?P<name>\S+)
                \s+direction
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "direction",
            "setval": "vpp ipfix interface {{ name }} direction {{ direction }}",
            "remval": "vpp ipfix interface {{ name }} direction",
            "result": {
                "interfaces": {
                    "{{ name | tojson }}": {
                        "name": "{{ name | tojson }}",
                        "direction": "{{ value | tojson }}",
                    },
                },
            },
        },
        # set vpp ipfix interface <name> flow-variant <l2|ipv4|ipv6>
        {
            "name": "interface.flow_variant",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+interface
                \s+(?P<name>\S+)
                \s+flow-variant
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "flow_variant",
            "setval": "vpp ipfix interface {{ name }} flow-variant {{ flow_variant }}",
            "remval": "vpp ipfix interface {{ name }} flow-variant",
            "result": {
                "interfaces": {
                    "{{ name | tojson }}": {
                        "name": "{{ name | tojson }}",
                        "flow_variant": "{{ value | tojson }}",
                    },
                },
            },
        },
        # set vpp ipfix interface <name>  (any other interface line)
        {
            "name": "interface",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+ipfix
                \s+interface
                \s+(?P<name>\S+)
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "vpp ipfix interface {{ name }}",
            "remval": "vpp ipfix interface {{ name }}",
            "result": {
                "interfaces": {
                    "{{ name | tojson }}": {"name": "{{ name | tojson }}"},
                },
            },
        },
    ]
    # fmt: on
