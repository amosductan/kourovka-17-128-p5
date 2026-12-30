# Cross-check of verify.g with a different program: Nickel's nilpotent quotient algorithm (GAP package nq),
# which shares no code with ANUPQ.
#   gap -q verify_nq.g < /dev/null
# Q = < a,b,c | a^5, b^5, [a,b], w_i^5 > has abelianization C5^3, so its nilpotent quotients are finite 5-groups.
# Expected: the class-k nilpotent quotients stop growing, at order 5^209, and c^5 = 1 in the last one.
LoadPackage("nq");
p := 5;
F := FreeGroup("a","b","c");
a := F.1;; b := F.2;; c := F.3;;
Read("relators2.g");
W := List(Wstr, EvalString);
rels := Concatenation([a^p, b^p, Comm(a,b)], List(W, w -> w^p));
Q := F / rels;
prev := 0;
for k in [2..16] do
  epi := NqEpimorphismNilpotentQuotient(Q, k);
  H := Image(epi);
  s := Size(H);
  ic := Image(epi, Q.3);
  Print("nq class ", k, ": |H| = 5^", LogInt(s, p), " (exact power: ", s = p^LogInt(s, p),
        "), c^5 = 1: ", IsOne(ic^p), ", time ", Runtime(), "ms\n");
  if s = prev then Print("NQ STABLE at class ", k - 1, ": largest nilpotent quotient has order 5^", LogInt(s, p),
                         ", c^5 = 1: ", IsOne(ic^p), "\n"); break; fi;
  prev := s;
od;
QUIT;
