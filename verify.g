# Recheck of the saved presentation, independent of the sampling code in univ2.g.
#   gap -q verify.g < /dev/null
# 1. Reads the words w_1..w_m from relators2.g and checks each has (a-exponent sum, b-exponent sum) != (0,0) mod 5.
#    That is the only property the proof needs: such a word lies outside T in every group P = T A of the problem.
# 2. Runs the p-quotient algorithm (ANUPQ) on  Q = < a,b,c | a^5, b^5, [a,b], w_i^5 >  with class bound 20.
#    Expected: the quotient has p-class below 20 (so it is the largest finite 5-quotient of Q) and c^5 = 1 in it.
LoadPackage("anupq");
p := 5;
F := FreeGroup("a","b","c");
a := F.1;; b := F.2;; c := F.3;;
Read("relators2.g");
W := List(Wstr, EvalString);
ok := ForAll(W, w -> w in F and
        [ExponentSumWord(w, a) mod p, ExponentSumWord(w, b) mod p] <> [0, 0]);
Print("words: ", Length(W), ", all outside T by exponent sums: ", ok, "\n");
rels := Concatenation([a^p, b^p, Comm(a,b)], List(W, w -> w^p));
Q := F / rels;
SetInfoLevel(InfoANUPQ, 0);
epi := PqEpimorphism(Q : Prime := p, ClassBound := 20);
G := Image(epi);
ic := Image(epi, Q.3);
Print("ANUPQ, class bound 20: log5|G| = ", LogInt(Size(G), p), ", p-class ", PClassPGroup(G),
      ", order of c = ", Order(ic), "\n");
T := NormalClosure(G, Subgroup(G, [ic]));
Print("index of T = ", Index(G, T), ", nilpotency class of G = ", NilpotencyClassOfGroup(G),
      ", class of T = ", NilpotencyClassOfGroup(T), ", derived length of T = ", DerivedLength(T), "\n");
Print("RESULT: ", ok and PClassPGroup(G) < 20 and Order(ic) = p, "\n");
QUIT;
