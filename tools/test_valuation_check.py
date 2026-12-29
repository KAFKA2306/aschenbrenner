import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("valuation_check.py")

def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)

class ValuationCheckTests(unittest.TestCase):
    def test_gordon_and_repeatability(self):
        args=("gordon", "--target-value", "852e9", "--revenue", "50e9", "--multiple", "25")
        x=run(*args); y=run(*args)
        self.assertEqual(x.stdout,y.stdout)
        d=json.loads(x.stdout)
        self.assertAlmostEqual(d["required_annual_fcf"],59.64e9,places=2)
        self.assertAlmostEqual(d["required_fcf_margin"],1.1928)

    def test_bad_assumptions(self):
        self.assertNotEqual(run("gordon","--cash-yield","0.03").returncode,0)

    def test_scientific_notation(self):
        d=json.loads(run("gordon","--target-value=1.25e12","--revenue=50e9","--multiple=25").stdout)
        self.assertAlmostEqual(d["required_annual_fcf"],87.5e9,places=2)

    def test_window_formula(self):
        d=json.loads(run("window","--equity-value","100","--effective-months","24","--discount-bps","500").stdout)
        expect=(1-(1.05)**-2)/(12*((1.05)**(1/12)-1))
        self.assertAlmostEqual(d["discounted_years"],expect)

    def test_missing_and_zero_window(self):
        for args in (("window",), ("window","--equity-value","1","--effective-months","0","--discount-bps","0")):
            d=json.loads(run(*args).stdout)
            self.assertEqual(d["status"],"needs_evidence")
            self.assertIsNone(d["discounted_years"])

if __name__ == "__main__": unittest.main()
