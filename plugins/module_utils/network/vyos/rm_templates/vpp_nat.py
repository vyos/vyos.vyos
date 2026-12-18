# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The Vpp_nat parser templates file. This contains
a list of parser definitions and associated functions that
facilitates both facts gathering and native command generation for
the given network resource.
"""

import re

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.network_template import (
    NetworkTemplate,
)


class Vpp_natTemplate(NetworkTemplate):
    def __init__(self, lines=None, module=None):
        prefix = {"set": "set", "remove": "delete"}
        super(Vpp_natTemplate, self).__init__(lines=lines, tmplt=self, prefix=prefix, module=module)

    # Device lines reach the parser with their quotes removed (see the facts class).
    # The first matching parser wins for each line, so the catch-all of a rule comes
    # after its options.
    PARSERS = [
        # set vpp nat cgnat interface inside <interface>
        {
            "name": "cgnat.interfaces.inside",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+interface
                \s+inside
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.interfaces.inside",
            "setval": "vpp nat cgnat interface inside {{ cgnat.interfaces.inside }}",
            "result": {
                "cgnat": {
                    "interfaces": {
                        "inside": {"{{ value | tojson }}": "{{ value | tojson }}"},
                    },
                },
            },
        },
        # set vpp nat cgnat interface outside <interface>
        {
            "name": "cgnat.interfaces.outside",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+interface
                \s+outside
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.interfaces.outside",
            "setval": "vpp nat cgnat interface outside {{ cgnat.interfaces.outside }}",
            "result": {
                "cgnat": {
                    "interfaces": {
                        "outside": {"{{ value | tojson }}": "{{ value | tojson }}"},
                    },
                },
            },
        },
        # set vpp nat cgnat rule <n> description <value>
        {
            "name": "cgnat.rules.description",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+rule
                \s+(?P<number>\d+)
                \s+description
                \s+(?P<value>.+?)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "description",
            "setval": "vpp nat cgnat rule {{ number }} description '{{ description }}'",
            "remval": "vpp nat cgnat rule {{ number }} description",
            "result": {
                "cgnat": {
                    "rules": {
                        "{{ number }}": {
                            "number": "{{ number }}",
                            "description": "{{ value | tojson }}",
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat rule <n> inside-prefix <value>
        {
            "name": "cgnat.rules.inside_prefix",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+rule
                \s+(?P<number>\d+)
                \s+inside-prefix
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "inside_prefix",
            "setval": "vpp nat cgnat rule {{ number }} inside-prefix {{ inside_prefix }}",
            "remval": "vpp nat cgnat rule {{ number }} inside-prefix",
            "result": {
                "cgnat": {
                    "rules": {
                        "{{ number }}": {
                            "number": "{{ number }}",
                            "inside_prefix": "{{ value | tojson }}",
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat rule <n> outside-prefix <value>
        {
            "name": "cgnat.rules.outside_prefix",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+rule
                \s+(?P<number>\d+)
                \s+outside-prefix
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "outside_prefix",
            "setval": "vpp nat cgnat rule {{ number }} outside-prefix {{ outside_prefix }}",
            "remval": "vpp nat cgnat rule {{ number }} outside-prefix",
            "result": {
                "cgnat": {
                    "rules": {
                        "{{ number }}": {
                            "number": "{{ number }}",
                            "outside_prefix": "{{ value | tojson }}",
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat rule <n>  (any other line of the rule)
        {
            "name": "cgnat.rules",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+rule
                \s+(?P<number>\d+)
                (?:\s.*)?
                \s*$""",
                re.VERBOSE,
            ),
            "setval": "vpp nat cgnat rule {{ number }}",
            "remval": "vpp nat cgnat rule {{ number }}",
            "result": {
                "cgnat": {
                    "rules": {
                        "{{ number }}": {
                            "number": "{{ number }}",
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat exclude rule <n> description <value>
        {
            "name": "cgnat.exclude.rules.description",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+exclude
                \s+rule
                \s+(?P<number>\d+)
                \s+description
                \s+(?P<value>.+?)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "description",
            "setval": "vpp nat cgnat exclude rule {{ number }} description '{{ description }}'",
            "remval": "vpp nat cgnat exclude rule {{ number }} description",
            "result": {
                "cgnat": {
                    "exclude": {
                        "rules": {
                            "{{ number }}": {
                                "number": "{{ number }}",
                                "description": "{{ value | tojson }}",
                            },
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat exclude rule <n> local-address <value>
        {
            "name": "cgnat.exclude.rules.local_address",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+exclude
                \s+rule
                \s+(?P<number>\d+)
                \s+local-address
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "local_address",
            "setval": "vpp nat cgnat exclude rule {{ number }} local-address {{ local_address }}",
            "remval": "vpp nat cgnat exclude rule {{ number }} local-address",
            "result": {
                "cgnat": {
                    "exclude": {
                        "rules": {
                            "{{ number }}": {
                                "number": "{{ number }}",
                                "local_address": "{{ value | tojson }}",
                            },
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat exclude rule <n> local-port <value>
        {
            "name": "cgnat.exclude.rules.local_port",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+exclude
                \s+rule
                \s+(?P<number>\d+)
                \s+local-port
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "local_port",
            "setval": "vpp nat cgnat exclude rule {{ number }} local-port {{ local_port }}",
            "remval": "vpp nat cgnat exclude rule {{ number }} local-port",
            "result": {
                "cgnat": {
                    "exclude": {
                        "rules": {
                            "{{ number }}": {
                                "number": "{{ number }}",
                                "local_port": "{{ value }}",
                            },
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat exclude rule <n> protocol <value>
        {
            "name": "cgnat.exclude.rules.protocol",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+exclude
                \s+rule
                \s+(?P<number>\d+)
                \s+protocol
                \s+(?P<value>\S+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "protocol",
            "setval": "vpp nat cgnat exclude rule {{ number }} protocol {{ protocol }}",
            "remval": "vpp nat cgnat exclude rule {{ number }} protocol",
            "result": {
                "cgnat": {
                    "exclude": {
                        "rules": {
                            "{{ number }}": {
                                "number": "{{ number }}",
                                "protocol": "{{ value }}",
                            },
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat exclude rule <n>  (any other line of the rule)
        {
            "name": "cgnat.exclude.rules",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+exclude
                \s+rule
                \s+(?P<number>\d+)
                (?:\s.*)?
                \s*$""",
                re.VERBOSE,
            ),
            "setval": "vpp nat cgnat exclude rule {{ number }}",
            "remval": "vpp nat cgnat exclude rule {{ number }}",
            "result": {
                "cgnat": {
                    "exclude": {
                        "rules": {
                            "{{ number }}": {
                                "number": "{{ number }}",
                            },
                        },
                    },
                },
            },
        },
        # set vpp nat cgnat timeout icmp <seconds>
        {
            "name": "cgnat.timeout.icmp",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+timeout
                \s+icmp
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.timeout.icmp",
            "setval": "vpp nat cgnat timeout icmp {{ cgnat.timeout.icmp }}",
            "remval": "vpp nat cgnat timeout icmp",
            "result": {
                "cgnat": {
                    "timeout": {
                        "icmp": "{{ value }}",
                    },
                },
            },
        },
        # set vpp nat cgnat timeout tcp-established <seconds>
        {
            "name": "cgnat.timeout.tcp_established",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+timeout
                \s+tcp-established
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.timeout.tcp_established",
            "setval": "vpp nat cgnat timeout tcp-established {{ cgnat.timeout.tcp_established }}",
            "remval": "vpp nat cgnat timeout tcp-established",
            "result": {
                "cgnat": {
                    "timeout": {
                        "tcp_established": "{{ value }}",
                    },
                },
            },
        },
        # set vpp nat cgnat timeout tcp-transitory <seconds>
        {
            "name": "cgnat.timeout.tcp_transitory",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+timeout
                \s+tcp-transitory
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.timeout.tcp_transitory",
            "setval": "vpp nat cgnat timeout tcp-transitory {{ cgnat.timeout.tcp_transitory }}",
            "remval": "vpp nat cgnat timeout tcp-transitory",
            "result": {
                "cgnat": {
                    "timeout": {
                        "tcp_transitory": "{{ value }}",
                    },
                },
            },
        },
        # set vpp nat cgnat timeout udp <seconds>
        {
            "name": "cgnat.timeout.udp",
            "getval": re.compile(
                r"""
                ^set
                \s+vpp
                \s+nat
                \s+cgnat
                \s+timeout
                \s+udp
                \s+(?P<value>\d+)
                \s*$""",
                re.VERBOSE,
            ),
            "compval": "cgnat.timeout.udp",
            "setval": "vpp nat cgnat timeout udp {{ cgnat.timeout.udp }}",
            "remval": "vpp nat cgnat timeout udp",
            "result": {
                "cgnat": {
                    "timeout": {
                        "udp": "{{ value }}",
                    },
                },
            },
        },
    ]
