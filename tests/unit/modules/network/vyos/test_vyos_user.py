# (c) 2016 Red Hat Inc.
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

# Make coding more python3-ish
from __future__ import absolute_import, division, print_function


__metaclass__ = type

from unittest.mock import patch

from ansible_collections.vyos.vyos.plugins.modules import vyos_user
from ansible_collections.vyos.vyos.plugins.modules.vyos_user import update_objects
from ansible_collections.vyos.vyos.tests.unit.modules.utils import set_module_args

from .vyos_module import TestVyosModule, load_fixture


class TestVyosUserModule(TestVyosModule):
    module = vyos_user

    def setUp(self):
        super(TestVyosUserModule, self).setUp()

        self.mock_get_config = patch(
            "ansible_collections.vyos.vyos.plugins.modules.vyos_user.get_config",
        )
        self.get_config = self.mock_get_config.start()

        self.mock_load_config = patch(
            "ansible_collections.vyos.vyos.plugins.modules.vyos_user.load_config",
        )
        self.load_config = self.mock_load_config.start()

    def tearDown(self):
        super(TestVyosUserModule, self).tearDown()
        self.mock_get_config.stop()
        self.mock_load_config.stop()

    def load_fixtures(self, commands=None, filename=None):
        self.get_config.return_value = load_fixture("vyos_user_config.cfg")
        self.load_config.return_value = dict(diff=None, session="session")

    def test_vyos_user_password(self):
        set_module_args(dict(name="ansible", configured_password="test"))
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            ["set system login user ansible authentication plaintext-password test"],
        )

    def test_vyos_user_password_special_chars(self):
        set_module_args(dict(name="ansible", configured_password="test$123!@"))
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication plaintext-password 'test$123!@'",
            ],
        )

    def test_vyos_user_password_embedded_quote(self):
        set_module_args(dict(name="ansible", configured_password="pa'ss"))
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication plaintext-password 'pa'\"'\"'ss'",
            ],
        )

    def test_vyos_user_password_complex_special_chars(self):
        set_module_args(dict(name="ansible", configured_password="P@ss w0rd!$#'xy\\"))
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication plaintext-password 'P@ss w0rd!$#'\"'\"'xy\\'",
            ],
        )

    def test_vyos_user_delete(self):
        set_module_args(dict(name="ansible", state="absent"))
        result = self.execute_module(changed=True)
        self.assertEqual(result["commands"], ["delete system login user ansible"])

    def test_vyos_user_purge(self):
        set_module_args(dict(purge=True))
        result = self.execute_module(changed=True)
        self.assertEqual(
            sorted(result["commands"]),
            sorted(
                [
                    "delete system login user ansible",
                    "delete system login user admin",
                    "delete system login user ssh",
                ],
            ),
        )

    def test_vyos_user_update_password_changed(self):
        set_module_args(
            dict(
                name="test",
                configured_password="test",
                update_password="on_create",
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            ["set system login user test authentication plaintext-password test"],
        )

    def test_vyos_user_update_password_on_create_ok(self):
        set_module_args(
            dict(
                name="ansible",
                configured_password="test",
                update_password="on_create",
            ),
        )
        self.execute_module()

    def test_vyos_user_update_password_always(self):
        set_module_args(
            dict(
                name="ansible",
                configured_password="test",
                update_password="always",
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            ["set system login user ansible authentication plaintext-password test"],
        )

    def test_vyos_user_set_ssh_key(self):
        set_module_args(
            dict(
                name="ansible",
                public_keys=[
                    dict(
                        name="user@host",
                        key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu",
                        type="ssh-ed25519",
                    ),
                ],
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication public-keys user@host key 'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu'",
                "set system login user ansible authentication public-keys user@host type 'ssh-ed25519'",
            ],
        )

    def test_vyos_user_set_security_keys(self):
        set_module_args(
            dict(
                name="ansible",
                public_keys=[
                    dict(
                        name="ecdsa@host",
                        key="AAAAInNrLWVjZHNhLXNoYTItbmlzdHAyNTZAb3BlbnNzaC5jb20AAAAIbmlzdHAyNTY",
                        type="sk-ecdsa-sha2-nistp256@openssh.com",
                    ),
                    dict(
                        name="ed25519@host",
                        key="AAAAGnNrLXNzaC1lZDI1NTE5QG9wZW5zc2guY29tAAAAIFIR0jrMvBdmvTJNY5EDhOD",
                        type="sk-ssh-ed25519@openssh.com",
                    ),
                ],
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication public-keys "
                "ecdsa@host key 'AAAAInNrLWVjZHNhLXNoYTItbmlzdHAyNTZAb3BlbnNzaC5jb20AAAAIbmlzdHAyNTY'",
                "set system login user ansible authentication public-keys ecdsa@host "
                "type 'sk-ecdsa-sha2-nistp256@openssh.com'",
                "set system login user ansible authentication public-keys ed25519@host "
                "key 'AAAAGnNrLXNzaC1lZDI1NTE5QG9wZW5zc2guY29tAAAAIFIR0jrMvBdmvTJNY5EDhOD'",
                "set system login user ansible authentication public-keys ed25519@host "
                "type 'sk-ssh-ed25519@openssh.com'",
            ],
        )

    def test_vyos_user_set_ssh_key_idempotent(self):
        set_module_args(
            dict(
                name="ssh",
                public_keys=[
                    dict(
                        name="user@host",
                        key="AAAAB3NzaC1yc2EAAAADAQABAAABAQD",
                        type="ssh-rsa",
                    ),
                ],
            ),
        )
        self.load_fixtures()
        result = self.execute_module(changed=False)
        self.assertEqual(result["commands"], [])

    def test_vyos_user_set_ssh_key_change(self):
        set_module_args(
            dict(
                name="ssh",
                public_keys=[
                    dict(
                        name="user@host",
                        key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu",
                        type="ssh-ed25519",
                    ),
                ],
            ),
        )
        self.load_fixtures()
        result = self.execute_module(
            changed=True,
            commands=[
                "set system login user ssh authentication public-keys user@host key 'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu'",
                "set system login user ssh authentication public-keys user@host type 'ssh-ed25519'",
            ],
        )

    def test_vyos_user_set_ssh_key_add_and_remove(self):
        set_module_args(
            dict(
                name="ssh",
                public_keys=[
                    dict(
                        name="noone@nowhere",
                        key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu",
                        type="ssh-ed25519",
                    ),
                ],
            ),
        )
        self.load_fixtures()
        result = self.execute_module(
            changed=True,
            commands=[
                "delete system login user ssh authentication public-keys user@host",
                "set system login user ssh authentication public-keys noone@nowhere key 'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2uyuhu'",
                "set system login user ssh authentication public-keys noone@nowhere type 'ssh-ed25519'",
            ],
        )

    def test_vyos_user_set_ssh_key_empty(self):
        # explicitly empty public_keys removes all existing keys
        set_module_args(
            dict(
                name="ssh",
                public_keys=[],
            ),
        )
        self.load_fixtures()
        self.execute_module(
            changed=True,
            commands=["delete system login user ssh authentication public-keys user@host"],
        )

    def test_vyos_user_set_encrypted_password(self):
        set_module_args(
            dict(
                name="ansible",
                encrypted_password="$6$rounds=656000$SALT$HASH",
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            result["commands"],
            [
                "set system login user ansible authentication encrypted-password '$6$rounds=656000$SALT$HASH'",
            ],
        )

    def test_vyos_user_set_encrypted_password_idem(self):
        set_module_args(
            dict(
                name="ansible",
                encrypted_password="$6$ZfvSv6A50W6yNPYX$4HP5eg2sywcXYxTqhApQ7zvUvx0HsQHrI9xuJoFLy2gM/",
            ),
        )
        result = self.execute_module(changed=False)

    def test_vyos_user_aggregate_with_public_keys(self):
        set_module_args(
            dict(
                aggregate=[
                    dict(
                        name="user1",
                        public_keys=[
                            dict(
                                name="user1@host1",
                                key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2u",
                                type="ssh-ed25519",
                            ),
                        ],
                    ),
                    dict(
                        name="user2",
                        public_keys=[
                            dict(
                                name="user2@host2",
                                key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2u",
                                type="ssh-ed25519",
                            ),
                        ],
                    ),
                ],
            ),
        )
        result = self.execute_module(changed=True)
        self.assertEqual(
            sorted(result["commands"]),
            sorted(
                [
                    "set system login user user1 authentication public-keys user1@host1 key 'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2u'",
                    "set system login user user1 authentication public-keys user1@host1 type 'ssh-ed25519'",
                    "set system login user user2 authentication public-keys user2@host2 key 'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD+eixvbOinhY1eBU2u'",
                    "set system login user user2 authentication public-keys user2@host2 type 'ssh-ed25519'",
                ],
            ),
        )

    def test_vyos_user_loop_existing_user_with_new_public_keys(self):
        # Regression: second looped call for an existing user with fields absent from `have`
        set_module_args(
            dict(
                name="admin",
                full_name="Admin User",
                public_keys=[
                    dict(
                        name="admin@host",
                        key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD",
                        type="ssh-ed25519",
                    ),
                ],
            ),
        )

        self.execute_module(
            changed=True,
            commands=[
                "set system login user admin full-name 'Admin User'",
                "set system login user admin authentication public-keys admin@host key "
                "'AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD'",
                "set system login user admin authentication public-keys admin@host type "
                "'ssh-ed25519'",
            ],
        )

    def test_vyos_user_existing_user_no_changes(self):
        set_module_args(dict(name="admin"))
        result = self.execute_module(changed=False)
        self.assertEqual(result["commands"], [])

    # T9556 regressions: aggregate update_password on existing users
    def test_vyos_user_aggregate_existing_users_with_update_password(self):
        # main raised KeyError: 'update_password' for existing users
        set_module_args(
            dict(
                aggregate=[
                    dict(name="admin", update_password="on_create"),
                    dict(name="ansible", update_password="on_create"),
                ],
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["commands"], [])

    def test_vyos_user_aggregate_on_create_keeps_existing_password(self):
        set_module_args(
            dict(
                aggregate=[
                    dict(name="ansible", configured_password="pw", update_password="on_create"),
                ],
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["commands"], [])

    def test_vyos_user_aggregate_on_create_sets_new_user_password(self):
        set_module_args(
            dict(
                aggregate=[
                    dict(name="newuser", configured_password="pw", update_password="on_create"),
                ],
            ),
        )
        self.execute_module(
            changed=True,
            commands=["set system login user newuser authentication plaintext-password pw"],
        )

    def test_vyos_user_aggregate_update_password_inherits_top_level(self):
        set_module_args(
            dict(
                aggregate=[dict(name="ansible", configured_password="pw")],
                update_password="on_create",
            ),
        )
        result = self.execute_module(changed=False)
        self.assertEqual(result["commands"], [])

    def test_vyos_user_aggregate_update_password_item_overrides_top_level(self):
        set_module_args(
            dict(
                aggregate=[
                    dict(name="ansible", configured_password="pw", update_password="always"),
                ],
                update_password="on_create",
            ),
        )
        self.execute_module(
            changed=True,
            commands=["set system login user ansible authentication plaintext-password pw"],
        )

    # T9556 regressions: omitted public_keys must not delete existing keys
    def test_vyos_user_full_name_preserves_public_keys(self):
        set_module_args(dict(name="ssh", full_name="SSH User"))
        self.execute_module(
            changed=True,
            commands=["set system login user ssh full-name 'SSH User'"],
        )

    def test_vyos_user_password_preserves_public_keys(self):
        set_module_args(dict(name="ssh", configured_password="pw"))
        self.execute_module(
            changed=True,
            commands=["set system login user ssh authentication plaintext-password pw"],
        )

    def test_vyos_user_multiple_changes_no_duplicate_commands(self):
        # main queued the user once per changed field, duplicating every command
        set_module_args(dict(name="ssh", full_name="SSH User", configured_password="pw"))
        result = self.execute_module(
            changed=True,
            commands=[
                "set system login user ssh full-name 'SSH User'",
                "set system login user ssh authentication plaintext-password pw",
            ],
        )
        self.assertEqual(len(result["commands"]), len(set(result["commands"])))

    def test_vyos_user_aggregate_empty_public_keys_overrides_top_level(self):
        set_module_args(
            dict(
                aggregate=[dict(name="ssh", public_keys=[])],
                public_keys=[
                    dict(
                        name="other@host",
                        key="AAAAC3NzaC1lZDI1NTE5AAAAIFIR0jrMvBdmvTJNY5EDhOD",
                        type="ssh-ed25519",
                    ),
                ],
            ),
        )
        self.execute_module(
            changed=True,
            commands=["delete system login user ssh authentication public-keys user@host"],
        )


class TestVyosUserUpdateObjects(TestVyosModule):
    def test_new_user_is_added(self):
        want = [{"name": "new", "full_name": None}]
        self.assertEqual(update_objects(want, []), [(want[0], {})])

    def test_existing_user_unchanged(self):
        have = [{"name": "a", "full_name": "A", "public_keys": []}]
        want = [{"name": "a", "full_name": "A", "public_keys": []}]
        self.assertEqual(update_objects(want, have), [])

    def test_existing_user_falsy_values_ignored(self):
        have = [{"name": "a", "full_name": "A"}]
        want = [{"name": "a", "full_name": None, "public_keys": None}]
        self.assertEqual(update_objects(want, have), [])

    def test_existing_user_key_missing_from_have(self):
        have = [{"name": "a"}]
        want = [{"name": "a", "full_name": "A"}]
        self.assertEqual(update_objects(want, have), [(want[0], have[0])])

    def test_existing_user_changed_value_appended_once(self):
        have = [{"name": "a", "full_name": "A", "encrypted_password": "x"}]
        want = [{"name": "a", "full_name": "B", "encrypted_password": "y"}]
        self.assertEqual(update_objects(want, have), [(want[0], have[0])])

    def test_multiple_users(self):
        have = [{"name": "a", "full_name": "A"}, {"name": "b", "full_name": "B"}]
        want = [
            {"name": "a", "full_name": "A"},
            {"name": "b", "full_name": "changed"},
            {"name": "c", "full_name": "C"},
        ]
        self.assertEqual(
            update_objects(want, have),
            [(want[1], have[1]), (want[2], {})],
        )
