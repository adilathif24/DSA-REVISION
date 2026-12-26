# Primes, Factors, GCD and LCM

**Status:** Not started — roadmap topic

- **Prime:** Integer greater than 1 with exactly two positive factors.
- **Composite:** Integer greater than 1 with more than two positive factors.
- **GCD:** Greatest positive divisor shared by two integers.
- **LCM:** Smallest positive common multiple.

Facts: 1 is neither prime nor composite; 2 is the only even prime. For positive a,b: GCD(a,b) × LCM(a,b) = a × b.

### Euclidean algorithm
Repeatedly replace (a,b) with (b, a % b) until b becomes zero. Remaining a is the GCD.

### Practice
1. Check if N is prime.
2. Print primes up to N.
3. Find GCD and LCM.
4. Count prime factors.
5. Implement Sieve of Eratosthenes.