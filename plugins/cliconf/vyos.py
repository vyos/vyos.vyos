# (c) 2017 Red Hat Inc.
#
# This file is part of Ansible
#
# Ansible is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Ansible is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Ansible.  If not, see <http://www.gnu.org/licenses/>.
#
from __future__ import absolute_import, division, print_function


__metaclass__ = type

DOCUMENTATION = """
author: Ansible Networking Team (@ansible-network)
name: vyos
short_description: Use vyos cliconf to run command on VyOS platform
description:
- This vyos plugin provides low level abstraction apis for sending and receiving CLI
  commands from VyOS network devices.
version_added: 1.0.0
options:
  config_commands:
    description:
    - Specifies a list of commands that can make configuration changes
      to the target device.
    - When `ansible_network_single_user_mode` is enabled, if a command sent
      to the device is present in this list, the existing cache is invalidated.
    version_added: 2.0.0
    type: list
    elements: str
    default: []
    vars:
    - name: ansible_vyos_config_commands
"""

import json
import re

from collections.abc import Mapping

from ansible.errors import AnsibleConnectionFailure
from ansible.module_utils.common.text.converters import to_text
from ansible.plugins.cliconf import CliconfBase
from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.config import (
    NetworkConfig,
)
from ansible_collections.ansible.netcommon.plugins.module_utils.network.common.utils import to_list

from ansible_collections.vyos.vyos.plugins.cliconf_utils.vyosconf import VyosConf


def _config_words(line):
    """Split a config line into words the way the configuration shell does.

    Single quotes keep backslashes literal; double quotes unescape only \\", \\\\, \\$ and \\`;
    an unquoted backslash escapes the next character. Spans with no whitespace between
    them form one word, so 'foo'bar is foobar. An unmatched quote is kept as text.
    An unescaped $ or ` outside single quotes is prefixed with NUL: the shell expands it, so
    the word must not match the same literal text in the running configuration.
    """
    words = []
    word = None
    # after an unmatched quote, later quotes of that kind are text too, so the scan stays one pass
    no_single = no_double = False
    i, n = 0, len(line)
    while i < n:
        c = line[i]
        # only the shell's separators; other Unicode whitespace stays inside the word
        if c in " \t\n":
            if word is not None:
                words.append(word)
                word = None
            i += 1
            continue
        if word is None:
            word = ""
        if c == "'" and not no_single:
            start = i + 1
            close = line.find("'", start)
            if close != -1:
                word += line[start:close]
                i = close + 1
                continue
            no_single = True
        elif c == '"' and not no_double:
            j, span = i + 1, []
            while j < n and line[j] != '"':
                if line[j] == "\\" and j + 1 < n:
                    nxt = line[j + 1]
                    span.append(nxt if nxt in '"\\$`' else "\\" + nxt)
                    j += 2
                else:
                    span.append("\0" + line[j] if line[j] in "$`" else line[j])
                    j += 1
            if j < n:
                word += "".join(span)
                i = j + 1
                continue
            no_double = True
        elif c == "\\" and i + 1 < n:
            word += line[i + 1]
            i += 2
            continue
        word += "\0" + c if c in "$`" else c
        i += 1
    if word is not None:
        words.append(word)
    return tuple(words)


