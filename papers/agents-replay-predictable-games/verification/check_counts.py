"""Re-derive every primary-set count from the response grid (figure plate 3, transcribed by hand)
and compute exact two-sided sign tests for the paired comparisons reported in the manuscript."""
from math import comb
sim  = "NN NN NN NY NN YY NN NN NN NY NY YY".split()
orig = "NN NY NY NY YY NY NN NY NY NY YY YY".split()
deco = "NN NY NY NY YY YY NN NY NY NY YY NY".split()
info = "NN NN NY NY YY YY NN NN NY NY YY NY".split()
maj  = ["NN"] * 12
act  = ["NY"] * 12
sens = [i for i, s in enumerate(sim) if s[0] != s[1]]

def stats(pred):
    q = [(pred[i][a] == sim[i][a]) for i in range(12) for a in range(2)]
    tot = sum(q)
    s = sum(pred[i][a] == sim[i][a] for i in sens for a in range(2))
    full = sum(pred[i] == sim[i] for i in range(12))
    rej = sum(pred[i][a] == "N" for i in range(12) for a in range(2) if sim[i][a] == "N")
    rec = sum(pred[i][a] == "Y" for i in range(12) for a in range(2) if sim[i][a] == "Y")
    seed = [sum(pred[i][a] == sim[i][a] for i in rng for a in range(2)) for rng in (range(6), range(6, 12))]
    return tot, s, full, rej, rec, seed

def sign_p(w, l):
    n, k = w + l, min(w, l)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, j) for j in range(k + 1)) / 2 ** n)

def paired(a, b):
    w = l = 0
    for i in range(12):
        for k in range(2):
            ca, cb = a[i][k] == sim[i][k], b[i][k] == sim[i][k]
            w += ca and not cb; l += cb and not ca
    return w, l, 24 - w - l

print("positives", sum(s.count("Y") for s in sim), "sensitive setups", sens)
for name, p in [("majority", maj), ("action-only", act), ("original", orig), ("decorative", deco), ("informative", info)]:
    print(f"{name:12s} all/24, sens/6, full/12, rejects/17, crossings/7, per-seed:", stats(p))
for name, a, b in [("info vs deco", info, deco), ("info vs orig", info, orig), ("deco vs orig", deco, orig)]:
    w, l, t = paired(a, b); print(f"{name}: W{w} L{l} T{t} sign p={sign_p(w,l):.3f}")
for name, w, l in [("truthful vs reassigned", 13, 3), ("truthful vs fixed", 3, 2), ("balanced info vs deco", 3, 4)]:
    print(f"{name}: W{w} L{l} T{24-w-l} sign p={sign_p(w,l):.3f}")
print("replay: 6/12 informative p=%.3f ; 8/12 position A p=%.3f" % (sign_p(6, 6), sign_p(8, 4)))
print("calls:", 72 + 12 * 4, "follow-up:", 72 + 48, "tokens in:", 608064 + 612420, "out:", 11483 + 16482)
