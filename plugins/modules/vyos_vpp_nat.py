#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""
The module file for vyos_vpp_nat
"""

from __future__ import absolute_import, division, print_function


__metaclass__ = type

DOCUMENTATION = """
module: vyos_vpp_nat
version_added: 7.0.0
short_description: VPP dataplane NAT resource module
description:
  - This module manages Network Address Translation in the accelerated dataplane (VPP) on
    devices running VyOS, with the interfaces chosen as inside or outside per interface.
  - Supported is carrier-grade NAT (CGNAT) - its inside and outside interfaces, translation
    rules, exclude rules and session timeouts.
author:
  - Evgeny Molotkov (@omnom62)
notes:
  - Written against the VyOS 1.5.2 CLI schema (rolling).
  - This module works with connection C(network_cli).
  - This module manages NAT in the dataplane only. NAT in the kernel, configured under
    C(nat), is managed by the M(vyos.vyos.vyos_nat) module.
  - The dataplane NAT configuration is a single resource. I(state=replaced) replaces each
    section that is given (for example I(cgnat)) as a whole and leaves the other sections
    alone; I(state=overridden) replaces all of it, deleting the sections that are not given.
    I(state=deleted) deletes each section given as a whole (give it as an empty dict, for
    example I(cgnat) set to C({})), or all of C(vpp nat) without I(config); to remove single
    rules, use I(state=replaced).
  - VyOS checks the configuration at commit - for example, CGNAT needs inside and outside
    interfaces that are dataplane interfaces and at least one rule with both prefixes, an
    interface cannot be both inside and outside, and an exclude rule needs protocol and local
    port together. The module leaves these checks to VyOS.
  - CGNAT reserves dataplane memory for every inside address, so the size of the inside
    prefixes is bounded by the dataplane main heap (C(vpp settings resource-allocation memory
    main-heap-size)). With a 1G heap, an inside /16 made the dataplane fail at commit while
    an inside /24 worked.
  - When not configured, VyOS uses its own defaults (for example the CGNAT timeouts and the
    exclude rule protocol C(all)); the module reports only configured values.
options:
  config:
    description: The dataplane NAT configuration.
    type: dict
    suboptions:
      cgnat:
        description: Carrier-grade NAT (CGNAT).
        type: dict
        suboptions:
          interfaces:
            description: The interfaces CGNAT translates between, chosen per interface.
            type: dict
            suboptions:
              inside:
                description: The inside interfaces, facing the subscribers.
                type: list
                elements: str
              outside:
                description: The outside interfaces, facing the public network.
                type: list
                elements: str
          rules:
            description: The CGNAT translation rules.
            type: list
            elements: dict
            suboptions:
              number:
                description: The rule number.
                type: int
                required: true
              description:
                description: The rule description.
                type: str
              inside_prefix:
                description: The inside IPv4 prefix, for example C(100.64.0.0/24).
                type: str
              outside_prefix:
                description: The outside IPv4 prefix it is translated to, for example C(203.0.113.0/28).
                type: str
          exclude:
            description: Traffic that is not translated by CGNAT.
            type: dict
            suboptions:
              rules:
                description: The exclude rules.
                type: list
                elements: dict
                suboptions:
                  number:
                    description: The rule number.
                    type: int
                    required: true
                  description:
                    description: The rule description.
                    type: str
                  local_address:
                    description: The IPv4 address of the inside device.
                    type: str
                  local_port:
                    description: The port of the inside device (1-65535).
                    type: int
                  protocol:
                    description: The protocol; VyOS uses C(all) when it is not configured.
                    type: str
                    choices: ["all", "icmp", "tcp", "udp"]
          timeout:
            description: The CGNAT session timeouts, in seconds.
            type: dict
            suboptions:
              icmp:
                description: The ICMP session timeout.
                type: int
              tcp_established:
                description: The timeout of established TCP sessions.
                type: int
              tcp_transitory:
                description: The timeout of transitory TCP sessions.
                type: int
              udp:
                description: The UDP session timeout.
                type: int
  running_config:
    description:
      - This option is used only with state I(parsed).
      - The value of this option should be the output received from the VyOS device by
        executing the command B(show configuration commands | grep 'vpp nat').
      - The state I(parsed) reads the configuration from C(running_config) option and
        transforms it into Ansible structured data as per the resource module's argspec
        and the value is then returned in the I(parsed) key within the result.
    type: str
  state:
    description:
      - The state the configuration should be left in.
    type: str
    choices:
      - merged
      - replaced
      - overridden
      - deleted
      - gathered
      - rendered
      - parsed
    default: merged
