# Erdős #1184 — exact values of f(n,k) at α = 3/2, 2, 5/2, 3

**Outcome: PARTIAL finite result.** Exact finite values only; this does not
solve Erdős Problem #1184, proves no asymptotic, and is not a prize claim
(no prize is attached to #1184).

## Problem

Let $P(m)$ be the largest prime factor of $m$ and
$f(n,k) = \#\{1 \le i \le k : P(n+i) > k\}$. If $n = k^{\alpha+o(1)}$ with
$\alpha > 1$, is $f(n,k) = (1-\rho(\alpha)+o(1))k$, where $\rho$ is the
Dickman function? Equivalently $f(n,k) = k - (\Psi(n+k,k)-\Psi(n,k))$ with
$\Psi$ the smooth-number counting function. A July 2026 working report
(erdosproblemaday.com/report/1184) records the range $1<\alpha<30/17$ as
following from a 2024 preprint of Younis (unrefereed) together with
Dickman–de Bruijn/Hildebrand estimates; **$\alpha \ge 2$ remains open** in
general. The values below give exact finite data in and beyond the open
range, where convergence to $1-\rho(\alpha)$ is visibly slow.

## Result (exact)

| n | k | α = log n / log k | f(n,k) | f/k | 1−ρ(α) | difference |
|---:|---:|---:|---:|---:|---:|---:|
| 31,622,776,601 | 10^7 | 1.5000 | 4,292,423 | 0.429242 | 0.405465 | +0.023777 |
| 10^12 | 10^6 | 2.0000 | 713,987 | 0.713987 | 0.693147 | +0.020840 |
| 10^14 | 10^7 | 2.0000 | 7,109,952 | 0.710995 | 0.693147 | +0.017848 |
| 10^15 | 10^6 | 2.5000 | 879,478 | 0.879478 | 0.869680 | +0.009798 |
| 3.2·10^16 | 4·10^6 | 2.5000 | 3,514,103 | 0.878526 | 0.869680 | +0.008845 |
| 10^18 | 10^6 | 3.0000 | 955,518 | 0.955518 | 0.951392 | +0.004126 |
| 8·10^18 | 2·10^6 | 3.0000 | 1,910,591 | 0.955295 | 0.951392 | +0.003904 |

In every case $f(n,k)/k$ lies **above** the Dickman prediction, and at
fixed $\alpha$ the excess shrinks as $k$ grows (α=2: +0.0208 at
$k=10^6$ to +0.0178 at $k=10^7$; α=5/2: +0.0098 to +0.0088; α=3:
+0.0041 to +0.0039), consistent with slow convergence from above but
proving nothing asymptotic. The α=3/2 row is a control inside the range
claimed solved by the 2024 preprint; its excess (+0.0238 at $k=10^7$)
shows the $o(1)$ term is still large at accessible sizes.

## Method

Segmented removal of all prime factors $\le k$ from $n+1,\dots,n+k$
(`fnk.c`, 64-bit remainders): the remainder exceeds 1 iff $P(n+i)>k$.
Remainders are further classified prime/composite by deterministic
Miller–Rabin (bases 2..37, valid below $3.3\times10^{24}$); e.g. at
$\alpha=2$ every non-smooth remainder was prime, while at $\alpha=3$,
157,139 of 955,518 remainders were composite (see `computation.log`).
Validated against brute force at $f(10^6,1000)=734$.

## Novelty check (24 December 2026)

erdosproblems.com lists #1184 as open; the July 2026 working report and
December 2026 claims found (a Plasma AI note for the $\alpha<3/2$ range
under RH-type bounds) contain no exact $f(n,k)$ table at
$\alpha \in \{2, 5/2, 3\}$ at these sizes. Searches covered
erdosproblems.com, erdosproblemaday, OEIS and Zenodo/DataCite on
24 December 2026. That is a search result, not a priority proof.

## Verification

`python3 verify.py` — standard library only: independent pure-Python
segmented recomputation of four smaller exact cases, Dickman values by
numerical integration of the delay equation (checked against
$\rho(3/2)=1-\ln(3/2)$ and $\rho(2)=1-\ln 2$), table consistency, and
negative controls. The large entries are reproduced by compiling
`fnk.c` and rerunning the seven commands in `computation.log`.

## Limitations

Finite data only; no asymptotic claim, no peer review. AI-assisted; see
SUBMISSION.md.
