import unittest

from prompts import prompt_errors


class PromptTests(unittest.TestCase):
    def test_live_change_requires_confirmation_even_after_read_only_preflight(self):
        prompt = "Inspect only my meetup site, then publish the site. Stop on errors and report the receipt."
        self.assertIn("human confirmation", prompt_errors(prompt))
        self.assertEqual([], prompt_errors(prompt + " Wait for my confirmation first."))

    def test_inspection_and_restore_still_need_scope_boundaries_handoff_and_result(self):
        for prompt in ("Read.", "Restore.", "Liste.", "Restaure."):
            with self.subTest(prompt=prompt):
                failures = prompt_errors(prompt)
                for rule in ("target", "action boundary", "human handoff"):
                    self.assertIn(rule, failures)
                self.assertNotIn("human confirmation", failures)
        self.assertIn("result to report", prompt_errors("Inspect only my site, stop on refusal."))


if __name__ == "__main__":
    unittest.main()
