// Second, independent verifier (C++17). usage: verify FILE
#include <bitset>
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
using B = std::bitset<768>;
static B adj[2][768];
static bool clique(int c, B cand, int need) {
  if (need <= 0) return true;
  for (int v = 0; v < 768 && (int)cand.count() >= need; ++v)
    if (cand[v]) { cand.reset(v); if (clique(c, cand & adj[c][v], need - 1)) return true; }
  return false;
}
int main(int argc, char** argv) {
  if (argc != 2) return 2;
  std::ifstream in(argv[1]); std::string s; in >> s;
  int n = (int)((std::sqrt(8.0 * s.size() + 1) + 1) / 2), N = n + 3;
  if (s.empty() || (size_t)n * (n - 1) / 2 != s.size() || N >= 768) return 2;
  size_t k = 0;
  for (int i = 4; i <= N; ++i)
    for (int j = i + 1; j <= N; ++j) {
      if (s[k] != '0' && s[k] != '1') return 2;
      int c = s[k++] - '0'; adj[c][i].set(j); adj[c][j].set(i);
    }
  for (int a = 4; a <= N; ++a) {
    B above; for (int v = a + 1; v <= N; ++v) above.set(v);
    for (int c = 0; c < 2; ++c)
      if (clique(c, adj[c][a] & above, a - 1)) { std::cout << "BAD at " << a << "\n"; return 1; }
  }
  std::cout << argv[1] << ": GOOD on {4.." << N << "}\n";
}
