// Certificate checker for Theorem 3 of the note.
// Start: Q(i) = ceil(i/2) for i <= L, L even; then Q(n) = Q(n-Q(n-1)) + Q(n-Q(n-2)).
// Usage: gcc -O2 -o certify certify.c && ./certify K L0 L1 [step=2]
//   checks every L in [L0, L1) (even) through level K.
// For each L it tries 7 cuts c0 in [L/2, L] and takes the first periods p_0=2, p_1, ..., p_K such that conditions (A)-(D) hold:
//  (A) 2 p_{k-1} | p_k ; (B) D has period p_k on a stretch [s_k, e_k] around c_k = 2^k c0, s_k > L for k >= 1 ;
//  (C) c_k - s_k >= p_k + 1, e_k >= c_k ; (D) reads of n in (c_k, c_{k+1}] lie in [s_{k-1}, e_k], and reads of
//  n in (c_k - p_k, c_k] lie in [s_{k-1}, e_{k-1}]. Stretches are cut to (c_{k-1}, c_{k+1}].
// FAIL means no certificate was found, not that none exists. Memory: 4 L1 2^(K+1) bytes.
// Prints per L: ok/FAIL, c0, M(L) = least M with 4 | M and p_k | 2^(k-1) M, and max |D| per segment.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int64_t I;
static int32_t *q;
static inline I D(I i) { return 2 * (I)q[i] - i; }
static int try(I L, int K, I c0, I *p, I *mx, I N, int *why) {
  I s[40], e[40];
  p[0] = 2; s[0] = 1;
  for (I i = L + 1; ; i++) if (D(i) != D(i - 2)) { e[0] = i - 1; break; }
  if (c0 > L || 2 * c0 < L) return 0;
  if (e[0] > 2 * c0) e[0] = 2 * c0;
  for (int k = 1; k <= K; k++) {
    I c = c0 << k, lim = 2 * c, low = k > 1 ? c / 2 : L; int found = 0;  // stretch stays inside (c_{k-1}, c_{k+1}] and past L
    if (low < L) low = L;
    for (I pp = 2 * p[k-1]; c - 2 * pp > L && !found; pp += 2 * p[k-1]) {
      I i = c - pp;                       // D(i) == D(i+pp) going down
      while (i > low && D(i) == D(i + pp)) i--;
      if (i == c - pp) continue;
      I ss = i + 1, j = c - pp + 1;
      while (j + pp <= lim && D(j) == D(j + pp)) j++;
      I ee = j + pp - 1;
      if (c - ss < pp + 1 || ee < c) continue;
      int ok = 1;
      for (I n = c - pp + 1; n <= c && ok; n++) {
        I a = n - q[n-1], b = n - q[n-2];
        if (a < s[k-1] || b < s[k-1] || a > e[k-1] || b > e[k-1]) ok = 0;
      }
      if (!ok) continue;
      p[k] = pp; s[k] = ss; e[k] = ee; found = 1;
    }
    if (!found) { *why = k; return 0; }
  }
  for (int k = 0; k <= K; k++) {
    I lo = c0 << k, hi = lo * 2; mx[k] = 0;
    for (I n = (k ? lo : L) + 1; n <= hi; n++) {
      I a = n - q[n-1], b = n - q[n-2], left = k ? s[k-1] : 1, d = llabs(D(n));
      if (a < left || b < left || a > e[k] || b > e[k]) { *why = 100 + k; return 0; }
      if (d > mx[k]) mx[k] = d;
    }
  }
  return 1;
}
int main(int c, char **v) {
  if (c < 4) return 2;
  int K = atoi(v[1]); I L0 = atoll(v[2]), L1 = atoll(v[3]), st = c > 4 ? atoll(v[4]) : 2;
  if (K < 1 || K > 30 || L0 < 2 || L0 % 2 || st < 2 || st % 2 || L1 <= L0 || L1 > (1ll << 30) >> (K + 1)) {
    fprintf(stderr, "need 1 <= K <= 30, even L0 >= 2, even step, L0 < L1, L1 * 2^(K+1) <= 2^30\n"); return 2; }
  I N = L1 << (K + 1); q = malloc((N + 1) * 4); if (!q) return 2;
  int bad = 0;
  for (I L = L0; L < L1; L += st) {
    for (I i = 1; i <= L; i++) q[i] = (i + 1) / 2;
    for (I n = L + 1; n <= L << (K + 1); n++) {
      if (q[n-1] >= n || q[n-2] >= n) { printf("L=%ld DIES at %ld\n", L, n); return 1; }
      q[n] = q[n - q[n-1]] + q[n - q[n-2]];
    }
    I p[40], mx[40]; int ok = 0, why = 0, w1 = 0; I c0 = 0;
    static const double fr[] = {.98, .95, .9, .85, .8, .75, .7};
    for (int f = 0; f < 7 && !ok; f++) { c0 = (I)(L * fr[f]); ok = try(L, K, c0, p, mx, N, &why); if (!ok && why > w1) w1 = why; }
    if (!ok) { printf("L=%ld FAIL at level %d\n", L, w1); bad++; continue; }
    I M = 4;
    for (int k = 1; k <= K; k++) {           // M = lcm of 4 and p_k / gcd(p_k, 2^(k-1))
      I r = p[k]; for (int j = 1; j < k && r % 2 == 0; j++) r /= 2;
      I x = M, y = r; while (y) { I z = x % y; x = y; y = z; }
      M = M / x * r;
    }
    printf("L=%ld ok c0=%ld M=%ld p:", L, c0, M);
    for (int k = 1; k <= K; k++) printf(" %ld", p[k]);
    printf(" max:"); for (int k = 0; k <= K; k++) printf(" %ld", mx[k]);
    puts("");
  }
  printf("K=%d, L in [%ld, %ld) step %ld: %d failures\n", K, L0, L1, st, bad);
  return bad != 0;
}
