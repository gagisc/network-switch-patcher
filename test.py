import unittest
from pathlib import Path

from fixes import fix_supported_for_vendor, get_fix, list_fixes
from patcher import apply_fix, build_command_sequence, load_config

TEST_CONFIG = Path(__file__).with_name("config.json")


class TestSwitchPatcher(unittest.TestCase):
    def test_load_config(self):
        config = load_config(TEST_CONFIG)
        self.assertIn("switches", config)
        self.assertIn("sw-core-01", config["switches"])

    def test_list_fixes(self):
        fixes = list_fixes()
        self.assertIn("cisco-err-disabled", fixes)
        self.assertIn("juniper-lldp-enable", fixes)

    def test_vendor_support(self):
        self.assertTrue(fix_supported_for_vendor("cisco-err-disabled", "cisco"))
        self.assertFalse(fix_supported_for_vendor("cisco-err-disabled", "juniper"))
        self.assertTrue(fix_supported_for_vendor("juniper-lldp-enable", "juniper"))

    def test_build_command_sequence_juniper(self):
        fix = get_fix("juniper-lldp-enable")
        cmds = build_command_sequence(fix, "juniper", dry_run=False)
        self.assertIn("configure", cmds)
        self.assertIn("set protocols lldp interface all", cmds)
        self.assertIn("commit confirmed", cmds)
        self.assertIn("show configuration protocols lldp", cmds)

    def test_build_command_sequence_cisco(self):
        fix = get_fix("cisco-err-disabled")
        cmds = build_command_sequence(fix, "cisco", dry_run=False)
        self.assertIn("errdisable recovery cause all", cmds)
        self.assertIn("show errdisable recovery", cmds)

    def test_apply_fix_mock(self):
        config = load_config(TEST_CONFIG)
        result = apply_fix("sw-core-01", "cisco-err-disabled", config, mock=True)
        self.assertEqual(result["status"], "applied")
        self.assertIn("verification", result)

    def test_dry_run(self):
        config = load_config(TEST_CONFIG)
        result = apply_fix("sw-tor-01", "juniper-lldp-enable", config, dry_run=True, mock=True)
        self.assertEqual(result["status"], "dry_run")


if __name__ == "__main__":
    unittest.main()
