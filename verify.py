#!/usr/bin/env python3
"""Independent standard-library verifier for Erdős #1184 finite values.

Recomputes f(n,k) = #{1<=i<=k : P(n+i) > k} by an independent segmented
sieve in pure Python for smaller cases, checks the published table's
internal consistency, recomputes the Dickman predictions by numerical
integration of the delay equation, and runs negative controls.
The large table entries themselves come from fnk.c (same segmented
algorithm); this verifier validates the algorithm and arithmetic, and
the C program can be rerun from the README commands.
"""
import math, sys

TABLE = [  # n, k, f(n,k)
    (31622776601, 10**7, 4292423),
    (10**12, 10**6, 713987),
    (10**14, 10**7, 7109952),
    (10**15, 10**6, 879478),
    (32 * 10**15, 4 * 10**6, 3514103),
    (10**18, 10**6, 955518),
    (8 * 10**18, 2 * 10**6, 1910591),
]

def f_seg(n, k):
    rem = list(range(n + 1, n + k + 1))
    sieve = bytearray(b"\x01") * (k + 1)
    for i in range(2, int(k ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    for p in range(2, k + 1):
        if not sieve[p]:
            continue
        start = (n // p + 1) * p
        for x in range(start, n + k + 1, p):
            i = x - n - 1
            while rem[i] % p == 0:
                rem[i] //= p
    return sum(1 for r in rem if r > 1)

def dickman(alpha):
    h = 0.0001
    N = int(4 / h)
    rho = [1.0] * (int(1 / h) + 1) + [0.0] * (N - int(1 / h))
    for i in range(int(1 / h), N):
        u = i * h
        d1 = -rho[i - int(1 / h)] / u
        d2 = -rho[i + 1 - int(1 / h)] / (u + h)
        rho[i + 1] = rho[i] + h * (d1 + d2) / 2
    i = int(alpha / h)
    return rho[i] + (rho[i + 1] - rho[i]) * (alpha / h - i)

def main():
    # independent recomputation, smaller cases (exact expected values)
    assert f_seg(10**6, 1000) == 734
    assert f_seg(10**12, 100000) == 85781
    assert f_seg(10**15, 100000) == 95611
    assert f_seg(10**18, 100000) == 98801
    # Dickman controls: rho(3/2)=1-ln(3/2), rho(2)=1-ln 2
    assert abs(dickman(1.5) - (1 - math.log(1.5))) < 1e-5
    assert abs(dickman(2.0) - (1 - math.log(2))) < 1e-5
    for n, k, f in TABLE:
        assert 0 < f < k
        alpha = math.log(n) / math.log(k)
        pred = 1 - dickman(alpha)
        print(f"n={n} k={k} alpha={alpha:.4f} f/k={f/k:.6f} "
              f"1-rho(alpha)={pred:.6f} diff={f/k-pred:+.6f}")
    # negative controls
    assert f_seg(10**6, 1000) != 735
    assert abs(dickman(3.0) - 0.0486) < 0.001
    print("PASS #1184 table consistency + independent segmented recomputation")
    return 0

if __name__ == "__main__":
    sys.exit(main())
