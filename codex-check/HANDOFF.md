# Kourovka 17.128, p = 5 | 2026-12-29

Local result **YES**. [ANSWER.md](ANSWER.md) gives the proof, reproducible commands, timings and raw output references. The commuting complement rules out class 9. Scaling then forces class at least 13, where the verified Lie calculation gives zero.

## Review record

Cold read-only review, round 1, **VERDICT: SHIP**. No findings requiring fixes. The reviewer checked the argument, reran the checker and preliminary search, reproduced the certificate in memory, cross-checked the ranks by a separate expansion and tested rejection of invalid relations. This is a local review, with no claim of external peer review.

Reviewed SHA-256 digests

```text
897D594E658BDA5E8C6676DF5A0CA06899A61FFD91E57DADDBCAD87814908E64  ANSWER.md
AF4BF84B674B958088062D3EF652D55B946517C563DDDCCB487313B920D948BC  check.py
E5DD6CCF7949EC0701879867C7C4211A21DCB1D4E5BDA858E49C53DC3ABFBEA7  certificate.json
```

The files are local only. No commit, push, deployment, site, external PDF update or publication was made. The task confines work to this folder. WSL was unavailable and the proof uses only Python. Peak memory was not independently measured. No literature search was performed beyond the two supplied sources.

To verify a copy, run `python -B check.py certificate.json` from this folder and compare the counts with `check.txt`. For any future publication, have a group theorist review the proof and check the current literature first.

