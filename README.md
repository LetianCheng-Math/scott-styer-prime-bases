# A conditional proof of the prime-base Scott–Styer conjecture

[Read the paper](prime-bases.pdf) · [LaTeX source](prime-bases.tex)

For distinct primes $a<b$ and $c$ different from both, the prime-base conjecture asks whether $a^x+b^y=c^z$ has at most one solution in positive integers outside six known triples. The paper addresses [Conjecture 1.1 of Le, Scott and Styer](https://doi.org/10.3336/gm.59.2.03).

The argument uses a bound on the base of a perfect power. For an odd integer $P>1$ and positive integers $n,Y,Q,Z$ with $Z\ge 2$, the proposed bound is

$$4^n+P^Y=Q^Z\quad\Longrightarrow\quad Q<P^2.$$

**Status.** This working draft assumes the dihedral height estimates specified in Section 2. It also uses [Voutier’s explicit irrationality estimate](https://doi.org/10.5802/jtnb.586). The general Scott–Styer conjecture for coprime bases is outside the scope of the paper.

## Reproduce the finite checks

Run `python check.py` with Python 3.9 or later. The script uses only the standard library. It checks the numerical inequalities, the 13 listed equalities, 440 pairs of exponents and 40,126 integer roots.

For a second enumeration, install SymPy and run `python replay.py`. This version was tested with SymPy 1.14.0.

The finite search extends the bound to small bases. The deduction of the prime-base conjecture uses only the large-base argument. The scripts do not verify the external height estimates.
