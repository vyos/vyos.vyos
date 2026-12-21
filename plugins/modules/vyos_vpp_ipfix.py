#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""
The module file for vyos_vpp_ipfix
"""

from __future__ import absolute_import, division, print_function


__metaclass__ = type

DOCUMENTATION = """
module: vyos_vpp_ipfix
version_added: 1.0.0
short_description: VPP dataplane IPFIX resource module
description:
  - This module manages IP Flow Information Export (IPFIX) on the accelerated dataplane (VPP)
    of devices running VyOS - the collector, the monitored dataplane interfaces, the flow
    timeouts and the flow record layers.
author:
  - VyOS community (@vyos)
extends_documentation_fragment:
  - vyos.vyos.vyos
notes:
  - Written against the VyOS 1.5.2 CLI schema (DRAFT - not yet tested on a device).
  - This module works with connection C(network_cli).
  - Only interfaces that are part of the dataplane (C(vpp settings interface)) can be monitored.
  - VyOS requires at least one interface and exactly one collector, and the collector needs a
    I(source_address) of the same address family as its I(address). The module leaves these
    checks to VyOS, which rejects such a configuration at commit.
  - The IPFIX configuration is a single resource. With I(state=replaced) and
    I(state=overridden), the whole IPFIX configuration is replaced by the one given;
    I(state=deleted) removes all of it.
  - When not configured, VyOS uses the collector port C(4739), the path MTU C(512), the
    template interval C(20), the direction C(both), the flow variant C(ipv4), the active
    timeout C(15), the inactive timeout C(120) and the flow record C(l3); the module reports
    only configured values.
options:
  config:
    description: The VPP dataplane IPFIX configuration.
    type: dict
    suboptions:
      active_timeout:
        description: The active flow export timeout, in seconds (0-2147483647).
        type: int
      inactive_timeout:
        description: The inactive flow export timeout, in seconds (0-2147483647).
        type: int
      flowprobe_record:
        description: The layers included in the flow records.
        type: list
        elements: str
        choices: ["l2", "l3", "l4"]
      collectors:
        description: The IPFIX collector (C(vpp ipfix collector)).
        type: list
        elements: dict
        suboptions:
          address:
            description: The IPv4 or IPv6 address of the collector.
            type: str
            required: true
          port:
            description: The collector port.
            type: int
          path_mtu:
            description: The path MTU towards the collector, in bytes (68-1450).
            type: int
          source_address:
            description: The source address of the exported packets, of the same family as
              I(address).
            type: str
          template_interval:
            description: The template export interval, in seconds (1-300).
            type: int
          udp_checksum:
            description: Whether the exported UDP packets carry a checksum.
            type: bool
      interfaces:
        description: The dataplane interfaces whose flows are exported.
        type: list
        elements: dict
        suboptions:
          name:
            description: The interface name, for example C(eth1).
            type: str
            required: true
          direction:
            description: The traffic direction to monitor.
            type: str
            choices: ["rx", "tx", "both"]
          flow_variant:
            description: The kind of flows to monitor.
            type: str
            choices: ["l2", "ipv4", "ipv6"]
  running_config:
    description:
      - This option is used only with state I(parsed).
      - The value of this option should be the output received from the VyOS device by
        executing the command B(show configuration commands | grep 'vpp ipfix').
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
# vyos@vyos:~$ show configuration commands | grep 'vpp ipfix'
#

- name: Export the flows of eth1 to a collector
  vyos.vyos.vyos_vpp_ipfix:
    config:
      collectors:
        - address: 192.0.2.10
          source_address: 192.0.2.1
          port: 4739
      interfaces:
        - name: eth1
          direction: rx
      flowprobe_record:
        - l3
        - l4
      active_timeout: 30
    state: merged

# Task output
# -----------
#
#    commands:
#      - set vpp ipfix active-timeout 30
#      - set vpp ipfix flowprobe-record l3
#      - set vpp ipfix flowprobe-record l4
#      - set vpp ipfix collector 192.0.2.10 port 4739
#      - set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1
#      - set vpp ipfix interface eth1 direction rx

# After state:
# ------------
#
# vyos@vyos:~$ show configuration commands | grep 'vpp ipfix'
# set vpp ipfix active-timeout '30'
# set vpp ipfix collector 192.0.2.10 port '4739'
# set vpp ipfix collector 192.0.2.10 source-address '192.0.2.1'
# set vpp ipfix flowprobe-record 'l3'
# set vpp ipfix flowprobe-record 'l4'
# set vpp ipfix interface eth1 direction 'rx'

