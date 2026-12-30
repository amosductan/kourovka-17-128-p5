# Kourovka 17.128 (Jabara): the answer is yes for p = 5, by computer (29 Dec 2026)

Status: computed and cross-checked on 29 Dec 2026, and reached independently by OpenAI Codex the same day. Posted on
Zenodo that day while checking continues: no mathematician has reviewed this. I've found no earlier public result for
p = 5 (search below). The general question (p >= 7) is still open.

## The problem

17.128. Let T be a finite p-group admitting an elementary abelian group of automorphisms A of order p^2 such that in
the semidirect product P = TA every element of P \ T has order p. Does it follow that T is of exponent p? (E. Jabara)

## What was known

If T has exponent above p, the elements of P of order above p generate a nontrivial subgroup inside T, of index at
least p^2, so P is a counterexample to the Hughes conjecture. The conjecture holds for p = 2, 3, so the answer is yes
there. For p = 5 it fails: the first counterexamples are due to Wall (1967) and Khukhro (1981, a 3-generator group of order
5^917), and Havas and Vaughan-Lee (J. Algebra 322 (2009) 791-801) give a 3-generator group
P = <a, b, c> of order 5^46 in which every element outside a subgroup of index 25 has order 5 while that subgroup
has elements of order 25.
In that group a and b cannot commute (by the theorem below; the paper does not say so); 17.128 asks for more, namely that the subgroup T has
a complement A in P that is elementary abelian of order 25. So for p = 5 the question is whether that extra
condition removes such examples.

## Result

**Theorem (computer-assisted).** Let T be a finite 5-group and A an elementary abelian group of automorphisms of T of
order 25 such that every element of TA outside T has order 5. Then T has exponent 5.

**Proof.** Let F be free on a, b, c. For a word w in F let s(w) = (exponent sum of a, exponent sum of b) mod 5.
Let w_1, ..., w_280 be the words in `relators2.g`; each has s(w_i) != (0, 0) (checked by `verify.g`). Put

    Q = < a, b, c | a^5, b^5, [a, b], w_1^5, ..., w_280^5 >.

*Step 1 (machine).* The 5-quotient algorithm with class bound 20 returns a quotient of Q of order 5^209 and 5-class 12.
Since the class-13 quotient already has class 12, the lower exponent-5 central series of Q is stationary from the
12th term on, so every finite 5-group that is a quotient of Q is a quotient of this group G. In G, c^5 = 1.

*Step 2.* Let P = TA be as in the theorem, A = <x, y>, and take any t in T. Map a, b, c to x, y, t. The relators
a^5, b^5, [a, b] hold. P/T is isomorphic to A, and under F -> P -> P/T a word w goes to x^i y^j with (i, j) = s(w).
So each w_i goes to an element of P outside T, which has order 5, and w_i^5 goes to 1. Hence <x, y, t> is a
finite 5-group that is a quotient of Q, so of G, and t^5 = 1. As t was arbitrary, T has exponent 5. QED

The words w_i were found by sampling (see below), but the proof does not depend on how they were found: only on
s(w_i) != (0, 0) and on Step 1.

## How Step 1 was checked