"""

EXAMPLES = """
# Using merged

# Before state:
# -------------
#
# vyos@vyos:~$ show configuration commands | grep 'vpp nat'
#

- name: Translate the subscriber range on eth1 to the public range on eth0
  vyos.vyos.vyos_vpp_nat:
    config:
      cgnat:
        interfaces:
          inside:
            - eth1
          outside:
            - eth0
        rules:
          - number: 10
            description: Subscribers
            inside_prefix: 100.64.0.0/24
            outside_prefix: 203.0.113.0/28
        exclude:
          rules:
            - number: 10
              local_address: 100.64.0.10
              local_port: 22
              protocol: tcp
        timeout:
          udp: 120
    state: merged

# Task output
# -----------
#
#    commands:
#      - set vpp nat cgnat timeout udp 120
#      - set vpp nat cgnat interface inside eth1
#      - set vpp nat cgnat interface outside eth0
#      - set vpp nat cgnat rule 10 description 'Subscribers'
#      - set vpp nat cgnat rule 10 inside-prefix 100.64.0.0/24
#      - set vpp nat cgnat rule 10 outside-prefix 203.0.113.0/28
#      - set vpp nat cgnat exclude rule 10 local-address 100.64.0.10
#      - set vpp nat cgnat exclude rule 10 local-port 22
#      - set vpp nat cgnat exclude rule 10 protocol tcp

# Using replaced

# Before state:
# -------------
#
# set vpp nat cgnat exclude rule 10 local-address '100.64.0.10'
# set vpp nat cgnat exclude rule 10 local-port '22'
# set vpp nat cgnat exclude rule 10 protocol 'tcp'
# set vpp nat cgnat interface inside 'eth1'
# set vpp nat cgnat interface outside 'eth0'
# set vpp nat cgnat rule 10 description 'Subscribers'
# set vpp nat cgnat rule 10 inside-prefix '100.64.0.0/24'
# set vpp nat cgnat rule 10 outside-prefix '203.0.113.0/28'
# set vpp nat cgnat timeout udp '120'

- name: Replace CGNAT - a second subscriber range, no exclude rules, default timeouts
  vyos.vyos.vyos_vpp_nat:
    config:
      cgnat:
        interfaces:
          inside:
            - eth1
          outside:
            - eth0
        rules:
          - number: 10
            description: Subscribers
            inside_prefix: 100.64.0.0/24
            outside_prefix: 203.0.113.0/28
          - number: 20
            inside_prefix: 100.65.0.0/24
            outside_prefix: 198.51.100.0/28
    state: replaced

# Task output
# -----------
#
#    commands:
#      - delete vpp nat cgnat timeout udp
#      - set vpp nat cgnat rule 20 inside-prefix 100.65.0.0/24
#      - set vpp nat cgnat rule 20 outside-prefix 198.51.100.0/28
#      - delete vpp nat cgnat exclude rule 10

# Using overridden

- name: Override the dataplane NAT configuration with this CGNAT configuration
  vyos.vyos.vyos_vpp_nat:
    config:
      cgnat:
        interfaces:
          inside:
            - eth2
          outside:
            - eth0
        rules:
          - number: 10
            inside_prefix: 100.64.0.0/24
            outside_prefix: 203.0.113.0/28
    state: overridden

# Using deleted

- name: Delete CGNAT
  vyos.vyos.vyos_vpp_nat:
    config:
      cgnat: {}
    state: deleted

# Task output
# -----------
#
#    commands:
#      - delete vpp nat cgnat

