# The search of univ.g, run with the nq package (much faster than ANUPQ through GAP), for any prime and seed.
# Set P17, SEED, KMAX17 and OUT17 before reading this file, e.g.
#   gap -q -c 'P17:=5; SEED:=2; KMAX17:=20; OUT17:="relators_p5_s2.g";' univ_nq.g < /dev/null
#   U = < a, b, c | a^p, b^p, [a,b], g^p for every g outside T >,  T = normal closure of c.
# Class by class: add relators w^p for sampled words w = a^i b^j (product of conjugates of c), (i,j) != (0,0),
# until none of 4000 sampled words fails; then a uniform check on random group elements.
# Stops when the nilpotent quotient stops growing. The words are saved to OUT17 after every round.
LoadPackage("nq");
p := P17;
Reset(GlobalMersenneTwister, SEED);
Reset(GlobalRandomSource, SEED);
F := FreeGroup("a","b","c");
a := F.1;; b := F.2;; c := F.3;;
conj := [];
for i in [0..p-1] do for j in [0..p-1] do Add(conj, c^(a^i*b^j)); od; od;
RandomTWord := function()
  local w, m;
  w := One(F);
  for m in [1..Random([1..25])] do w := w * Random(conj)^Random([1..p-1]); od;
  return w;
end;
LG := function(s) if s = infinity then return "infinite"; fi; return LogInt(s, p); end;
W := [];
prevsize := 0;
for k in [1..KMAX17] do
  round := 0;
  repeat
    round := round + 1;
    rels := Concatenation([a^p, b^p, Comm(a,b)], List(W, w -> w^p));
    Q := F / rels;
    # nq's own steps, without building a GAP homomorphism object (that step ran out of memory)
    nqrec := NqCallANU_NQ(rec(group := Q, class := k));
    coll := NqInitFromTheLeftCollector(nqrec);
    H := NqPcpGroupByCollector(coll, nqrec);
    ims := List(nqrec.Images, w -> NqPcpElementByWord(coll, w));
    if Length(ims) <> 3 then Error("images"); fi;
    bad := [];
    tries := 0;
    while tries < 4000 and Length(bad) < 40 do
      tries := tries + 1;
      i := Random([0..p-1]);; j := Random([0..p-1]);;
      if i = 0 and j = 0 then i := 1; fi;
      w := a^i * b^j * RandomTWord();
      if not IsOne(MappedWord(w, [a,b,c], ims)^p) then Add(bad, w); fi;
    od;
    Append(W, bad);
    PrintTo(OUT17, "Wstr := ", List(W, String), ";\n");
    Print("class ", k, " round ", round, ": log_p|H| = ", LG(Size(H)),
          ", new relators ", Length(bad), ", total ", Length(W), ", time ", Runtime(), "ms\n");
  until Length(bad) = 0;
  ufail := 0;; tfail := 0;;
  for tries in [1..1000] do
    t := One(H);
    for m in [1..Random([1..6])] do t := t * (ims[3]^Random(H))^Random([1..p-1]); od;
    if not IsOne(t^p) then tfail := tfail + 1; fi;
    i := Random([0..p-1]);; j := Random([0..p-1]);;
    if i = 0 and j = 0 then j := 1; fi;
    if not IsOne((ims[1]^i*ims[2]^j*t)^p) then ufail := ufail + 1; fi;
  od;
  Print("CLASS ", k, " DONE: log_p|H| = ", LG(Size(H)), ", order of c = ", Order(ims[3]),
        ", uniform check: outside-T failures ", ufail, "/1000, elements of T of order > p: ", tfail,
        "/1000, relators ", Length(W), ", time ", Runtime(), "ms\n");
  if Size(H) = prevsize then
    Print("TERMINATED: nilpotent quotient stable from class ", k - 1, ", order p^", LG(Size(H)),
          ", order of c = ", Order(ims[3]), "\n");
    break;
  fi;
  prevsize := Size(H);
od;
QUIT;
