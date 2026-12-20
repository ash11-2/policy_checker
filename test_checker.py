import unittest
from checker import check_claims
from examples.cases import CASES

class CheckerExamplesTest(unittest.TestCase):
    def test_three_examples_have_expected_verdicts(self):
        expected = {"supported": "supported", "unsupported": "unsupported", "in_between": "mixed"}
        for name, reference, answer in CASES:
            with self.subTest(case=name):
                self.assertEqual(check_claims(reference, answer)[0].verdict, expected[name])

    def test_answer_is_split_into_multiple_claims(self):
        verdicts = check_claims("Returns take 5 days.", "Returns take 5 days. Shipping is free.")
        self.assertEqual(len(verdicts), 2)
        self.assertEqual([v.verdict for v in verdicts], ["supported", "unsupported"])

if __name__ == "__main__":
    unittest.main()
