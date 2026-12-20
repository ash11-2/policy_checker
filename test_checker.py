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

    def test_labeled_claims_against_individual_policy_rules(self):
        policy = (
            "Rule 1: Employees may take 20 paid vacation days each year.\n"
            "Rule 2: Vacation requests must be submitted at least two weeks in advance.\n"
            "Rule 3: Unused vacation days expire at the end of the calendar year."
        )
        samples = [
            ("supported", "Employees may take 20 paid vacation days each year."),
            ("mixed", "Employees may take 20 paid vacation days each year, and unused days carry over."),
            ("unsupported", "Office kitchens provide free lunches every Friday."),
        ]
        for expected, claim in samples:
            with self.subTest(expected=expected, claim=claim):
                self.assertEqual(check_claims(policy, claim)[0].verdict, expected)

if __name__ == "__main__":
    unittest.main()
