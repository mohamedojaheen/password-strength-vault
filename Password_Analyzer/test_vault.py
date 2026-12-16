import hashlib
import os
import tempfile
import unittest

from analyzer import check_password_strength, provide_feedback
from storage import retrieve_passwords, store_password
from utils import calculate_entropy


class AnalyzerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.breached = os.path.join(folder.name, "breached.txt")
        with open(self.breached, "w") as handle:
            handle.write(hashlib.sha1(b"password").hexdigest() + "\n")

    def test_breached_password_is_reported(self):
        result = check_password_strength("password", self.breached)
        self.assertTrue(result["is_breached"])
        self.assertTrue(result["contains_common_patterns"])

    def test_strong_password_needs_no_feedback(self):
        result = check_password_strength("Vq7#mLp2!zRt9@Kd", self.breached)
        self.assertEqual(provide_feedback(result), [])

    def test_unlisted_characters_do_not_crash(self):
        self.assertEqual(calculate_entropy("    "), 0.0)


class StorageTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "passwords.json")
        store_password("example-secret", "master", self.path)

    def test_round_trip(self):
        self.assertEqual(retrieve_passwords("master", self.path)["password_1"]["password"], "example-secret")

    def test_password_is_not_stored_in_plain_text(self):
        with open(self.path) as handle:
            self.assertNotIn("example-secret", handle.read())

    def test_wrong_master_password_reveals_nothing(self):
        self.assertEqual(retrieve_passwords("wrong", self.path), {})


if __name__ == "__main__":
    unittest.main()
