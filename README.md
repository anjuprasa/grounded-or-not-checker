# Grounded or not

A small Python checker that compares each sentence in an AI answer with the
single best-matching sentence in a policy reference. It uses only Python's
standard library; pytest is needed only to run the tests.

## Run the examples

```bash
python checker.py
```

The command prints three refund-policy cases as JSON: fully supported, not
supported, and in between. Each claim result includes its verdict, overlap
ratio, and the best-matching reference sentence as evidence.

## Run the tests

```bash
python -m pytest
```

## How the check works

The checker splits both texts at `.`, `?`, and `!`. It lowercases words,
ignores a small set of common stop words, and compares unique meaningful words.
For each answer sentence, the overlap ratio is the fraction of its meaningful
words found in one reference sentence. The highest-scoring reference sentence
is returned as evidence.

- **Supported:** ratio is at least `0.8`.
- **Partially supported:** ratio is at least `0.4` and below `0.8`.
- **Not supported:** ratio is below `0.4`.

The thresholds are named constants at the top of `checker.py`. A multi-assertion
sentence is judged as one claim, so writing separate assertions as separate
sentences gives clearer results.

## Known limitations

The checker matches words, not meaning. For example, with the reference
`Refunds are available within 30 days of purchase`, the answer
`You can get your money back within a month` may be marked not supported even
though it expresses a similar idea. Paraphrases and synonyms can score poorly.
Likewise, overlapping words do not prove that a claim is true; the overlap
ratio is only a simple signal for a reader to review alongside the evidence.