# Using replaced

# Before state:
# -------------
#
# set vpp ipfix active-timeout '30'
# set vpp ipfix collector 192.0.2.10 port '4739'
# set vpp ipfix collector 192.0.2.10 source-address '192.0.2.1'
# set vpp ipfix flowprobe-record 'l3'
# set vpp ipfix flowprobe-record 'l4'
# set vpp ipfix interface eth1 direction 'rx'

- name: Replace the IPFIX configuration
  vyos.vyos.vyos_vpp_ipfix:
    config:
      collectors:
        - address: 2001:db8::10
          source_address: 2001:db8::1
      interfaces:
        - name: eth1
      flowprobe_record:
        - l3
    state: replaced

# Task output
# -----------
#
#    commands:
#      - delete vpp ipfix active-timeout
#      - delete vpp ipfix flowprobe-record l4
#      - set vpp ipfix collector 2001:db8::10 source-address 2001:db8::1
#      - delete vpp ipfix collector 192.0.2.10
#      - delete vpp ipfix interface eth1 direction

# Using overridden

# Before state:
# -------------
#
# set vpp ipfix active-timeout '30'
# set vpp ipfix collector 192.0.2.10 port '4739'
# set vpp ipfix collector 192.0.2.10 source-address '192.0.2.1'
# set vpp ipfix flowprobe-record 'l3'
# set vpp ipfix interface eth1 direction 'rx'

- name: Override the IPFIX configuration (same as replaced for this resource)
  vyos.vyos.vyos_vpp_ipfix:
    config:
      collectors:
        - address: 192.0.2.10
          source_address: 192.0.2.1
      interfaces:
        - name: eth1
    state: overridden

# Task output
# -----------
#
#    commands:
#      - delete vpp ipfix active-timeout
#      - delete vpp ipfix flowprobe-record l3
#      - delete vpp ipfix collector 192.0.2.10 port
#      - delete vpp ipfix interface eth1 direction

# Using deleted

- name: Delete the IPFIX configuration
  vyos.vyos.vyos_vpp_ipfix:
    state: deleted

# Task output
# -----------
#
#    commands:
#      - delete vpp ipfix

# Using gathered

- name: Gather the IPFIX configuration
  vyos.vyos.vyos_vpp_ipfix:
    state: gathered

# Task output
# -----------
#
#    gathered:
#      active_timeout: 30
#      collectors:
#        - address: 192.0.2.10
#          port: 4739
#          source_address: 192.0.2.1
#      flowprobe_record:
#        - l3
#        - l4
#      interfaces:
#        - direction: rx
#          name: eth1

# Using rendered

- name: Render the commands for the provided configuration
  vyos.vyos.vyos_vpp_ipfix:
    config:
      collectors:
        - address: 192.0.2.10
          source_address: 192.0.2.1
      interfaces:
        - name: eth1
    state: rendered

# Task output
# -----------
#
#    rendered:
#      - set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1
#      - set vpp ipfix interface eth1

# Using parsed

# parsed.cfg
# ------------
#
# set vpp ipfix collector 192.0.2.10 source-address '192.0.2.1'
# set vpp ipfix interface eth1 flow-variant 'ipv6'

- name: Parse the provided configuration
  vyos.vyos.vyos_vpp_ipfix:
    running_config: "{{ lookup('file', 'parsed.cfg') }}"
    state: parsed

# Task output
# -----------
#
#    parsed:
#      collectors:
#        - address: 192.0.2.10
#          source_address: 192.0.2.1
#      interfaces:
#        - flow_variant: ipv6
#          name: eth1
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
    - set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1
    - set vpp ipfix interface eth1 direction rx
rendered:
  description: The provided configuration in the task rendered in device-native format (offline).
  returned: when I(state) is C(rendered)
  type: list
  sample:
    - set vpp ipfix interface eth1 flow-variant ipv6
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

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.vpp_ipfix.vpp_ipfix import (
    Vpp_ipfixArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.vpp_ipfix.vpp_ipfix import (
    Vpp_ipfix,
)


def main():

    module = AnsibleModule(
        argument_spec=Vpp_ipfixArgs.argument_spec,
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

    result = Vpp_ipfix(module).execute_module()
    module.exit_json(**result)


if __name__ == "__main__":
    main()
