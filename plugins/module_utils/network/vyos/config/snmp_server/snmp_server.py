#
# -*- coding: utf-8 -*-
# Copyright 2022 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
#

from __future__ import absolute_import, division, print_function


__metaclass__ = type

"""
The vyos_snmp_server config file.
It is in this file where the current configuration (as dict)
is compared to the provided configuration (as dict) and the command set
necessary to bring the current configuration to its desired end-state is
created.
"""

import re

from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.rm_base.resource_module import (
    ResourceModule,
)
from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.utils import (
    dict_merge,
    get_from_dict,
)

from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.facts.facts import Facts
from ansible_collections.vyos.vyos.plugins.module_utils.network.vyos.rm_templates.snmp_server import (
    Snmp_serverTemplate,
)


class Snmp_server(ResourceModule):
    """
    The vyos_snmp_server config class
    """

    def __init__(self, module):
        super(Snmp_server, self).__init__(
            empty_fact_val={},
            facts_module=Facts(module),
            module=module,
            resource="snmp_server",
            tmplt=Snmp_serverTemplate(),
        )
        self.parsers = [
            "contact",
            "description",
            "location",
            "smux_peer",
            "trap_source",
        ]

    def execute_module(self):
        """Execute the module

        :rtype: A dictionary
        :returns: The result from module execution
        """
        if self.state not in ["parsed", "gathered"]:
            self.generate_commands()
            self.run_commands()
        return self.result

    def generate_commands(self):
        """Generate configuration commands to send based on
        want, have and desired state.
        """
        if self.want.get("trap_target"):
            self.want.setdefault("trap_targets", []).append(self.want.pop("trap_target"))

        wantd = self._snmp_server_list_to_dict(self.want)
        haved = self._snmp_server_list_to_dict(self.have)

        # if state is merged, merge want onto have and then compare
        if self.state == "merged":
            wantd = dict_merge(haved, wantd)

        if self.state != "deleted":
            self._validate_views(wantd)

        # if state is deleted, empty out wantd and set haved to wantd
        if self.state == "deleted":
            if haved:
                self.commands.append("delete service snmp")

        if self.state != "deleted":
            self._compare(want=wantd, have=haved)

        if self.state not in ["merged", "deleted"]:
            self._move_negate_commands()

    def _validate_views(self, want):
        """VyOS has exclude and mask only under a view's oid."""
        views = (want.get("snmp_v3") or {}).get("views") or {}
        for name, view in views.items():
            if not view.get("oid") and (view.get("exclude") or view.get("mask")):
                self._module.fail_json(
                    msg="snmp_v3 view {0}: exclude and mask require an oid".format(name),
                )

    def _move_negate_commands(self):
        command_set = []
        for cmd in self.commands:
            if re.search("delete service snmp", cmd):
                command_set.insert(0, cmd)
            else:
                command_set.append(cmd)
        self.commands = command_set

    def _compare(self, want, have):
        """Leverages the base class `compare()` method and
        populates the list of commands to be run by comparing
        the `want` and `have` data with the `parsers` defined
        for the Snmp_server network resource.
        """
        self._compare_lists(want, have)
        self._compare_trap_targets(want, have)
        self._compare_snmp_v3(want, have)
        for key, value in want.items():
            self.compare(
                parsers=self.parsers,
                want={key: value},
                have={key: have.pop(key, "")},
            )
        for key, entry in have.items():
            if entry:
                self.compare(parsers=self.parsers, want={}, have={key: entry})

    def _compare_lists(self, want, have):
        parsers = [
            "communities",
            "listen_addresses",
        ]
        for attrib in parsers:
            wdict = get_from_dict(want, attrib) or {}
            hdict = get_from_dict(have, attrib) or {}
            for key, entry in wdict.items():
                # self.addcmd(entry, attrib, False)
                if attrib == "communities":
                    for k, v in entry.items():
                        if k in ["clients", "networks"]:
                            v.sort()
                        h = {}
                        if k != "name":
                            if hdict.get(key):
                                h = {
                                    "communities": {
                                        k: hdict[key].pop(k, ""),
                                        "name": key,
                                    },
                                }
                            self.compare(
                                parsers="communities",
                                want={"communities": {k: v, "name": key}},
                                have=h,
                            )
                else:
                    self.compare(
                        parsers="listen_addresses",
                        want={"listen_addresses": entry},
                        have={"listen_addresses": hdict.pop(key, {})},
                    )
                have.pop(attrib, {})
            # remove remaining items in have for replaced
            for key, entry in hdict.items():
                if attrib == "communities":
                    for k, v in entry.items():
                        if k != "name":
                            self.compare(
                                parsers="communities",
                                have={"communities": {k: v, "name": key}},
                                want={},
                            )
                else:
                    self.compare(parsers=parsers, want={}, have={attrib: entry})

    def _compare_trap_targets(self, want, have):
        """v2c trap targets, by address and option by option"""
        wdict = want.pop("trap_targets", {}) or {}
        hdict = have.pop("trap_targets", {}) or {}
        for address, wentry in wdict.items():
            hentry = hdict.pop(address, {})
            if not hentry and not (wentry.get("community") or wentry.get("port")):
                self.addcmd({"trap_targets": {"address": address}}, "trap_targets", False)
            for key in ("community", "port"):
                w = (
                    {"trap_targets": {"address": address, key: wentry[key]}}
                    if wentry.get(key)
                    else {}
                )
                h = (
                    {"trap_targets": {"address": address, key: hentry[key]}}
                    if hentry.get(key)
                    else {}
                )
                self.compare(parsers="trap_targets", want=w, have=h)
        # trap targets that want does not list (replaced, overridden) are deleted as a whole
        for address in hdict:
            self.addcmd({"trap_targets": {"address": address}}, "trap_targets", True)

    def _compare_snmp_v3(self, want, have):
        parsers = [
            "snmp_v3.groups",
            "snmp_v3.trap_targets.port",
            "snmp_v3.trap_targets.protocol",
            "snmp_v3.trap_targets.type",
            "snmp_v3.trap_targets.user",
            "snmp_v3.users.group",
            "snmp_v3.users.mode",
            "snmp_v3.views",
            "snmp_v3.engine_id",
        ]
        attribute_dict = {
            "groups": "group",
            "trap_targets": "address",
            "users": "user",
            "views": "view",
        }
        wdict = get_from_dict(want, "snmp_v3") or {}
        hdict = get_from_dict(have, "snmp_v3") or {}
        for attrib in attribute_dict.keys():
            wattrib = get_from_dict(wdict, attrib) or {}
            hattrib = get_from_dict(hdict, attrib) or {}
            for key, entry in wattrib.items():
                self._compare_snmp_v3_auth_privacy(entry, hattrib.get(key, {}), attrib)
                have_oid = hattrib.get(key, {}).get("oid") if attrib == "views" else None
                for k, v in entry.items():
                    if k != attribute_dict[attrib]:
                        h = {}
                        if hattrib.get(key):
                            h = {
                                "snmp_v3": {
                                    attrib: {
                                        k: hattrib[key].pop(k, ""),
                                        attribute_dict[attrib]: hattrib[key][
                                            attribute_dict[attrib]
                                        ],
                                    },
                                },
                            }
                            if attrib == "views" and k != "oid" and have_oid:
                                h["snmp_v3"][attrib]["oid"] = have_oid
                        w = {
                            "snmp_v3": {
                                attrib: {
                                    k: v,
                                    attribute_dict[attrib]: entry[attribute_dict[attrib]],
                                },
                            },
                        }
                        if attrib == "views" and k != "oid":
                            w["snmp_v3"][attrib]["oid"] = entry.get("oid")
                        self.compare(parsers=parsers, want=w, have=h)
                # options left on the device are deleted below; keep the oid for their commands
                if have_oid and hattrib.get(key) and set(hattrib[key]) - {"view", "oid"}:
                    hattrib[key]["oid"] = have_oid
            # remove remaining items in have for replaced
            for key, entry in hattrib.items():
                # a view that want no longer lists is deleted as a whole, oid included
                if attrib == "views" and key not in wattrib:
                    self.commands.append("delete service snmp v3 view {0}".format(key))
                    continue
                self._compare_snmp_v3_auth_privacy({}, entry, attrib)
                self.compare(parsers=parsers, want={}, have={"snmp_v3": {attrib: entry}})
            hdict.pop(attrib, {})
        for key, entry in wdict.items():
            # self.addcmd(entry, attrib, False)
            self.compare(
                parsers="snmp_v3.engine_id",
                want={"snmp_v3": {key: entry}},
                have={"snmp_v3": {key: hdict.pop(key, {})}},
            )
        # remove remaining items in have for replaced
        for key, entry in hdict.items():
            self.compare(parsers=parsers, want={}, have={"snmp_v3": {key: entry}})

    def _compare_snmp_v3_auth_privacy(self, wattrib, hattrib, attrib):
        parsers = [
            "snmp_v3.trap_targets.authentication",
            "snmp_v3.trap_targets.privacy",
            "snmp_v3.users.authentication",
            "snmp_v3.users.privacy",
        ]
        if attrib in ["trap_targets", "users"]:
            if attrib == "users":
                primary_key = "user"
            else:
                primary_key = "address"
            for key, entry in wattrib.items():
                if key != primary_key and key in ["authentication", "privacy"]:
                    self.compare(
                        parsers=parsers,
                        want={
                            "snmp_v3": {
                                attrib: {
                                    key: entry,
                                    primary_key: wattrib[primary_key],
                                },
                            },
                        },
                        have={
                            "snmp_v3": {
                                attrib: {
                                    key: hattrib.pop(key, {}),
                                    primary_key: wattrib[primary_key],
                                },
                            },
                        },
                    )
            for key, entry in hattrib.items():
                if key != primary_key and key in ["authentication", "privacy"]:
                    self.compare(
                        parsers=parsers,
                        want={},
                        have={
                            "snmp_v3": {
                                attrib: {
                                    key: entry,
                                    primary_key: hattrib[primary_key],
                                },
                            },
                        },
                    )

    def _snmp_server_list_to_dict(self, entry):
        param_dict = {
            "communities": "name",
            "listen_addresses": "address",
            "trap_targets": "address",
        }
        v3_param_dict = {
            "groups": "group",
            "users": "user",
            "views": "view",
            "trap_targets": "address",
        }
        for k, v in param_dict.items():
            if k in entry:
                a_dict = {}
                for el in entry[k]:
                    a_dict.update({el[v]: el})
                entry[k] = a_dict
        for k, v in v3_param_dict.items():
            if entry.get("snmp_v3") and k in entry.get("snmp_v3"):
                a_dict = {}
                for el in entry["snmp_v3"][k]:
                    a_dict.update({el[v]: el})
                entry["snmp_v3"][k] = a_dict
        return entry
