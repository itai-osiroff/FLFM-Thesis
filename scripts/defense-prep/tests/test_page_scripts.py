import shutil
import subprocess
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


@unittest.skipUnless(shutil.which("node"), "Node is not installed")
class PageScriptTest(unittest.TestCase):
    def test_quotes(self):
        done = subprocess.run(["node", str(HERE / "quotes_check.mjs")], capture_output=True, text=True, timeout=30)
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_every_script_parses(self):
        for script in sorted((HERE.parent / "app" / "static").glob("*.js")):
            done = subprocess.run(["node", "--input-type=module", "--check"], input=script.read_bytes(),
                                  capture_output=True, timeout=30)
            self.assertEqual(done.returncode, 0, (script.name, done.stderr.decode("utf-8", "replace")))


if __name__ == "__main__":
    unittest.main()