- name: Delete all of the dataplane NAT configuration
  vyos.vyos.vyos_vpp_nat:
    state: deleted

# Task output
# -----------
#
#    commands:
#      - delete vpp nat

# Using gathered

- name: Gather the dataplane NAT configuration
  vyos.vyos.vyos_vpp_nat:
    state: gathered

# Task output
# -----------
#
#    gathered:
#      cgnat:
#        interfaces:
#          inside:
#            - eth1
#          outside:
#            - eth0
#        rules:
#          - number: 10
#            inside_prefix: 100.64.0.0/24
#            outside_prefix: 203.0.113.0/28

# Using rendered

- name: Render the commands for a CGNAT configuration
  vyos.vyos.vyos_vpp_nat:
    config:
      cgnat:
        rules:
          - number: 10
            inside_prefix: 100.64.0.0/24
            outside_prefix: 203.0.113.0/28
    state: rendered

# Task output
# -----------
#
#    rendered:
#      - set vpp nat cgnat rule 10 inside-prefix 100.64.0.0/24
#      - set vpp nat cgnat rule 10 outside-prefix 203.0.113.0/28

# Using parsed

- name: Parse a device configuration
  vyos.vyos.vyos_vpp_nat:
    running_config: |
      set vpp nat cgnat interface inside 'eth1'
      set vpp nat cgnat interface outside 'eth0'
      set vpp nat cgnat rule 10 inside-prefix '100.64.0.0/24'
      set vpp nat cgnat rule 10 outside-prefix '203.0.113.0/28'
    state: parsed

# Task output
# -----------
#
#    parsed:
#      cgnat:
#        interfaces:
#          inside:
#            - eth1
#          outside:
#            - eth0
#        rules:
#          - number: 10
#            inside_prefix: 100.64.0.0/24
#            outside_prefix: 203.0.113.0/28
"""

RETURN = """
before:
  description: The configuration prior to the module execution.
  returned: when I(state) is C(merged), C(replaced), C(overridden) or C(deleted)
  type: dict
  sample: >
    This output will always be in the same format as the
    module argspec.
after:
  description: The resulting configuration after module execution.
  returned: when changed
  type: dict
  sample: >
    This output will always be in the same format as the
    module argspec.
commands:
  description: The set of commands pushed to the remote device.
  returned: when I(state) is C(merged), C(replaced), C(overridden) or C(deleted)
  type: list
  sample:
    - set vpp nat cgnat interface inside eth1
    - set vpp nat cgnat rule 10 inside-prefix 100.64.0.0/24
rendered:
  description: The provided configuration in the task rendered in device-native format (offline).
  returned: when I(state) is C(rendered)
  type: list
  sample:
    - set vpp nat cgnat rule 10 outside-prefix 203.0.113.0/28
gathered:
  description: Facts about the network resource gathered from the remote device as structured data.
  returned: when I(state) is C(gathered)
  type: dict
  sample: >
    This output will always be in the same format as the
    module argspec.
parsed:
  description: The device native config provided in I(running_config) option parsed into structured data as per module argspec.
  returned: when I(state) is C(parsed)
  type: dict
  sample: >
    This output will always be in the same format as the
    module argspec.
"""


from ansible.module_utils.basic import AnsibleModule

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.vpp_nat.vpp_nat import (
    Vpp_natArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.vpp_nat.vpp_nat import (
    Vpp_nat,
)


def main():
    """
    Main entry point for module execution

    :returns: the result form module invocation
    """
    module = AnsibleModule(
        argument_spec=Vpp_natArgs.argument_spec,
        mutually_exclusive=[["config", "running_config"]],
        required_if=[
            ["state", "merged", ["config"]],
            ["state", "replaced", ["config"]],
            ["state", "overridden", ["config"]],
            ["state", "rendered", ["config"]],
            ["state", "parsed", ["running_config"]],
        ],
        supports_check_mode=True,
    )

    result = Vpp_nat(module).execute_module()
    module.exit_json(**result)


if __name__ == "__main__":
    main()
