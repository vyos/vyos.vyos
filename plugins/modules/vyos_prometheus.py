#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright 2026 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""
The module file for vyos_prometheus
"""

from __future__ import absolute_import, division, print_function


__metaclass__ = type

DOCUMENTATION = """
module: vyos_prometheus
version_added: 7.0.0
short_description: Prometheus exporters resource module
description:
  - This module manages the Prometheus metric exporters of devices running VyOS
    (C(service monitoring prometheus)) - the node, FRR, blackbox and VPP dataplane exporters.
  - The module configures the exporters that a monitoring stack scrapes; it does not collect
    or store metrics.
author:
  - VyOS community (@vyos)
extends_documentation_fragment:
  - vyos.vyos.vyos
notes:
  - Written against the VyOS 1.5.2 CLI schema (rolling).
  - This module works with connection C(network_cli).
  - The Prometheus configuration is a single resource. With I(state=replaced) and
    I(state=overridden), the whole configuration is replaced by the one given, so exporters
    that are not listed are deleted; I(state=deleted) removes all of it.
  - An exporter is enabled when it is listed with I(enable=true) or with any option. With
    I(enable=false) its other options are ignored, and I(state=merged), I(state=replaced) and
    I(state=overridden) delete the exporter if it is configured. I(state=rendered) has no device
    configuration to compare with, so it returns no command for a disabled exporter.
  - VyOS requires a I(query_name) for every DNS module, and the VPP exporter needs the
    dataplane to be configured. The module leaves these checks to VyOS, which rejects such a
    configuration at commit.
  - When not configured, VyOS uses the ports C(9100) (node), C(9342) (FRR), C(9115) (blackbox)
    and C(9482) (VPP), and its own defaults for the other options; the module reports only
    configured values.
options:
  config:
    description: The Prometheus exporters configuration.
    type: dict
    suboptions:
      node_exporter:
        description: The exporter for hardware and operating system metrics.
        type: dict
        suboptions:
          enable:
            description: Whether the exporter is configured.
            type: bool
          listen_addresses:
            description: The local addresses the exporter listens on.
            type: list
            elements: str
          port:
            description: The port the exporter listens on.
            type: int
          vrf:
            description: The VRF the exporter runs in.
            type: str
          collectors:
            description: The collector options.
            type: dict
            suboptions:
              textfile:
                description: Whether the textfile collector reads from C(/run/node_exporter/collector).
                type: bool
      frr_exporter:
        description: The exporter for FRR routing metrics.
        type: dict
        suboptions:
          enable:
            description: Whether the exporter is configured.
            type: bool
          listen_addresses:
            description: The local addresses the exporter listens on.
            type: list
            elements: str
          port:
            description: The port the exporter listens on.
            type: int
          vrf:
            description: The VRF the exporter runs in.
            type: str
          collector:
            description: The collector options.
            type: dict
            suboptions:
              bgp:
                description: The BGP collector options.
                type: dict
                suboptions:
                  accept_filtered_prefixes:
                    description: Whether accepted and filtered prefix counts are retrieved.
                    type: bool
                  advertised_prefixes:
                    description: Whether the prefixes advertised to each peer are counted.
                    type: bool
                  peer_description:
                    description: How the peer description is added as a label.
                    type: str
                    choices: ["json", "plain-text"]
                  peer_group:
                    description: Whether the peer group name is added as a label.
                    type: bool
                  peer_hostname:
                    description: Whether the peer hostname is added as a label.
                    type: bool
                  peer_type:
                    description: Whether established peers are counted per type.
                    type: bool
              bgp_l2_vpn:
                description: Whether the BGP L2VPN collector is enabled.
                type: bool
              detailed_routes:
                description: Whether routes are counted per route type.
                type: bool
              ospf_instances:
                description: The OSPF instance IDs, when several OSPF instances run.
                type: list
                elements: int
              pim:
                description: Whether the PIM collector is enabled.
                type: bool
      blackbox_exporter:
        description: The exporter for probing endpoints.
        type: dict
        suboptions:
          enable:
            description: Whether the exporter is configured.
            type: bool
          listen_addresses:
            description: The local addresses the exporter listens on.
            type: list
            elements: str
          port:
            description: The port the exporter listens on.
            type: int
          vrf:
            description: The VRF the exporter runs in.
            type: str
          modules:
            description: The probe modules.
            type: dict
            suboptions:
              dns:
                description: The DNS probe modules.
                type: list
                elements: dict
                suboptions:
                  name:
                    description: The module name.
                    type: str
                    required: true
                  query_name:
                    description: The name to query.
                    type: str
                  query_type:
                    description: The DNS record type to query, for example C(A) or C(AAAA).
                    type: str
                  timeout:
                    description: The probe timeout in seconds (1-60).
                    type: int
                  preferred_ip_protocol:
                    description: The preferred IP protocol.
                    type: str
                    choices: ["ipv4", "ipv6"]
                  ip_protocol_fallback:
                    description: Whether the other IP protocol may be used.
                    type: bool
              icmp:
                description: The ICMP probe modules.
                type: list
                elements: dict
                suboptions:
                  name:
                    description: The module name.
                    type: str
                    required: true
                  timeout:
                    description: The probe timeout in seconds (1-60).
                    type: int
                  preferred_ip_protocol:
                    description: The preferred IP protocol.
                    type: str
                    choices: ["ipv4", "ipv6"]
                  ip_protocol_fallback:
                    description: Whether the other IP protocol may be used.
                    type: bool
      vpp_exporter:
        description: The exporter for VPP dataplane metrics.
        type: dict
        suboptions:
          enable:
            description: Whether the exporter is configured.
            type: bool
          port:
            description: The port the exporter listens on.
            type: int
          vrf:
            description: The VRF the exporter runs in.
            type: str
          stat_groups:
            description: The stat groups to export; selecting any replaces the default set.
            type: list
            elements: str
            choices: ["interfaces", "err", "buffer-pools", "system", "workers", "nodes", "memory", "nat44", "acl"]
  running_config:
    description:
      - This option is used only with state I(parsed).
      - The value of this option should be the output received from the VyOS device by
        executing the command B(show configuration commands | grep 'service monitoring prometheus').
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
# vyos@vyos:~$ show configuration commands | grep 'service monitoring prometheus'
#

