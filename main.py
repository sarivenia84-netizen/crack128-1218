# Deterministic integer factorization for make.fun; Python stdlib only.
from math import isqrt, gcd


def prime(n):
    if n < 4:
        return n > 1
    if not n & 1:
        return False
    d = n - 1
    s = 0
    while not d & 1:
        s += 1
        d >>= 1
    bases = (2, 3) if n < 1373653 else (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    G = gcd
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = G(q, n)
                k += 128
            r += r
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = G(x - ys, n)
                if g > 1:
                    break
        if g != n:
            return g
        c += 1


def factor(n):
    a = []
    for p in primes:
        if p * p > n:
            a.append(n)
            return a
        if n % p == 0:
            a.append(p)
            n //= p
            while n % p == 0:
                a.append(p)
                n //= p
            if n == 1:
                return a
    stack = [n]
    while stack:
        n = stack.pop()
        r = isqrt(n)
        if r * r == n:
            stack.append(r)
            stack.append(r)
            continue
        for k in (3, 5):
            r = 1 << ((n.bit_length() + k - 1) // k)
            while True:
                t = ((k - 1) * r + n // r ** (k - 1)) // k
                if t >= r:
                    break
                r = t
            if r ** k == n:
                stack.extend([r] * k)
                break
        else:
            if prime(n):
                a.append(n)
            else:
                r = rho(n)
                stack.append(r)
                stack.append(n // r)
    a.sort()
    return a


sieve = bytearray(1000)
primes = []
for i in range(2, 1000):
    if not sieve[i]:
        primes.append(i)
        if i < 32:
            sieve[i * i:1000:i] = b'\1' * ((999 - i * i) // i + 1)

name = __import__('os').listdir('/input')[0]
values = open('/input/' + name).read().split()
out = []
memo = {}
for text in values[1:]:
    n = int(text)
    line = memo.get(n)
    if line is None:
        line = ' '.join(map(str, factor(n)))
        memo[n] = line
    out.append(line)
open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(out) + '\n')
