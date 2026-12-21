.. _vyos.vyos.vyos_vpp_ipfix_module:


************************
vyos.vyos.vyos_vpp_ipfix
************************

**VPP dataplane IPFIX resource module**


Version added: 1.0.0

.. contents::
   :local:
   :depth: 1


Synopsis
--------
- This module manages IP Flow Information Export (IPFIX) on the accelerated dataplane (VPP) of devices running VyOS - the collector, the monitored dataplane interfaces, the flow timeouts and the flow record layers.




Parameters
----------

.. raw:: html

    <table  border=0 cellpadding=0 class="documentation-table">
        <tr>
            <th colspan="3">Parameter</th>
            <th>Choices/<font color="blue">Defaults</font></th>
            <th width="100%">Comments</th>
        </tr>
            <tr>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>config</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The VPP dataplane IPFIX configuration.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>active_timeout</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The active flow export timeout, in seconds (0-2147483647).</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>collectors</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The IPFIX collector (<code>vpp ipfix collector</code>).</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>address</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                         / <span style="color: red">required</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The IPv4 or IPv6 address of the collector.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>path_mtu</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The path MTU towards the collector, in bytes (68-1450).</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>port</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The collector port.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>source_address</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The source address of the exported packets, of the same family as <em>address</em>.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>template_interval</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The template export interval, in seconds (1-300).</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>udp_checksum</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">boolean</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>no</li>
                                    <li>yes</li>
                        </ul>
                </td>
                <td>
                        <div>Whether the exported UDP packets carry a checksum.</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>flowprobe_record</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>l2</li>
                                    <li>l3</li>
                                    <li>l4</li>
                        </ul>
                </td>
                <td>
                        <div>The layers included in the flow records.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>inactive_timeout</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The inactive flow export timeout, in seconds (0-2147483647).</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>interfaces</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The dataplane interfaces whose flows are exported.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>direction</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>rx</li>
                                    <li>tx</li>
                                    <li>both</li>
                        </ul>
                </td>
                <td>
                        <div>The traffic direction to monitor.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>flow_variant</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>l2</li>
                                    <li>ipv4</li>
                                    <li>ipv6</li>
                        </ul>
                </td>
                <td>
                        <div>The kind of flows to monitor.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>name</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                         / <span style="color: red">required</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>The interface name, for example <code>eth1</code>.</div>
                </td>
            </tr>


            <tr>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>running_config</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>This option is used only with state <em>parsed</em>.</div>
                        <div>The value of this option should be the output received from the VyOS device by executing the command <b>show configuration commands | grep &#x27;vpp ipfix&#x27;</b>.</div>
                        <div>The state <em>parsed</em> reads the configuration from <code>running_config</code> option and transforms it into Ansible structured data as per the resource module&#x27;s argspec and the value is then returned in the <em>parsed</em> key within the result.</div>
                </td>
            </tr>
            <tr>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>state</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li><div style="color: blue"><b>merged</b>&nbsp;&larr;</div></li>
                                    <li>replaced</li>
                                    <li>overridden</li>
                                    <li>deleted</li>
                                    <li>gathered</li>
                                    <li>rendered</li>
                                    <li>parsed</li>
                        </ul>
                </td>
                <td>
                        <div>The state the configuration should be left in.</div>
                </td>
            </tr>
    </table>
    <br/>


Notes
-----

.. note::
   - Written against the VyOS 1.5.2 CLI schema (DRAFT - not yet tested on a device).
   - This module works with connection ``network_cli``.
   - Only interfaces that are part of the dataplane (``vpp settings interface``) can be monitored.
   - VyOS requires at least one interface and exactly one collector, and the collector needs a *source_address* of the same address family as its *address*. The module leaves these checks to VyOS, which rejects such a configuration at commit.
   - The IPFIX configuration is a single resource. With *state=replaced* and *state=overridden*, the whole IPFIX configuration is replaced by the one given; *state=deleted* removes all of it.
   - When not configured, VyOS uses the collector port ``4739``, the path MTU ``512``, the template interval ``20``, the direction ``both``, the flow variant ``ipv4``, the active timeout ``15``, the inactive timeout ``120`` and the flow record ``l3``; the module reports only configured values.
   - For more information on using Ansible to manage network devices see the :ref:`Ansible Network Guide <network_guide>`



Examples
--------

.. code-block:: yaml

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



Return Values
-------------
Common return values are documented `here <https://docs.ansible.com/ansible/latest/reference_appendices/common_return_values.html#common-return-values>`_, the following are the fields unique to this module:

.. raw:: html

    <table border=0 cellpadding=0 class="documentation-table">
        <tr>
            <th colspan="1">Key</th>
            <th>Returned</th>
            <th width="100%">Description</th>
        </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>after</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>when changed</td>
                <td>
                            <div>The resulting configuration after module execution.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">This output will always be in the same format as the module argspec.</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>before</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>when <em>state</em> is <code>merged</code>, <code>replaced</code>, <code>overridden</code> or <code>deleted</code></td>
                <td>
                            <div>The configuration prior to the module execution.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">This output will always be in the same format as the module argspec.</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>commands</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">list</span>
                    </div>
                </td>
                <td>when <em>state</em> is <code>merged</code>, <code>replaced</code>, <code>overridden</code> or <code>deleted</code></td>
                <td>
                            <div>The set of commands pushed to the remote device.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">[&#x27;set vpp ipfix collector 192.0.2.10 source-address 192.0.2.1&#x27;, &#x27;set vpp ipfix interface eth1 direction rx&#x27;]</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>gathered</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>when <em>state</em> is <code>gathered</code></td>
                <td>
                            <div>Facts about the network resource gathered from the remote device as structured data.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">This output will always be in the same format as the module argspec.</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>parsed</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>when <em>state</em> is <code>parsed</code></td>
                <td>
                            <div>The device native config provided in <em>running_config</em> option parsed into structured data as per module argspec.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">This output will always be in the same format as the module argspec.</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>rendered</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">list</span>
                    </div>
                </td>
                <td>when <em>state</em> is <code>rendered</code></td>
                <td>
                            <div>The provided configuration in the task rendered in device-native format (offline).</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">[&#x27;set vpp ipfix interface eth1 flow-variant ipv6&#x27;]</div>
                </td>
            </tr>
    </table>
    <br/><br/>


Status
------


Authors
~~~~~~~

- VyOS community (@vyos)
