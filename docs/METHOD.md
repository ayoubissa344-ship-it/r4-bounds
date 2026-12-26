# Certificates and search
Format: one line of 0/1 (0 = green, 1 = red) over pairs (i,j), 4 ≤ i < j ≤ N, lexicographic.

Search: weighted min-conflicts. Find a bad set, flip its least-flipped non-tabu pair.
Tabu tenure 7, noise 0.02, weights halved every 200000 flips.

| step | seed | flips |
|---|---|---|
| 42 → 43 | 11 | 14408512 |
| 43 → 44 | 22 | 55341151 |

good_4_42.txt is a starting input; the seeds that led to it were not recorded.
Exact replay assumes the same C++ standard library behaviour (tested with GCC/libstdc++).
