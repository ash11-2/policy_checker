# Policy Claim Checker

A tiny Python CLI that flags sentence-sized claims in an AI answer against a reference policy text.
It uses lexical overlap, not an AI model or a formal fact checker. Treat verdicts as review hints:
wording changes, paraphrases, and negation can fool it.

## Requirements

Python 3.10 or newer. No third-party packages.

## Run the examples

```sh
python checker.py --demo
```

## Check your own files

Put the reference and answer into UTF-8 text files, then run:

```sh
python checker.py --reference policy.txt --answer answer.txt
```

The CLI prints JSON. Each claim has a `verdict` (`supported`, `mixed`, or `unsupported`),
matching reference sentence(s), and a short explanation.

## Run tests

```sh
python -m unittest -v
```

## Validation cases

The unit tests cover the bundled supported, mixed, and unsupported examples; splitting
multiple claims in one answer; and labeled claims against a policy written as individual
rules:

1. Employees may take 20 paid vacation days each year.
2. Vacation requests must be submitted at least two weeks in advance.
3. Unused vacation days expire at the end of the calendar year.

Expected labels for the rule-based sample:

| Claim | Expected verdict |
| --- | --- |
| Employees may take 20 paid vacation days each year. | supported |
| Employees may take 20 paid vacation days each year, and unused days carry over. | mixed |
| Office kitchens provide free lunches every Friday. | unsupported |

The bundled customer returns example uses this policy:

> Customers may return unopened items within 30 days of delivery. Refunds are issued to the original payment method.

Its labeled sample claims are:

| Claim | Expected verdict |
| --- | --- |
| Customers may return unopened items within 30 days of delivery. | supported |
| Customers can return opened items for 90 days and receive store credit. | unsupported |
| Customers may return unopened items within 30 days of delivery, and the refund is issued as cash immediately. | mixed |

Manual CLI checks also covered:

- Unrelated claims about Mars having two moons and Tokyo being Japan's capital returned
  `unsupported` with no evidence against a returns-and-refunds policy.
- The paraphrases “Customers may send back unopened products within 30 days after
  arrival” and “The original payment method receives the refund” returned `mixed`, with
  the closest policy sentence shown as evidence.

## How it works

The checker splits text into sentences (and some contrast clauses), compares meaningful words
with each reference sentence, and labels strong overlap as supported, partial overlap as mixed,
and low overlap as unsupported. It does not establish semantic entailment; have a person review
important answers.
