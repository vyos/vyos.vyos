.. _vyos.vyos.vyos_bgp_address_family_module:


*********************************
vyos.vyos.vyos_bgp_address_family
*********************************

**BGP Address Family resource module**


Version added: 1.0.0

.. contents::
   :local:
   :depth: 1


Synopsis
--------
- This module manages BGP address family configuration of interfaces on devices running VYOS.
- Tested against VyOS 1.3.8, 1.4.2, the upcoming 1.5, and the rolling release of spring 2025
- The provided examples of commands are valid for VyOS 1.4+




Parameters
----------

.. raw:: html

    <table  border=0 cellpadding=0 class="documentation-table">
        <tr>
            <th colspan="5">Parameter</th>
            <th>Choices/<font color="blue">Defaults</font></th>
            <th width="100%">Comments</th>
        </tr>
            <tr>
                <td colspan="5">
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
                        <div>A dict of BGP global configuration for interfaces.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="4">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>address_family</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP address-family parameters.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>afi</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>ipv4</li>
                                    <li>ipv6</li>
                        </ul>
                </td>
                <td>
                        <div>BGP address family settings.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>aggregate_address</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP aggregate network.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>as_set</b>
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
                        <div>Generate AS-set path information for this aggregate address.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>prefix</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP aggregate network.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>summary_only</b>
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
                        <div>Announce the aggregate summary network only.</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>networks</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP network</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>backdoor</b>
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
                        <div>Network as a backdoor route.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>path_limit</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>AS path hop count limit</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>prefix</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP network address</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_map</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Route-map to modify route attributes</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>redistribute</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Redistribute routes from other protocols into BGP</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>metric</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Metric for redistributed routes.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>protocol</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>connected</li>
                                    <li>kernel</li>
                                    <li>ospf</li>
                                    <li>ospfv3</li>
                                    <li>rip</li>
                                    <li>ripng</li>
                                    <li>static</li>
                        </ul>
                </td>
                <td>
                        <div>types of routes to be redistributed.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_map</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Route map to filter redistributed routes</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>table</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Redistribute non-main Kernel Routing Table.</div>
                </td>
            </tr>


            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="4">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>as_number</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>AS number</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                <td colspan="4">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>neighbors</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP neighbor</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>address_family</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>address family.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>afi</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>ipv4</li>
                                    <li>ipv6</li>
                                    <li>ipv4-vpn</li>
                                    <li>ipv6-vpn</li>
                        </ul>
                </td>
                <td>
                        <div>Address family of the neighbor.</div>
                        <div><code>ipv4</code> and <code>ipv6</code> are the unicast address families (<code>ipv4-unicast</code>, <code>ipv6-unicast</code>), <code>ipv4-vpn</code> and <code>ipv6-vpn</code> the L3VPN ones.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>allowas_in</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Number of occurrences of AS number.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>as_override</b>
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
                        <div>AS for routes sent to this neighbor to be the local AS.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>attribute_unchanged</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP attributes are sent unchanged.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>as_path</b>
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
                        <div>as_path attribute</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>med</b>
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
                        <div>med attribute</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>next_hop</b>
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
                        <div>next_hop attribute</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>capability</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Advertise capabilities to this neighbor.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>dynamic</b>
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
                        <div>Advertise dynamic capability to this neighbor.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>orf</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>send</li>
                                    <li>receive</li>
                        </ul>
                </td>
                <td>
                        <div>Advertise ORF capability to this neighbor.</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>default_originate</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">raw</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Send a default route to this neighbor.</div>
                        <div><code>true</code> for <code>default-originate</code>, or a route-map name for <code>default-originate route-map &lt;name&gt;</code>, which only originates the default route when the route map matches.</div>
                        <div><code>false</code> removes default-originate.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>distribute_list</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Access-list to filter route updates to/from this neighbor.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>acl</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Access-list number.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>action</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>export</li>
                                    <li>import</li>
                        </ul>
                </td>
                <td>
                        <div>Access-list to filter outgoing/incoming route updates to this neighbor</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>filter_list</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>As-path-list to filter route updates to/from this neighbor.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>action</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>export</li>
                                    <li>import</li>
                        </ul>
                </td>
                <td>
                        <div>filter outgoing/incoming route updates</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>path_list</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>As-path-list to filter</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>maximum_prefix</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Maximum number of prefixes to accept from this neighbor nexthop-self Nexthop for routes sent to this neighbor to be the local router.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>nexthop_local</b>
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
                        <div>Nexthop attributes.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>nexthop_self</b>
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
                        <div>Nexthop for routes sent to this neighbor to be the local router.</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>peer_group</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>IPv4 peer group for this peer</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>prefix_list</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Prefix-list to filter route updates to/from this neighbor.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>action</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>export</li>
                                    <li>import</li>
                        </ul>
                </td>
                <td>
                        <div>filter outgoing/incoming route updates</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>prefix_list</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Prefix-list to filter</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>remove_private_as</b>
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
                        <div>Remove private AS numbers from AS path in outbound route updates</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_map</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">list</span>
                         / <span style="color: purple">elements=dictionary</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Route-map to filter route updates to/from this neighbor.</div>
                </td>
            </tr>
                                <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>action</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                        <ul style="margin: 0; padding: 0"><b>Choices:</b>
                                    <li>export</li>
                                    <li>import</li>
                        </ul>
                </td>
                <td>
                        <div>filter outgoing/incoming route updates</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_map</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>route-map to filter</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_reflector_client</b>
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
                        <div>Neighbor as a route reflector client</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>route_server_client</b>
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
                        <div>Neighbor is route server client</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>soft_reconfiguration</b>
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
                        <div>Soft reconfiguration for neighbor</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>unsupress_map</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Route-map to selectively unsuppress suppressed routes</div>
                </td>
            </tr>
            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="2">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>weight</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">integer</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>Default weight for routes from this neighbor</div>
                </td>
            </tr>

            <tr>
                    <td class="elbow-placeholder"></td>
                    <td class="elbow-placeholder"></td>
                <td colspan="3">
                    <div class="ansibleOptionAnchor" id="parameter-"></div>
                    <b>neighbor_address</b>
                    <a class="ansibleOptionLink" href="#parameter-" title="Permalink to this option"></a>
                    <div style="font-size: small">
                        <span style="color: purple">string</span>
                    </div>
                </td>
                <td>
                </td>
                <td>
                        <div>BGP neighbor address (v4/v6).</div>
                </td>
            </tr>


            <tr>
                <td colspan="5">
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
                        <div>The value of this option should be the output received from the VYOS device by executing the command <b>show configuration command | match bgp</b>.</div>
                        <div>The state <em>parsed</em> reads the configuration from <code>running_config</code> option and transforms it into Ansible structured data as per the resource module&#x27;s argspec and the value is then returned in the <em>parsed</em> key within the result.</div>
                </td>
            </tr>
            <tr>
                <td colspan="5">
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
                                    <li>deleted</li>
                                    <li>gathered</li>
                                    <li>parsed</li>
                                    <li>rendered</li>
                                    <li>purged</li>
                                    <li>overridden</li>
                        </ul>
                </td>
                <td>
                        <div>The state the configuration should be left in.</div>
                </td>
            </tr>
    </table>
    <br/>




