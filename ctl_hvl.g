# Positive control for univ.g: drop [a,b] = 1 and ask only what the Hughes setting asks.
#   V = < a, b, c | [c,a,b], g^5 for every g outside M >,  M = <c> Phi(V), of index 25.
# The Havas-Vaughan-Lee anti-Hughes 5-group of order 5^46 (J. Algebra 322 (2009)) is a quotient of V:
# its Hughes subgroup is M, c has order 25 in it, and [c,a,b] is one of its relators.
# So c must come out with order 25 here from class 9 on. If this control showed order 5 at class 9 or 10,
# the method in univ.g could not see a counterexample.
# A word lies outside M exactly when its (a, b) exponent sums are not both 0 mod 5.
LoadPackage("anupq");
p := 5;
KMAX := 10;
F := FreeGroup("a","b","c");
a := F.1;; b := F.2;; c := F.3;;
gensF := [a, b, c, a^-1, b^-1, c^-1];
RandomWord := function()
  local w, m;
  w := One(F);
  for m in [1..Random([1..14])] do w := w * Random(gensF); od;
  return w;
end;
W := [];
SetInfoLevel(InfoANUPQ, 0);
for k in [1..KMAX] do
  round := 0;
  repeat
    round := round + 1;
    rels := Concatenation([Comm(Comm(c,a),b)], List(W, w -> w^p));
    Q := F / rels;
    epi := PqEpimorphism(Q : Prime := p, ClassBound := k);
    G := Image(epi);
    ims := List([1..3], x -> Image(epi, Q.(x)));
    ic := ims[3];
    T := ClosureGroup(FrattiniSubgroup(G), ic);
    bad := [];
    tries := 0;
    while tries < 4000 and Length(bad) < 40 do
      tries := tries + 1;
      w := RandomWord();
      g := MappedWord(w, [a,b,c], ims);
      if [ExponentSumWord(w,a) mod p, ExponentSumWord(w,b) mod p] <> [0,0] and not IsOne(g^p) then Add(bad, w); fi;
    od;
    Append(W, bad);
    Print("class ", k, " round ", round, ": log_p|G| = ", LogInt(Size(G), p),
          ", new relators ", Length(bad), ", total ", Length(W), ", time ", Runtime(), "ms\n");
  until Length(bad) = 0;
  ufail := 0;;
  for tries in [1..2000] do
    g := Random(G);
    if not g in T and not IsOne(g^p) then ufail := ufail + 1; fi;
  od;
  Print("CLASS ", k, " DONE: log_p|G| = ", LogInt(Size(G), p), ", p-class ", PClassPGroup(G),
        ", index of M = ", Index(G, T), ", order of c = ", Order(ic),
        ", uniform check: outside-M failures ", ufail, "/2000, relators ", Length(W), ", time ", Runtime(), "ms\n");
  if PClassPGroup(G) < k then Print("TERMINATED: group has p-class ", PClassPGroup(G), "\n"); break; fi;
od;
QUIT;