| Check | File | Outcome |
|---|---|---|
| ANUPQ (GAP interface to the ANU p-quotient program), class bound 20 | `verify.g`, `verify.out` | order 5^209, 5-class 12, c of order 5 |
| nq (Nickel's nilpotent quotient program; shares no code with ANUPQ) | `verify_nq.g`, `verify_nq.out` | nilpotent quotients of class 2..13 have orders 5^5, 10, 20, 30, 54, 83, 117, 168, 189, 202, 209, 209; c^5 = 1 |
| Control, p = 3 (answer known) | `ctl_p3.g`, `ctl_p3.out` | stops at 3^5, c of order 3 (a small case that exercises little; the output labels say log5 where log3 is meant) |
| Positive control: drop [a,b] = 1 (the Hughes setting, plus the relator [c,a,b] of the Havas-Vaughan-Lee group) | `ctl_hvl.g`, `ctl_hvl.out` | c has order 25 at classes 9 and 10, consistent with the published counterexamples to the Hughes conjecture. So the method does see a counterexample when there is one |
| Second relator set, p = 5, other random seed, nq | `univ_nq.g`, `univ_nq_p5_s2.out`, `relators_p5_s2.g` | not finished (stopped by hand, slow in GAP): same orders through class 10 (5^189), c of order 5 throughout |
| Codex clean-room (given only the problem and the 2009 paper) | `codex-check/` (`PROVENANCE.md` first) | same verdict, yes for p = 5, by a different route (Lie ring argument plus a small linear-algebra certificate); its layer sizes match the orders above class by class |

Reproduce (WSL Ubuntu, GAP 4.15 with packages anupq and nq from apt):

    ulimit -v 2500000
    gap -q verify.g < /dev/null        # 1.5 to 20 minutes here, depending on what else is running
    gap -q verify_nq.g < /dev/null     # 1 to 4 minutes

## How the words were found

`univ.g` (first run, output `univ.out`) and `univ2.g` (the same run again, saving the words; GAP's default random
seed is fixed, so the two runs are identical) work class by class: compute the class-k 5-quotient of the current
presentation, sample words a^i b^j t with (i, j) != (0, 0) and t a product of conjugates of c, and add w^5 as a relator
whenever w does not have order 5 in the quotient; repeat until 4000 samples all pass. 280 words were enough.
Orders by class: 5^3, 5, 10, 20, 30, 54, 83, 117, 168, 189, 202, 209, then no growth.

`ctl_hvl.g` had two earlier wrong versions the same morning (they imposed fifth powers on more elements than the Hughes
setting does, so they could not show order 25); the file here is the corrected one.

## Not done

- **p = 7 and up.** `univ_p7.g` is the same search at p = 7, stopped by hand in class 9 (`univ_p7.out`). The group roughly doubles
  per class (7^407 at class 8, 7^874 at class 9 before its relators were complete), so this is not a laptop job with these
  tools. Codex's route (linear algebra in a graded Lie algebra, `codex-check/ANSWER.md`) is the more likely way to p = 7;
  not tried.
- **A proof by hand.** None. The two programs are established ones, but the theorem rests on them. Both get the
  presentation through the same GAP layer; the check that shares nothing with them is Codex's.
- **A mathematician's read.** Both the proof here and Codex's are AI work. Codex's written argument has not been
  checked line by line. A rerun in Magma (pQuotient or NilpotentQuotient) would be a third program.
- G may be larger than the true universal group (only 280 sampled relators), so 5^209 is an upper bound for that
  group, not its order. The theorem does not need the exact order.

## Prior-work check (29 Dec 2026)

No claim found for 17.128, for any prime: Kourovka Notebook 21st ed. (arXiv:1401.0300v52, 14 Dec 2026) lists it open
with no comment; Zenodo (all 263 "Kourovka" records, plus "Hughes subgroup", "splitting automorphism", "anti-Hughes");
GitHub repo and issue search (only a statement of the problem in google-deepmind/formal-conjectures PR 11662);
arXiv search on the same words; full text of arXiv:2607.17477 and arXiv:2608.29219 (two papers solving batches of
Kourovka problems), neither mentions 17.128. Not searched: MathSciNet and zbMATH citation lists, GitHub code search (needs sign-in).
Zenodo was searched again just before the deposit (newest "Kourovka" records, "Hughes conjecture", "Jabara"): nothing on 17.128.
The origin paper of Jabara's question was not found.

References: G. Havas, M. Vaughan-Lee, On counterexamples to the Hughes conjecture, J. Algebra 322 (2009) 791-801
(preprint https://staff.itee.uq.edu.au/havas/hughes/hpp.pdf). E. I. Khukhro, Mat. Sb. 116 (1981) (Hughes problem,
splitting automorphisms of prime order).

## AI disclosure

The programs, the proof above and this write-up were produced by AI systems (Anthropic's Claude; OpenAI Codex for the
separate check in `codex-check/`) working at my direction. I chose the problem, set the checks to run and decided what
to claim. No mathematician has reviewed any of it. Amos Ductan, independent researcher, ORCID 0009-0003-4462-0471.

Text: CC BY 4.0. Code, relator files and outputs: MIT. See `LICENSE-TEXT.md` and `LICENSE`.
