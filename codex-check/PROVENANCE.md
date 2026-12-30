# Codex clean-room check of Kourovka 17.128 at p = 5 (29 Dec 2026)

- **What Codex got:** `PROMPT.md` (in this folder), the problem text (`problem.txt`) and the Havas-Vaughan-Lee preprint
  (https://staff.itee.uq.edu.au/havas/hughes/hpp.pdf; not copied here). Nothing of ours: no code, no method, no verdict.
  Web search off, memories off, user config off. Model gpt-6.3-astra, effort high, Codex CLI 0.180.0.
- **Where it ran:** a separate work folder outside this repository, started about 8:56 AM ET, finished about 9:20 AM ET.
  The event log is kept outside this archive.
- **What it returned:** `ANSWER.md`: YES for p = 5, by a different route from ours. A minimal-class argument in the Lie
  ring of the group, plus a linear-algebra certificate (`certificate.json`, checked by `check.py`) that a graded Lie
  algebra over F_5 on a, b, c with [a,b] = 0 and a 24-term identity vanishes in degree 13. It could not reach GAP in WSL
  (access denied from its sandbox), so it used Python only. `HANDOFF.md` records Codex's own helper-agent review; that
  is Codex checking itself, not an outside review.
- **Audit (`AUDIT.txt`):** two transcripts, no paths outside the work folder, no forbidden words. One flagged "folder
  escape" is `cd /tmp/k17128` inside a WSL command the prompt allowed; WSL refused the call anyway.
- **Comparison (`compare.py`, `compare.txt`):** Codex's layer dimensions 3, 2, 5, 10, 10, 24, 29, 34, 51, 21, 13, 7, 0
  add up, class by class, to the exponents 5, 10, 20, 30, 54, 83, 117, 168, 189, 202, 209, 209 that nq and ANUPQ give
  for our presentation. Each side is an upper bound found a different way, so agreement is a consistency check.
- **What we checked of Codex's work:** reran `python -B check.py certificate.json` (prints VERIFIED; it took 14 seconds in Codex's run and up to 8 minutes on a busy machine). The written argument
  in `ANSWER.md` (sections 1 to 4) has NOT been checked line by line by us or by a mathematician.
- Both checks are AI work. Neither replaces a group theorist reading it.
