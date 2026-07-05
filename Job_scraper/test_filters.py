import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from filters import is_contract


class ContractFilterTests(unittest.TestCase):
    def test_c2c_query_without_explicit_signal_fails(self):
        job = {
            "title": "Oracle Developer",
            "description": "Full lifecycle Oracle development role.",
            "c2c_search": True,
        }

        self.assertFalse(is_contract(job))

    def test_plain_contract_role_passes(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "Contract role for a senior Oracle developer.",
        }

        self.assertTrue(is_contract(job))

    def test_w2_contract_without_c2c_fails(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "Contract W2 role with health insurance and 401k.",
        }

        self.assertFalse(is_contract(job))

    def test_w2_or_c2c_fails(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "Contract W2/C2C role.",
        }

        self.assertFalse(is_contract(job))

    def test_no_w2_c2c_only_passes(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "No W2. C2C only contract role.",
        }

        self.assertTrue(is_contract(job))

    def test_full_time_without_contract_signal_fails(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "Full-time permanent role with annual salary.",
        }

        self.assertFalse(is_contract(job))

    def test_full_time_with_c2c_fails(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "Full-time role. C2C accepted.",
        }

        self.assertFalse(is_contract(job))

    def test_1099_passes(self):
        job = {
            "title": "Oracle PL/SQL Developer",
            "description": "1099 contractor engagement.",
        }

        self.assertTrue(is_contract(job))


if __name__ == "__main__":
    unittest.main()