class Cliconf(CliconfBase):
    __rpc__ = CliconfBase.__rpc__ + [
        "commit",
        "discard_changes",
        "get_diff",
        "run_commands",
    ]

    def __init__(self, *args, **kwargs):
        super(Cliconf, self).__init__(*args, **kwargs)
        self._device_info = {}

    def get_device_info(self):
        if not self._device_info:
            device_info = {}

            device_info["network_os"] = "vyos"
            reply = self.get("show version")
            data = to_text(reply, errors="surrogate_or_strict").strip()

            match = re.search(r"Version:\s*(.*)", data)
            if match:
                device_info["network_os_version"] = match.group(1)

            if device_info["network_os_version"]:
                match = re.search(r"VyOS\s*(\d+\.\d+)", device_info["network_os_version"])
                if match:
                    device_info["network_os_major_version"] = match.group(1)

            match = re.search(r"(?:HW|Hardware) model:\s*(\S+)", data)
            if match:
                device_info["network_os_model"] = match.group(1)

            reply = self.get("show host name")
            device_info["network_os_hostname"] = to_text(
                reply,
                errors="surrogate_or_strict",
            ).strip()

            self._device_info = device_info

        return self._device_info

    def get_config(self, flags=None, format=None):
        if format:
            option_values = self.get_option_values()
            if format not in option_values["format"]:
                raise ValueError(
                    "'format' value %s is invalid. Valid values of format are %s"
                    % (format, ", ".join(option_values["format"])),
                )

        if not flags:
            flags = []

        if format == "text":
            command = "show configuration"
        else:
            command = "show configuration commands"

        command += " ".join(to_list(flags))
        command = command.strip()

        out = self.send_command(command)
        return out

    def edit_config(
        self,
        candidate=None,
        commit=True,
        replace=None,
        diff=False,
        comment=None,
        confirm=None,
    ):
        resp = {}
        operations = self.get_device_operations()
        self.check_edit_config_capability(operations, candidate, commit, replace, comment)

        results = []
        requests = []
        self.send_command("configure")
        for cmd in to_list(candidate):
            if not isinstance(cmd, Mapping):
                cmd = {"command": cmd}

            results.append(self.send_command(**cmd))
            requests.append(cmd["command"])
        out = self.get("compare")
        out = to_text(out, errors="surrogate_or_strict")
        diff_config = out if not out.startswith("No changes") else None

        if diff_config:
            if commit:
                try:
                    self.commit(comment, confirm)
                except AnsibleConnectionFailure as e:
                    msg = "commit failed: %s" % e.message
                    self.discard_changes()
                    raise AnsibleConnectionFailure(msg)
                else:
                    self.send_command("exit")
            else:
                self.discard_changes()
        else:
            self.send_command("exit")
            if (
                to_text(self._connection.get_prompt(), errors="surrogate_or_strict")
                .strip()
                .endswith("#")
            ):
                self.discard_changes()

        if diff_config:
            resp["diff"] = diff_config
        resp["response"] = results
        resp["request"] = requests
        return resp

    def get(
        self,
        command=None,
        prompt=None,
        answer=None,
        sendonly=False,
        newline=True,
        output=None,
        check_all=False,
    ):
        if not command:
            raise ValueError("must provide value of command to execute")
        if output:
            raise ValueError("'output' value %s is not supported for get" % output)

        return self.send_command(
            command=command,
            prompt=prompt,
            answer=answer,
            sendonly=sendonly,
            newline=newline,
            check_all=check_all,
        )

    def commit(self, comment=None, confirm=None):
        if confirm:
            if comment:
                command = 'commit-confirm {0} comment "{1}"'.format(confirm, comment)
            else:
                command = "commit-confirm {0}".format(confirm)
            self.send_command(command, "Proceed?", "\n")
        else:
            if comment:
                command = 'commit comment "{0}"'.format(comment)
            else:
                command = "commit"
            self.send_command(command)

    def discard_changes(self):
        self.send_command("exit discard")

    def get_diff(
        self,
        candidate=None,
        running=None,
        diff_match="line",
        diff_ignore_lines=None,
        path=None,
        diff_replace=None,
    ):
        diff = {}
        device_operations = self.get_device_operations()
        option_values = self.get_option_values()

        if candidate is None and device_operations["supports_generate_diff"]:
            raise ValueError("candidate configuration is required to generate diff")

        if diff_match not in option_values["diff_match"]:
            raise ValueError(
                "'match' value %s in invalid, valid values are %s"
                % (diff_match, ", ".join(option_values["diff_match"])),
            )

        if diff_replace:
            raise ValueError("'replace' in diff is not supported")

        if diff_ignore_lines:
            raise ValueError("'diff_ignore_lines' in diff is not supported")

        if path:
            raise ValueError("'path' in diff is not supported")

        first_line = next(
            (
                stripped
                for stripped in (line.strip() for line in candidate.splitlines())
                if stripped and not stripped.startswith("#")
            ),
            "",
        )
        set_format = first_line.startswith("set") or first_line.startswith("delete")
        candidate_obj = NetworkConfig(indent=4, contents=candidate)

        if not set_format:

            config = [c.line for c in candidate_obj.items]
            commands = list()
            for item in config:
                for index, entry in enumerate(commands):
                    if item.startswith(entry):
                        del commands[index]
                        break
                commands.append(item)

            candidate_commands = ["set %s" % cmd.replace(" {", "") for cmd in commands]

        else:

            candidate_commands = [
                line.strip()
                for line in str(candidate).splitlines()
                if line.strip() and not line.lstrip().startswith("#")
            ]

        if diff_match == "none":
            diff["config_diff"] = list(candidate_commands)
            return diff
        if diff_match == "enforce":
            if running is None:
                raise ValueError(
                    "diff_match=enforce requires a running configuration to diff against",
                )

            enforce_candidate_lines = list(candidate_commands)

            if not enforce_candidate_lines:
                raise ValueError(
                    "diff_match=enforce received an empty candidate (after stripping blank/"
                    "comment lines); refusing to treat that as a desired end-state of "
                    "'delete everything'. Provide 'set' commands describing the desired "
                    "configuration.",
                )

            for line in enforce_candidate_lines:
                tokens = line.strip().split()
                if tokens[0] != "set":
                    raise ValueError(
                        "diff_match=enforce treats the candidate as the complete desired "
                        "configuration end-state and only supports 'set' commands; "
                        "line does not start with 'set' (found: {0!r})".format(
                            line.strip(),
                        ),
                    )
                if len(VyosConf().parse_line(line)[1]) < 1:
                    raise ValueError(
                        "diff_match=enforce only supports complete 'set' commands with at least "
                        "a path and a leaf; got: {0!r}".format(line.strip()),
                    )
            running_conf = VyosConf(
                [
                    line
                    for line in running.splitlines()
                    if line.strip() and not line.lstrip().startswith("#")
                ],
            )

            candidate_conf = VyosConf(enforce_candidate_lines)
            diff["config_diff"] = running_conf.diff_commands_to(candidate_conf)
            for cmd in diff["config_diff"]:
                if re.match(r"^delete\s+service\s+ssh\b", cmd):
                    raise ValueError(
                        "diff_match=enforce refuses to generate 'delete service ssh ...' "
                        "commands, since this could sever the management connection. "
                        "Remove SSH configuration explicitly with a separate match=line "
                        "or match=none task instead.",
                    )
            return diff

        # running config quotes values with single quotes, candidates may use either
        # The configuration as it stands after the candidate lines seen so far, so a line is
        # compared with what the earlier lines leave, not only with the running configuration.
        # joined words -> words, plus the keys under each parent path to find replaced leaves
        state, siblings = {}, {}

        def add(words):
            # joined, so an unquoted value with spaces (from the brace format) still matches
            key = " ".join(words)
            state[key] = words
            siblings.setdefault(words[:-1], set()).add(key)

        for c in running.splitlines():
            add(_config_words(str(c)))
        have_running = bool(state)

        updates = list()

        for line in candidate_commands:
            words = _config_words(str(line))

            # the verb must be literal: sanitize_config filters password lines on the raw text
            if not words or words[0] not in ("set", "delete") or line.split()[0] != words[0]:
                raise ValueError("line must start with either `set` or `delete`")

            elif words[0] == "set":
                if " ".join(words) not in state:
                    updates.append(line)
                    # a set may replace a single-valued leaf; dropping its siblings at worst
                    # repeats a later set, it never suppresses a needed one
                    for key in siblings.pop(words[:-1], ()):
                        state.pop(key, None)
                    add(words)

            else:
                # match whole words, so a quoted value 'foo-' does not match 'foo- bar'
                words = ("set",) + words[1:]
                removed = [key for key, entry in state.items() if entry[: len(words)] == words]
                if removed or not have_running:
                    updates.append(line)
                    for key in removed:
                        siblings.get(state.pop(key)[:-1], set()).discard(key)

        diff["config_diff"] = list(updates)
        return diff

    def run_commands(self, commands=None, check_rc=True):
        if commands is None:
            raise ValueError("'commands' value is required")

        responses = list()
        for cmd in to_list(commands):
            if not isinstance(cmd, Mapping):
                cmd = {"command": cmd}

            output = cmd.pop("output", None)
            if output:
                raise ValueError("'output' value %s is not supported for run_commands" % output)

            try:
                out = self.send_command(**cmd)
            except AnsibleConnectionFailure as e:
                if check_rc:
                    raise
                out = getattr(e, "err", e)

            responses.append(out)

        return responses

    def get_device_operations(self):
        return {
            "supports_diff_replace": False,
            "supports_commit": True,
            "supports_rollback": False,
            "supports_defaults": False,
            "supports_onbox_diff": True,
            "supports_commit_comment": True,
            "supports_multiline_delimiter": False,
            "supports_diff_match": True,
            "supports_diff_ignore_lines": False,
            "supports_generate_diff": False,
            "supports_replace": False,
        }

    def get_option_values(self):
        return {
            "format": ["text", "set"],
            "diff_match": ["line", "enforce", "none"],
            "diff_replace": [],
            "output": [],
        }

    def get_capabilities(self):
        result = super(Cliconf, self).get_capabilities()
        result["device_operations"] = self.get_device_operations()
        result.update(self.get_option_values())
        return json.dumps(result)

    def set_cli_prompt_context(self):
        """
        Make sure we are in the operational cli mode
        :return: None
        """
        if self._connection.connected:
            self._update_cli_prompt_context(config_context="#", exit_command="exit discard")
