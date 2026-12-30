# Task: decide Kourovka problem 17.128 for the prime p = 5

Read `sources/problem.txt` (the problem, verbatim) and `sources/havas-vaughan-lee-2009-preprint.pdf` (a published paper on
counterexamples to the Hughes conjecture, which is related background). Work only inside this folder.

Question: for p = 5, is the answer to 17.128 yes or no? Give either
- a counterexample (an explicit finite 5-group T with the group A, in a form a program can check), or
- a proof that none exists. A computer-assisted proof is fine, as long as every step a reader must trust is stated
  exactly: what was computed, with which program, on which input, and why the computed facts imply the answer.
If you cannot decide it, say so plainly and report exactly how far you got. Do not guess. "Could not decide" is an
acceptable answer; an unsupported yes or no is not.

Tools: GAP 4.15 is installed in WSL Ubuntu with the packages anupq, nq, polycyclic and autpgrp (run it as
`wsl -d Ubuntu -- bash -lc 'gap -q yourfile.g < /dev/null'`; without the `< /dev/null` it waits at a prompt). Python 3.11 is
`python`. You may also write your own programs. Do not install anything. Do not run `wsl --shutdown`.

Limits: at most 2 GiB of memory for any process you start (inside WSL use `ulimit -v 2000000`), at most 3 hours of
wall-clock time in total. No web access. Do not read anything outside this folder (the WSL GAP installation is the one
exception, and inside WSL only /usr/share/gap, /usr/lib and your own files under a folder you create in /tmp).

Deliver, in this folder:
- `ANSWER.md`: the verdict (YES for p = 5 / NO for p = 5 / COULD NOT DECIDE), the argument, and exact commands to
  reproduce every computation, with their outputs and run times.
- every script and input file the argument uses, and the raw output files.