- name: Enable the node and FRR exporters and an ICMP probe
  vyos.vyos.vyos_prometheus:
    config:
      node_exporter:
        listen_addresses:
          - 192.0.2.1
        port: 9101
      frr_exporter:
        collector:
          bgp:
            peer_description: plain-text
            peer_group: true
      blackbox_exporter:
        modules:
          icmp:
            - name: ping
              timeout: 3
    state: merged

# Task output
# -----------
#
#    commands:
#      - set service monitoring prometheus node-exporter port 9101
#      - set service monitoring prometheus node-exporter listen-address 192.0.2.1
#      - set service monitoring prometheus frr-exporter collector bgp peer-group
#      - set service monitoring prometheus frr-exporter collector bgp peer-description plain-text
#      - set service monitoring prometheus blackbox-exporter modules icmp name ping timeout 3

# Using merged, exporter with its defaults

- name: Enable the VPP exporter with its defaults
  vyos.vyos.vyos_prometheus:
    config:
      vpp_exporter:
        enable: true
    state: merged

# Task output
# -----------
#
#    commands:
#      - set service monitoring prometheus vpp-exporter

# Using replaced

# Before state:
# -------------
#
# set service monitoring prometheus frr-exporter collector bgp peer-group
# set service monitoring prometheus node-exporter port '9101'

- name: Replace the Prometheus configuration
  vyos.vyos.vyos_prometheus:
    config:
      node_exporter:
        port: 9100
    state: replaced

# Task output
# -----------
#
#    commands:
#      - set service monitoring prometheus node-exporter port 9100
#      - delete service monitoring prometheus frr-exporter

# Using overridden

- name: Override the Prometheus configuration (same as replaced for this resource)
  vyos.vyos.vyos_prometheus:
    config:
      node_exporter:
        enable: true
    state: overridden

# Using deleted

- name: Delete the Prometheus configuration
  vyos.vyos.vyos_prometheus:
    state: deleted

# Task output
# -----------
#
#    commands:
#      - delete service monitoring prometheus

# Using gathered

- name: Gather the Prometheus configuration
  vyos.vyos.vyos_prometheus:
    state: gathered

# Task output
# -----------
#
#    gathered:
#      node_exporter:
#        enable: true
#        port: 9101

# Using rendered

- name: Render the commands for the provided configuration
  vyos.vyos.vyos_prometheus:
    config:
      node_exporter:
        port: 9101
    state: rendered

# Task output
# -----------
#
#    rendered:
#      - set service monitoring prometheus node-exporter port 9101

# Using parsed

# parsed.cfg
# ------------
#
# set service monitoring prometheus node-exporter port '9101'
# set service monitoring prometheus vpp-exporter stat-group 'nat44'

- name: Parse the provided configuration
  vyos.vyos.vyos_prometheus:
    running_config: "{{ lookup('file', 'parsed.cfg') }}"
    state: parsed

# Task output
# -----------
#
#    parsed:
#      node_exporter:
#        enable: true
#        port: 9101
#      vpp_exporter:
#        enable: true
#        stat_groups:
#          - nat44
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
    - set service monitoring prometheus node-exporter port 9101
rendered:
  description: The provided configuration in the task rendered in device-native format (offline).
  returned: when I(state) is C(rendered)
  type: list
  sample:
    - set service monitoring prometheus node-exporter port 9101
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

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.argspec.prometheus.prometheus import (
    PrometheusArgs,
)
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.config.prometheus.prometheus import (
    Prometheus,
)


def main():
    module = AnsibleModule(
        argument_spec=PrometheusArgs.argument_spec,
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

    result = Prometheus(module).execute_module()
    module.exit_json(**result)


if __name__ == "__main__":
    main()