Examples
--------

.. code-block:: yaml

    # Using merged
    # Before state
    # vyos@vyos:~$ show configuration commands |  match "set protocols bgp"
    # vyos@vyos:~$

    - name: Merge provided configuration with device configuration
      vyos.vyos.vyos_bgp_address_family:
        config:
          as_number: "100"
          address_family:
            - afi: "ipv4"
              redistribute:
                - protocol: "static"
                  metric: 50
          neighbors:
            - neighbor_address: "20.33.1.1/24"
              address_family:
                - afi: "ipv4"
                  allowas_in: 4
                  as_override: true
                  attribute_unchanged:
                    med: true
                - afi: "ipv6"
                  default_originate: "map01"
                  distribute_list:
                    - action: "export"
                      acl: 10
            - neighbor_address: "100.11.34.12"
              address_family:
                - afi: "ipv4"
                  maximum_prefix: 45
                  nexthop_self: true
                  route_map:
                    - action: "export"
                      route_map: "map01"
                    - action: "import"
                      route_map: "map01"
                  weight: 50

    # After State:
    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate route-map 'map01'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list export '10'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix '45'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map export 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map import 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight '50'
    # vyos@vyos:~$
    #
    # Module Execution:
    #
    # "after": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true,
    #                         "route_map": [
    #                             {
    #                                 "action": "export",
    #                                 "route_map": "map01"
    #                             },
    #                             {
    #                                 "action": "import",
    #                                 "route_map": "map01"
    #                             }
    #                         ],
    #                         "weight": 50
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "default_originate": "map01",
    #                         "distribute_list": [
    #                             {
    #                                 "acl": 10,
    #                                 "action": "export"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "before": {},
    #     "changed": true,
    #     "commands": [
    #         "set protocols bgp address-family ipv4-unicast redistribute static metric 50",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number 4",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate route-map map01",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list export 10",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix 45",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map export map01",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map import map01",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight 50"
    #     ],
    #

    # Using replaced:

    # Before state:

    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate route-map 'map01'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list export '10'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix '45'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map export 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map import 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight '50'
    # vyos@vyos:~$

    - name: Replace provided configuration with device configuration
      vyos.vyos.vyos_bgp_address_family:
        config:
          as_number: "100"
          neighbors:
            - neighbor_address: "100.11.34.12"
              address_family:
                - afi: "ipv4"
                  allowas_in: 4
                  as_override: true
                  attribute_unchanged:
                    med: true
                - afi: "ipv6"
                  default_originate: "map01"
                  distribute_list:
                    - action: "export"
                      acl: 10
            - neighbor_address: "20.33.1.1/24"
              address_family:
                - afi: "ipv6"
                  maximum_prefix: 45
                  nexthop_self: true
        state: replaced

    # After State:
    #
    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast maximum-prefix '45'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast default-originate route-map 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast distribute-list export '10'
    # vyos@vyos:~$
    #
    #
    # # Module Execution:
    # "after": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "default_originate": "map01",
    #                         "distribute_list": [
    #                             {
    #                                 "acl": 10,
    #                                 "action": "export"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4"
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "before": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true,
    #                         "route_map": [
    #                             {
    #                                 "action": "export",
    #                                 "route_map": "map01"
    #                             },
    #                             {
    #                                 "action": "import",
    #                                 "route_map": "map01"
    #                             }
    #                         ],
    #                         "weight": 50
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "default_originate": "map01",
    #                         "distribute_list": [
    #                             {
    #                                 "acl": 10,
    #                                 "action": "export"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "changed": true,
    #     "commands": [
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list",
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate",
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged",
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override",
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast allowas-in number 4",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast as-override",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast attribute-unchanged med",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast default-originate route-map map01",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast distribute-list export 10",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast maximum-prefix 45",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast nexthop-self"
    #     ],


    # Using overridden
    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast network 35.1.1.0/24 backdoor
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp address-family ipv6-unicast aggregate-address 6601:1:1:1::/64 summary-only
    # set protocols bgp address-family ipv6-unicast network 5001:1:1:1::/64 route-map 'map01'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast maximum-prefix '45'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast default-originate route-map 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast distribute-list export '10'
    # vyos@vyos:~$

    - name: Override
      vyos.vyos.vyos_bgp_address_family:
        config:
          as_number: "100"
          neighbors:
            - neighbor_address: "100.11.34.12"
              address_family:
                - afi: "ipv6"
                  maximum_prefix: 45
                  nexthop_self: true
                  route_map:
                    - action: "import"
                      route_map: "map01"
          address_family:
            - afi: "ipv4"
              aggregate_address:
                - prefix: "60.9.2.0/24"
                  summary_only: true
            - afi: "ipv6"
              redistribute:
                - protocol: "static"
                  metric: 50
        state: overridden

    # After State

    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast aggregate-address 60.9.2.0/24 summary-only
    # set protocols bgp address-family ipv6-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast maximum-prefix '45'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast route-map import 'map01'
    # vyos@vyos:~$


    # Module Execution:

    # "after": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "aggregate_address": [
    #                     {
    #                         "prefix": "60.9.2.0/24",
    #                         "summary_only": true
    #                     }
    #                 ]
    #             },
    #             {
    #                 "afi": "ipv6",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4"
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true,
    #                         "route_map": [
    #                             {
    #                                 "action": "import",
    #                                 "route_map": "map01"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             }
    #         ]
    #     },
    #     "before": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "networks": [
    #                     {
    #                         "backdoor": true,
    #                         "prefix": "35.1.1.0/24"
    #                     }
    #                 ],
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             },
    #             {
    #                 "afi": "ipv6",
    #                 "aggregate_address": [
    #                     {
    #                         "prefix": "6601:1:1:1::/64",
    #                         "summary_only": true
    #                     }
    #                 ],
    #                 "networks": [
    #                     {
    #                         "prefix": "5001:1:1:1::/64",
    #                         "route_map": "map01"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "default_originate": "map01",
    #                         "distribute_list": [
    #                             {
    #                                 "acl": 10,
    #                                 "action": "export"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4"
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "changed": true,
    #     "commands": [
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast distribute-list",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast default-originate",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast attribute-unchanged",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast as-override",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast allowas-in",
    #         "delete protocols bgp address-family ipv6 aggregate-address",
    #         "delete protocols bgp address-family ipv6 network",
    #         "delete protocols bgp address-family ipv4 network",
    #         "delete protocols bgp address-family ipv4 redistribute",
    #         "set protocols bgp address-family ipv4-unicast aggregate-address 60.9.2.0/24 summary-only",
    #         "set protocols bgp address-family ipv6-unicast redistribute static metric 50",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast maximum-prefix 45",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast nexthop-self",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast route-map import map01"
    #     ],
    #

    # Using deleted:

    # Before State:

    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast aggregate-address 60.9.2.0/24 summary-only
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp address-family ipv6-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate route-map 'map01'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list export '10'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix '45'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map export 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map import 'map01'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight '50'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast maximum-prefix '45'
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast nexthop-self
    # set protocols bgp neighbor 100.11.34.12 address-family ipv6-unicast route-map import 'map01'
    # vyos@vyos:~$

    - name: Delete
      vyos.vyos.vyos_bgp_address_family:
        config:
          as_number: "100"
          neighbors:
            - neighbor_address: "20.33.1.1/24"
              address_family:
                - afi: "ipv6"
            - neighbor_address: "100.11.34.12"
          address_family:
            - afi: "ipv4"
        state: deleted


    # After State:

    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv6-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 100.11.34.12
    # vyos@vyos:~$
    #
    #
    # Module Execution:
    #
    # "after": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv6",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "before": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "aggregate_address": [
    #                     {
    #                         "prefix": "60.9.2.0/24",
    #                         "summary_only": true
    #                     }
    #                 ],
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             },
    #             {
    #                 "afi": "ipv6",
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true,
    #                         "route_map": [
    #                             {
    #                                 "action": "export",
    #                                 "route_map": "map01"
    #                             },
    #                             {
    #                                 "action": "import",
    #                                 "route_map": "map01"
    #                             }
    #                         ],
    #                         "weight": 50
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "maximum_prefix": 45,
    #                         "nexthop_self": true,
    #                         "route_map": [
    #                             {
    #                                 "action": "import",
    #                                 "route_map": "map01"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "100.11.34.12"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     },
    #                     {
    #                         "afi": "ipv6",
    #                         "default_originate": "map01",
    #                         "distribute_list": [
    #                             {
    #                                 "acl": 10,
    #                                 "action": "export"
    #                             }
    #                         ]
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]
    #     },
    #     "changed": true,
    #     "commands": [
    #         "delete protocols bgp address-family ipv4-unicast",
    #         "delete protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast",
    #         "delete protocols bgp neighbor 100.11.34.12 address-family"
    #     ],
    #

    # using parsed:

    # parsed.cfg
    # set protocols bgp 65536 address-family ipv4-unicast aggregate-address 192.0.2.0/24 as-set
    # set protocols bgp 65536 address-family ipv4-unicast network 192.1.13.0/24 route-map 'map01'
    # set protocols bgp 65536 address-family ipv4-unicast network 192.2.13.0/24 backdoor
    # set protocols bgp 65536 address-family ipv6-unicast redistribute ripng metric '20'
    # set protocols bgp 65536 neighbor 192.0.2.25 address-family ipv4-unicast route-map export 'map01'
    # set protocols bgp 65536 neighbor 192.0.2.25 address-family ipv4-unicast soft-reconfiguration inbound
    # set protocols bgp 65536 neighbor 203.0.113.5 address-family ipv6-unicast attribute-unchanged next-hop


    - name: parse configs
      vyos.vyos.vyos_bgp_address_family:
        running_config: "{{ lookup('file', './parsed.cfg') }}"
        state: parsed

    # Module execution result:
    #
    # "parsed": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "aggregate_address": [
    #                     {
    #                         "as_set": true,
    #                         "prefix": "192.0.2.0/24"
    #                     }
    #                 ],
    #                 "networks": [
    #                     {
    #                         "prefix": "192.1.13.0/24",
    #                         "route_map": "map01"
    #                     },
    #                     {
    #                         "backdoor": true,
    #                         "prefix": "192.2.13.0/24"
    #                     }
    #                 ]
    #             },
    #             {
    #                 "afi": "ipv6",
    #                 "redistribute": [
    #                     {
    #                         "metric": 20,
    #                         "protocol": "ripng"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 65536,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "route_map": [
    #                             {
    #                                 "action": "export",
    #                                 "route_map": "map01"
    #                             }
    #                         ],
    #                         "soft_reconfiguration": true
    #                     }
    #                 ],
    #                 "neighbor_address": "192.0.2.25"
    #             },
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv6",
    #                         "attribute_unchanged": {
    #                             "next_hop": true
    #                         }
    #                     }
    #                 ],
    #                 "neighbor_address": "203.0.113.5"
    #             }
    #         ]
    #

    # Using gathered:

    # Native config:

    # vyos@vyos:~$ show configuration commands | match "set protocols bgp"
    # set protocols bgp system-as 100
    # set protocols bgp address-family ipv4-unicast network 35.1.1.0/24 backdoor
    # set protocols bgp address-family ipv4-unicast redistribute static metric '50'
    # set protocols bgp address-family ipv6-unicast aggregate-address 6601:1:1:1::/64 summary-only
    # set protocols bgp address-family ipv6-unicast network 5001:1:1:1::/64 route-map 'map01'
    # set protocols bgp address-family ipv6-unicast redistribute static metric '50'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number '4'
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override
    # set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med
    # set protocols bgp neighbor 100.11.34.12

    - name: gather configs
      vyos.vyos.vyos_bgp_address_family:
        state: gathered

    # Module execution result:
    #
    # "gathered": {
    #         "address_family": [
    #             {
    #                 "afi": "ipv4",
    #                 "networks": [
    #                     {
    #                         "backdoor": true,
    #                         "prefix": "35.1.1.0/24"
    #                     }
    #                 ],
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             },
    #             {
    #                 "afi": "ipv6",
    #                 "aggregate_address": [
    #                     {
    #                         "prefix": "6601:1:1:1::/64",
    #                         "summary_only": true
    #                     }
    #                 ],
    #                 "networks": [
    #                     {
    #                         "prefix": "5001:1:1:1::/64",
    #                         "route_map": "map01"
    #                     }
    #                 ],
    #                 "redistribute": [
    #                     {
    #                         "metric": 50,
    #                         "protocol": "static"
    #                     }
    #                 ]
    #             }
    #         ],
    #         "as_number": 100,
    #         "neighbors": [
    #             {
    #                 "address_family": [
    #                     {
    #                         "afi": "ipv4",
    #                         "allowas_in": 4,
    #                         "as_override": true,
    #                         "attribute_unchanged": {
    #                             "med": true
    #                         }
    #                     }
    #                 ],
    #                 "neighbor_address": "20.33.1.1/24"
    #             }
    #         ]

    # Using rendered:

    - name: Render
      vyos.vyos.vyos_bgp_address_family:
        config:
          as_number: "100"
          address_family:
            - afi: "ipv4"
              redistribute:
                - protocol: "static"
                  metric: 50
          neighbors:
            - neighbor_address: "20.33.1.1/24"
              address_family:
                - afi: "ipv4"
                  allowas_in: 4
                  as_override: true
                  attribute_unchanged:
                    med: true
                - afi: "ipv6"
                  default_originate: "map01"
                  distribute_list:
                    - action: "export"
                      acl: 10
            - neighbor_address: "100.11.34.12"
              address_family:
                - afi: "ipv4"
                  maximum_prefix: 45
                  nexthop_self: true
                  route_map:
                    - action: "export"
                      route_map: "map01"
                    - action: "import"
                      route_map: "map01"
                  weight: 50
        state: rendered

    # Module Execution:

    # "rendered": [
    #         "set protocols bgp address-family ipv4-unicast redistribute static metric 50",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast allowas-in number 4",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast as-override",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv4-unicast attribute-unchanged med",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast default-originate route-map map01",
    #         "set protocols bgp neighbor 20.33.1.1/24 address-family ipv6-unicast distribute-list export 10",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast maximum-prefix 45",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast nexthop-self",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map export map01",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast route-map import map01",
    #         "set protocols bgp neighbor 100.11.34.12 address-family ipv4-unicast weight 50"
    #     ]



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
                <td>when <em>state</em> is <code>merged</code>, <code>replaced</code>, <code>overridden</code>, <code>deleted</code> or <code>purged</code></td>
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
                <td>when <em>state</em> is <code>merged</code>, <code>replaced</code>, <code>overridden</code>, <code>deleted</code> or <code>purged</code></td>
                <td>
                            <div>The set of commands pushed to the remote device.</div>
                    <br/>
                        <div style="font-size: smaller"><b>Sample:</b></div>
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">[&#x27;sample command 1&#x27;, &#x27;sample command 2&#x27;, &#x27;sample command 3&#x27;]</div>
                </td>
            </tr>
            <tr>
                <td colspan="1">
                    <div class="ansibleOptionAnchor" id="return-"></div>
                    <b>gathered</b>
                    <a class="ansibleOptionLink" href="#return-" title="Permalink to this return value"></a>
                    <div style="font-size: small">
                      <span style="color: purple">list</span>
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
                      <span style="color: purple">list</span>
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
                        <div style="font-size: smaller; color: blue; word-wrap: break-word; word-break: break-all;">[&#x27;sample command 1&#x27;, &#x27;sample command 2&#x27;, &#x27;sample command 3&#x27;]</div>
                </td>
            </tr>
    </table>
    <br/><br/>


Status
------


Authors
~~~~~~~

- Gomathi Selvi Srinivasan (@GomathiselviS)
