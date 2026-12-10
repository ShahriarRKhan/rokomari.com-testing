# Source and environment difference analysis

| Area | Historical evidence | Run 1 / Run 2 | Evidence | Possible impact |
|---|---|---|---|---|
| Test selection | Five browser-test JSON records survive; full collected count unknown | Same seven tests in both JUnit reports | HIST-002; CURR-001; CURR-002 | Historical aggregate comparison is incomplete |
| Test inputs | SRCH-10 term `zzzz-no-such-rokomari-book-xyz-2026` | Both fresh runs use `qzxvNoSuchRokomariBook_84721` | HIST-002; current feature file; CURR-003 | Query-specific UI output cannot be compared as identical input |
| OS / Python | Windows 11; Python 3.14.8 | Windows 11; Python 3.14.8 | HIST-001; current environment JSON | No recorded difference |
| Base URL / headless | `https://www.rokomari.com`; headless true | Same | Environment JSON | No recorded difference |
| Dependencies | Run-time dependency versions absent | Requirements pin pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1, Playwright 1.57.0; installed versions measured during audit | requirements file; audit metadata | Historical installed versions cannot be confirmed |
| Browser version | Not recorded | Not recorded in run artifacts | Environment metadata | Browser-level differences cannot be ruled out |
| Source revision | Historical revision unavailable | Run-time commit not recorded; workspace HEAD at audit: `3ac6048cbe204f43807076dfaaa17ae052ad43cf` | Git inspection during audit | Do not attribute behavioral differences to source changes |
| Working-tree status | Not recorded | Existing staged documentation renames were present at inspection; no test-source edits in this task | Git status | Exact run-time status cannot be reconstructed |
| External response | Survey endpoint 503 in all five retained historical browser JSONs | Captured in 5/5 and 4/5 browser metadata records respectively | HIST-002; CURR-003 | Correlation only; no direct causality shown |

**Historical source revision unavailable — code-level comparison is limited.** The current checkout cannot establish which source revision generated the Dec. 6 artifacts.
