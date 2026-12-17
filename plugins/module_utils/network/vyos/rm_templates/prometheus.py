# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The Prometheus parser templates file. This contains
a list of parser definitions and associated functions that
facilitates both facts gathering and native command generation for
the given network resource.
"""

import re

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.network_template import (
    NetworkTemplate,
)


class PrometheusTemplate(NetworkTemplate):
    def __init__(self, lines=None, module=None):
        prefix = {"set": "set", "remove": "delete"}
        super(PrometheusTemplate, self).__init__(
            lines=lines,
            tmplt=self,
            prefix=prefix,
            module=module,
        )

    # Device lines reach the parser with their quotes removed (see the facts class).
    # The first matching parser wins for each line, so the catch-alls of a level come
    # after the parsers for its options. Exporter parsers compare paths from the top of
    # the configuration; blackbox module parsers compare relative to one module entry.
    # Names, addresses and other free text are rendered with tojson so that netcommon
    # keeps them as strings.
    # fmt: off
    PARSERS = [
        # set service monitoring prometheus node-exporter listen-address <address>  (one line per address)
        {
            "name": "node_exporter.listen_addresses",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+node-exporter
                \s+listen-address
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "node_exporter.listen_addresses",
            "setval": "service monitoring prometheus node-exporter listen-address {{ node_exporter.listen_addresses }}",
            "remval": "service monitoring prometheus node-exporter listen-address {{ node_exporter.listen_addresses }}",
            "result": {"node_exporter": {"listen_addresses": {"{{ value | tojson }}": "{{ value | tojson }}"}}},
        },
        # set service monitoring prometheus node-exporter port <port>
        {
            "name": "node_exporter.port",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+node-exporter
                \s+port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "node_exporter.port",
            "setval": "service monitoring prometheus node-exporter port {{ node_exporter.port }}",
            "remval": "service monitoring prometheus node-exporter port",
            "result": {"node_exporter": {"port": "{{ value }}"}},
        },
        # set service monitoring prometheus node-exporter vrf <name>
        {
            "name": "node_exporter.vrf",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+node-exporter
                \s+vrf
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "node_exporter.vrf",
            "setval": "service monitoring prometheus node-exporter vrf {{ node_exporter.vrf }}",
            "remval": "service monitoring prometheus node-exporter vrf",
            "result": {"node_exporter": {"vrf": "{{ value | tojson }}"}},
        },
        # set service monitoring prometheus node-exporter collectors textfile
        {
            "name": "node_exporter.collectors.textfile",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+node-exporter
                \s+collectors
                \s+textfile
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "node_exporter.collectors.textfile",
            "setval": "service monitoring prometheus node-exporter collectors textfile",
            "remval": "service monitoring prometheus node-exporter collectors textfile",
            "result": {"node_exporter": {"collectors": {"textfile": "{{ True }}"}}},
        },
        # set service monitoring prometheus node-exporter  (any other node-exporter line)
        {
            "name": "node_exporter",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+node-exporter
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus node-exporter",
            "remval": "service monitoring prometheus node-exporter",
            "result": {"node_exporter": {"enable": "{{ True }}"}},
        },
        # set service monitoring prometheus frr-exporter listen-address <address>  (one line per address)
        {
            "name": "frr_exporter.listen_addresses",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+listen-address
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.listen_addresses",
            "setval": "service monitoring prometheus frr-exporter listen-address {{ frr_exporter.listen_addresses }}",
            "remval": "service monitoring prometheus frr-exporter listen-address {{ frr_exporter.listen_addresses }}",
            "result": {"frr_exporter": {"listen_addresses": {"{{ value | tojson }}": "{{ value | tojson }}"}}},
        },
        # set service monitoring prometheus frr-exporter port <port>
        {
            "name": "frr_exporter.port",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.port",
            "setval": "service monitoring prometheus frr-exporter port {{ frr_exporter.port }}",
            "remval": "service monitoring prometheus frr-exporter port",
            "result": {"frr_exporter": {"port": "{{ value }}"}},
        },
        # set service monitoring prometheus frr-exporter vrf <name>
        {
            "name": "frr_exporter.vrf",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+vrf
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.vrf",
            "setval": "service monitoring prometheus frr-exporter vrf {{ frr_exporter.vrf }}",
            "remval": "service monitoring prometheus frr-exporter vrf",
            "result": {"frr_exporter": {"vrf": "{{ value | tojson }}"}},
        },
        # set service monitoring prometheus frr-exporter collector bgp accept-filtered-prefixes
        {
            "name": "frr_exporter.collector.bgp.accept_filtered_prefixes",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+accept-filtered-prefixes
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.accept_filtered_prefixes",
            "setval": "service monitoring prometheus frr-exporter collector bgp accept-filtered-prefixes",
            "remval": "service monitoring prometheus frr-exporter collector bgp accept-filtered-prefixes",
            "result": {"frr_exporter": {"collector": {"bgp": {"accept_filtered_prefixes": "{{ True }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp advertised-prefixes
        {
            "name": "frr_exporter.collector.bgp.advertised_prefixes",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+advertised-prefixes
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.advertised_prefixes",
            "setval": "service monitoring prometheus frr-exporter collector bgp advertised-prefixes",
            "remval": "service monitoring prometheus frr-exporter collector bgp advertised-prefixes",
            "result": {"frr_exporter": {"collector": {"bgp": {"advertised_prefixes": "{{ True }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp peer-group
        {
            "name": "frr_exporter.collector.bgp.peer_group",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+peer-group
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.peer_group",
            "setval": "service monitoring prometheus frr-exporter collector bgp peer-group",
            "remval": "service monitoring prometheus frr-exporter collector bgp peer-group",
            "result": {"frr_exporter": {"collector": {"bgp": {"peer_group": "{{ True }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp peer-hostname
        {
            "name": "frr_exporter.collector.bgp.peer_hostname",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+peer-hostname
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.peer_hostname",
            "setval": "service monitoring prometheus frr-exporter collector bgp peer-hostname",
            "remval": "service monitoring prometheus frr-exporter collector bgp peer-hostname",
            "result": {"frr_exporter": {"collector": {"bgp": {"peer_hostname": "{{ True }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp peer-type
        {
            "name": "frr_exporter.collector.bgp.peer_type",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+peer-type
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.peer_type",
            "setval": "service monitoring prometheus frr-exporter collector bgp peer-type",
            "remval": "service monitoring prometheus frr-exporter collector bgp peer-type",
            "result": {"frr_exporter": {"collector": {"bgp": {"peer_type": "{{ True }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp peer-description <json|plain-text>
        {
            "name": "frr_exporter.collector.bgp.peer_description",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp
                \s+peer-description
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp.peer_description",
            "setval": "service monitoring prometheus frr-exporter collector bgp peer-description {{ frr_exporter.collector.bgp.peer_description }}",
            "remval": "service monitoring prometheus frr-exporter collector bgp peer-description",
            "result": {"frr_exporter": {"collector": {"bgp": {"peer_description": "{{ value | tojson }}"}}}},
        },
        # set service monitoring prometheus frr-exporter collector bgp-l2-vpn
        {
            "name": "frr_exporter.collector.bgp_l2_vpn",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+bgp-l2-vpn
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.bgp_l2_vpn",
            "setval": "service monitoring prometheus frr-exporter collector bgp-l2-vpn",
            "remval": "service monitoring prometheus frr-exporter collector bgp-l2-vpn",
            "result": {"frr_exporter": {"collector": {"bgp_l2_vpn": "{{ True }}"}}},
        },
        # set service monitoring prometheus frr-exporter collector detailed-routes
        {
            "name": "frr_exporter.collector.detailed_routes",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+detailed-routes
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.detailed_routes",
            "setval": "service monitoring prometheus frr-exporter collector detailed-routes",
            "remval": "service monitoring prometheus frr-exporter collector detailed-routes",
            "result": {"frr_exporter": {"collector": {"detailed_routes": "{{ True }}"}}},
        },
        # set service monitoring prometheus frr-exporter collector pim
        {
            "name": "frr_exporter.collector.pim",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+pim
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.pim",
            "setval": "service monitoring prometheus frr-exporter collector pim",
            "remval": "service monitoring prometheus frr-exporter collector pim",
            "result": {"frr_exporter": {"collector": {"pim": "{{ True }}"}}},
        },
        # set service monitoring prometheus frr-exporter collector ospf-instance <id>  (one line per instance)
        {
            "name": "frr_exporter.collector.ospf_instances",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                \s+collector
                \s+ospf-instance
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "frr_exporter.collector.ospf_instances",
            "setval": "service monitoring prometheus frr-exporter collector ospf-instance {{ frr_exporter.collector.ospf_instances }}",
            "remval": "service monitoring prometheus frr-exporter collector ospf-instance {{ frr_exporter.collector.ospf_instances }}",
            "result": {"frr_exporter": {"collector": {"ospf_instances": {"{{ value }}": "{{ value }}"}}}},
        },
        # set service monitoring prometheus frr-exporter  (any other frr-exporter line)
        {
            "name": "frr_exporter",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+frr-exporter
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus frr-exporter",
            "remval": "service monitoring prometheus frr-exporter",
            "result": {"frr_exporter": {"enable": "{{ True }}"}},
        },
        # set service monitoring prometheus blackbox-exporter listen-address <address>  (one line per address)
        {
            "name": "blackbox_exporter.listen_addresses",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+listen-address
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "blackbox_exporter.listen_addresses",
            "setval": "service monitoring prometheus blackbox-exporter listen-address {{ blackbox_exporter.listen_addresses }}",
            "remval": "service monitoring prometheus blackbox-exporter listen-address {{ blackbox_exporter.listen_addresses }}",
            "result": {"blackbox_exporter": {"listen_addresses": {"{{ value | tojson }}": "{{ value | tojson }}"}}},
        },
        # set service monitoring prometheus blackbox-exporter port <port>
        {
            "name": "blackbox_exporter.port",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "blackbox_exporter.port",
            "setval": "service monitoring prometheus blackbox-exporter port {{ blackbox_exporter.port }}",
            "remval": "service monitoring prometheus blackbox-exporter port",
            "result": {"blackbox_exporter": {"port": "{{ value }}"}},
        },
        # set service monitoring prometheus blackbox-exporter vrf <name>
        {
            "name": "blackbox_exporter.vrf",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+vrf
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "blackbox_exporter.vrf",
            "setval": "service monitoring prometheus blackbox-exporter vrf {{ blackbox_exporter.vrf }}",
            "remval": "service monitoring prometheus blackbox-exporter vrf",
            "result": {"blackbox_exporter": {"vrf": "{{ value | tojson }}"}},
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name> query-name <value>
        {
            "name": "blackbox_exporter.dns.query_name",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                \s+query-name
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "query_name",
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} query-name {{ query_name }}",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} query-name",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "dns": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "query_name": "{{ value | tojson }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name> query-type <value>
        {
            "name": "blackbox_exporter.dns.query_type",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                \s+query-type
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "query_type",
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} query-type {{ query_type }}",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} query-type",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "dns": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "query_type": "{{ value | tojson }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name> timeout <value>
        {
            "name": "blackbox_exporter.dns.timeout",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                \s+timeout
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "timeout",
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} timeout {{ timeout }}",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} timeout",
            "result": {"blackbox_exporter": {"modules": {"dns": {"{{ name | tojson }}": {"name": "{{ name | tojson }}", "timeout": "{{ value }}"}}}}},
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name> preferred-ip-protocol <value>
        {
            "name": "blackbox_exporter.dns.preferred_ip_protocol",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                \s+preferred-ip-protocol
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "preferred_ip_protocol",
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} preferred-ip-protocol {{ preferred_ip_protocol }}",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} preferred-ip-protocol",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "dns": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "preferred_ip_protocol": "{{ value | tojson }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name> ip-protocol-fallback
        {
            "name": "blackbox_exporter.dns.ip_protocol_fallback",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                \s+ip-protocol-fallback
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "ip_protocol_fallback",
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} ip-protocol-fallback",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }} ip-protocol-fallback",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "dns": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "ip_protocol_fallback": "{{ True }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules dns name <name>  (any other line of the module)
        {
            "name": "blackbox_exporter.dns",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+dns
                \s+name
                \s+(?P<name>\S+)
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }}",
            "remval": "service monitoring prometheus blackbox-exporter modules dns name {{ name }}",
            "result": {"blackbox_exporter": {"modules": {"dns": {"{{ name | tojson }}": {"name": "{{ name | tojson }}"}}}}},
        },
        # set service monitoring prometheus blackbox-exporter modules icmp name <name> timeout <value>
        {
            "name": "blackbox_exporter.icmp.timeout",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+icmp
                \s+name
                \s+(?P<name>\S+)
                \s+timeout
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "timeout",
            "setval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} timeout {{ timeout }}",
            "remval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} timeout",
            "result": {"blackbox_exporter": {"modules": {"icmp": {"{{ name | tojson }}": {"name": "{{ name | tojson }}", "timeout": "{{ value }}"}}}}},
        },
        # set service monitoring prometheus blackbox-exporter modules icmp name <name> preferred-ip-protocol <value>
        {
            "name": "blackbox_exporter.icmp.preferred_ip_protocol",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+icmp
                \s+name
                \s+(?P<name>\S+)
                \s+preferred-ip-protocol
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "preferred_ip_protocol",
            "setval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} preferred-ip-protocol {{ preferred_ip_protocol }}",
            "remval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} preferred-ip-protocol",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "icmp": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "preferred_ip_protocol": "{{ value | tojson }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules icmp name <name> ip-protocol-fallback
        {
            "name": "blackbox_exporter.icmp.ip_protocol_fallback",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+icmp
                \s+name
                \s+(?P<name>\S+)
                \s+ip-protocol-fallback
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "ip_protocol_fallback",
            "setval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} ip-protocol-fallback",
            "remval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }} ip-protocol-fallback",
            "result": {
                "blackbox_exporter": {
                    "modules": {
                        "icmp": {
                            "{{ name | tojson }}": {"name": "{{ name | tojson }}", "ip_protocol_fallback": "{{ True }}"},
                        },
                    },
                },
            },
        },
        # set service monitoring prometheus blackbox-exporter modules icmp name <name>  (any other line of the module)
        {
            "name": "blackbox_exporter.icmp",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                \s+modules
                \s+icmp
                \s+name
                \s+(?P<name>\S+)
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }}",
            "remval": "service monitoring prometheus blackbox-exporter modules icmp name {{ name }}",
            "result": {"blackbox_exporter": {"modules": {"icmp": {"{{ name | tojson }}": {"name": "{{ name | tojson }}"}}}}},
        },
        # set service monitoring prometheus blackbox-exporter  (any other blackbox-exporter line)
        {
            "name": "blackbox_exporter",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+blackbox-exporter
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus blackbox-exporter",
            "remval": "service monitoring prometheus blackbox-exporter",
            "result": {"blackbox_exporter": {"enable": "{{ True }}"}},
        },
        # set service monitoring prometheus vpp-exporter port <port>
        {
            "name": "vpp_exporter.port",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+vpp-exporter
                \s+port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "vpp_exporter.port",
            "setval": "service monitoring prometheus vpp-exporter port {{ vpp_exporter.port }}",
            "remval": "service monitoring prometheus vpp-exporter port",
            "result": {"vpp_exporter": {"port": "{{ value }}"}},
        },
        # set service monitoring prometheus vpp-exporter vrf <name>
        {
            "name": "vpp_exporter.vrf",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+vpp-exporter
                \s+vrf
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "vpp_exporter.vrf",
            "setval": "service monitoring prometheus vpp-exporter vrf {{ vpp_exporter.vrf }}",
            "remval": "service monitoring prometheus vpp-exporter vrf",
            "result": {"vpp_exporter": {"vrf": "{{ value | tojson }}"}},
        },
        # set service monitoring prometheus vpp-exporter stat-group <group>  (one line per group)
        {
            "name": "vpp_exporter.stat_groups",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+vpp-exporter
                \s+stat-group
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "vpp_exporter.stat_groups",
            "setval": "service monitoring prometheus vpp-exporter stat-group {{ vpp_exporter.stat_groups }}",
            "remval": "service monitoring prometheus vpp-exporter stat-group {{ vpp_exporter.stat_groups }}",
            "result": {"vpp_exporter": {"stat_groups": {"{{ value | tojson }}": "{{ value | tojson }}"}}},
        },
        # set service monitoring prometheus vpp-exporter  (any other vpp-exporter line)
        {
            "name": "vpp_exporter",
            "getval": re.compile(
                r"""
                ^set
                \s+service
                \s+monitoring
                \s+prometheus
                \s+vpp-exporter
                (?:\s.*)?$""",
                re.VERBOSE,
            ),
            "setval": "service monitoring prometheus vpp-exporter",
            "remval": "service monitoring prometheus vpp-exporter",
            "result": {"vpp_exporter": {"enable": "{{ True }}"}},
        },

    ]
    # fmt: on
