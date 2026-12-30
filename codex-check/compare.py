"""Compare Codex's Lie-algebra layer sizes with the group orders from the two quotient programs.
   py -3.11 compare.py     (run from this folder)
Codex: check.txt, column 'retained' = dimension of degree d (degree 1 has dimension 3).
Ours:  ../verify_nq.out, order 5^e of the class-k nilpotent quotient. Expect e_k = 3 + sum of dims for degrees 2..k."""
import re, sys
dims = {1: 3}
for line in open("check.txt"):
    m = re.fullmatch(r"(\d+) (\d+) (\d+) (\d+)", line.strip())
    if m:
        dims[int(m.group(1))] = int(m.group(4))
txt = open("../verify_nq.out").read().replace("\n", "")
ours = {int(k): int(e) for k, e in re.findall(r"nq class (\d+): \|H\| = 5\^(\d+)", txt)}
ok = True
total = 0
for d in sorted(dims):
    total += dims[d]
    if d in ours:
        same = ours[d] == total
        ok &= same
        print(f"class {d:2d}: Codex cumulative dimension {total:3d}, nq exponent {ours[d]:3d}  {'agrees' if same else 'DISAGREES'}")
    else:
        print(f"class {d:2d}: Codex cumulative dimension {total:3d}, nq exponent not reached")
print("ALL AGREE" if ok and len(ours) >= 12 else "MISMATCH OR INCOMPLETE")
sys.exit(0 if ok else 1)
