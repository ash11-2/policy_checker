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

## How it works

The checker splits text into sentences (and some contrast clauses), compares meaningful words
with each reference sentence, and labels strong overlap as supported, partial overlap as mixed,
and low overlap as unsupported. It does not establish semantic entailment; have a person review
important answers.
