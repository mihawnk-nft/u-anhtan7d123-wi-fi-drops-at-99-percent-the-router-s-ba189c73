import os
import subprocess
import sys
import tempfile
import unittest


class TestEntry(unittest.TestCase):
    def run_entry(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            check=True,
            env=env,
            cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
            return f.read()

    def test_gate_conditions(self):
        with tempfile.TemporaryDirectory() as d:
            data = self.run_entry(d)
        text = data.decode("utf-8")  # valid UTF-8
        self.assertTrue(1 <= len(text) <= 180)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text.strip())
        self.assertIn("99%", text)

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            self.assertEqual(self.run_entry(d1), self.run_entry(d2))


if __name__ == "__main__":
    unittest.main()
