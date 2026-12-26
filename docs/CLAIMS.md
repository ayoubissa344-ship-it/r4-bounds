# Claims and evidence
| Claim | Evidence | Machine-checked? |
|---|---|---|
| R(4) ≥ 45 | data/certificates/good_4_44.txt | yes, two verifiers (`make verify`) |
| R(4) ≤ 278 | Mills 1985 (proof omitted there) | no, cited |
| R(4) ≤ 461 (weaker, not new as a bound) | proof in paper | arithmetic only (`make bounds`) |
| R(1)=6, R(2)=8, R(3)=13 | Erdős–Mills 1981 | reproduced by SAT (`make test`) |
| R(1;3)=6, R(2;3)=8, R(3;3)=11 | backtracking | yes (`make small`) |

Not established: priority of R(4) ≥ 45 (literature review incomplete); the exact value of R(4).
The weaker upper bound uses Shearer (1983), R(3,3)=6 and R(3,4)=9.
