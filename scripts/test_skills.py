from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from skills import CONTRACT, END, START, sync_or_check


class PackageChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        contract = self.root / CONTRACT
        contract.parent.mkdir()
        contract.write_text("Current contract.\n", encoding="utf-8")
        self.package = self.root / "laravel-example"
        self.package.mkdir()
        self.entry = self.package / "SKILL.md"
        self.skill_text = (
            '---\nname: laravel-example\ndescription: "Run an example."\n---\n'
            f'# Example\n\n{START}\nCurrent contract.\n{END}\n'
            '\nOrdinary workflow.\n'
        )
        self.write(self.skill_text)

    def write(self, text):
        self.entry.write_text(text, encoding="utf-8")

    def test_valid_standalone_package(self):
        self.assertEqual(sync_or_check(self.root), ([], 0))

    def test_drift_check_is_read_only_and_sync_is_idempotent(self):
        stale = self.skill_text.replace("Current contract.", "Old contract.")
        self.write(stale)
        errors, _ = sync_or_check(self.root)
        self.assertIn("shared contract stale", errors[0])
        self.assertEqual(self.entry.read_text(), stale)
        self.assertEqual(sync_or_check(self.root, write=True), ([], 1))
        self.assertEqual(self.entry.read_text(), self.skill_text)
        self.assertEqual(sync_or_check(self.root, write=True), ([], 0))

    def test_malformed_block_does_not_get_rewritten(self):
        malformed = self.skill_text.replace(END, START)
        self.write(malformed)
        errors, updated = sync_or_check(self.root, write=True)
        self.assertIn("expected one pair", errors[0])
        self.assertEqual(updated, 0)
        self.assertEqual(self.entry.read_text(), malformed)

    def test_mismatched_name_or_missing_entry_fails(self):
        self.write(self.skill_text.replace("name: laravel-example", "name: laravel-other"))
        self.assertIn("match its directory", sync_or_check(self.root)[0][0])
        self.entry.unlink()
        self.assertIn("SKILL.md", sync_or_check(self.root)[0][0])

    def test_invalid_description_fails(self):
        self.write(self.skill_text.replace('"Run an example."', '""'))
        self.assertIn("non-empty string", sync_or_check(self.root)[0][0])

    def test_package_local_links_only(self):
        (self.root / "outside.md").touch()
        self.write(self.skill_text + "\n[Outside](../outside.md) [Missing](missing.md)\n")
        errors, _ = sync_or_check(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("missing or out-of-package reference" in error for error in errors))

    def test_reference_copied_with_package_passes(self):
        (self.package / "details.md").touch()
        self.write(self.skill_text + "\n[Details](details.md#section) [Spec](https://agentskills.io/)\n")
        self.assertEqual(sync_or_check(self.root), ([], 0))

    def test_inline_link_with_title_catches_missing_or_outside_target(self):
        (self.root / "outside.md").touch()
        self.write(
            self.skill_text
            + '\n[Missing](missing.md "Notes") [Outside](../outside.md \'Outside\')\n'
            + '[Parenthesized](<missing (extra).md> (Optional title))\n'
        )
        errors, _ = sync_or_check(self.root)
        self.assertEqual(len(errors), 3)
        self.assertTrue(all("missing or out-of-package reference" in error for error in errors))

    def test_reference_definitions_catch_missing_or_outside_target(self):
        (self.root / "outside.md").touch()
        self.write(
            self.skill_text
            + '\n[Missing][local] [Outside][escape]\n\n'
            + '[local]: missing.md "Details"\n[escape]:\n  <../outside.md> \'Notes\'\n'
        )
        errors, _ = sync_or_check(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("missing or out-of-package reference" in error for error in errors))

    def test_titled_and_reference_links_resolve(self):
        (self.package / "detail (notes).md").touch()
        self.write(
            self.skill_text
            + '\n[Inline](<detail (notes).md#section> "Details") [Reference][notes]\n\n'
            + '[notes]: detail%20%28notes%29.md "Notes"\n'
            + '[external]: https://agentskills.io/ "Spec"\n'
        )
        self.assertEqual(sync_or_check(self.root), ([], 0))

    def test_budget_catches_entrypoint_bloat(self):
        self.write(self.skill_text + "word " * 750 + "\n")
        self.assertIn("entrypoint words", sync_or_check(self.root)[0][0])


if __name__ == "__main__":
    unittest.main()
