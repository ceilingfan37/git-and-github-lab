import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parent / "analysis.py"


class TestAnalysis(unittest.TestCase):
    def test_output(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            capture_output=True,
            text=True,
            check=True,
        )
        expected = (
            "total sales: 215\n"
            "average sales: 107.5\n"
            "largest sale: 120\n"
        )
        self.assertEqual(result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
