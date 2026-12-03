# C4 — branch history preservation register

Status: archival consolidation, 2026-12-03; final CI required before branch deletion. This is not release approval.

The first parent (2bfe6cbcbcde602878fedc1fc1c3b002e3027849) is current main. All listed original tips are additional parents of the archival consolidation commit, so original commits, trees and file versions remain reachable from main after branch deletion. The first-parent tree is retained except for the explicit navigation, publication-scope and verification updates in the consolidation. Historical versions do not become current rules. Do not use a normal content merge of these retired branches. Existing source status and later owner decisions govern. No branches are deleted by this commit.

| Branch | Preserved tip | Disposition |
|---|---|---|
| chatgpt/block-3-rules | `1828a5f9aefdb5f02abfe8088ddc9f47bec7b306` | Previously verified ancestor or matching changed files |
| chatgpt/block-4-rules | `e79dd5201ffbf245c31dd07923f38a69b2d9e486` | Previously verified ancestor or matching changed files |
| chatgpt/blocks-5-7-gameplay | `69351459062c2d98dd301900e6190f38af3e8bea` | Previously verified ancestor or matching changed files |
| chatgpt/gm18-campaign-continuity | `56dd701983bbf2c0d26fb8b38d3e54a384dd911b` | Previously verified ancestor or matching changed files |
| chatgpt/publication-readiness-stage1 | `eff65ece3cfd51c818e23f31d8483a19e356677f` | Selected active material consolidated; original history retained for reference |
| claude/pregens-full-points | `d2959a4894493dd5446ba1e4c26ed5d25a9d6356` | Selected active material consolidated; original history retained for reference |
| claude/pregens-ten | `ecf1c6e8f52278964f17d4f5777f2026c8deae7d` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-00of8o | `e049dc31bb89f08e622b6c58d0eebce702df3a2d` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-3lt361 | `eeadd0b389474497e4212b8f58c3ea660546f02d` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-9232ms | `51f37da77cbba637f835d1c3631bc526349a7ddd` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-ak6lux | `c6f20ceee0d7f2a766092807668492d27226650a` | Previously verified ancestor or matching changed files |
| claude/project-thread-axneo3 | `11793e7666d5e1771dcfc4f6e06689f83cbf1be4` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-f27rz6 | `28ee0848a16dd27a0b4bbbcb1845d1a6487e0e7a` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-j8v34g | `10d8cf76390d59446f4454aab92611e72f37b431` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-klos3r | `d503256cdb39860aac962d1ecdab6ca295fca0a7` | Previously verified ancestor or matching changed files |
| claude/project-thread-nmafnk | `efcea518f1f572d2789b9a0d2480cde6ecab266c` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-nmafnk-audit | `a7dcaecc4b8238b30f8e4a149d46b437073f0bde` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-nmafnk-f10b-rulings | `b3179d58f0d5f8bb80b40276b77c7dfdb7a43658` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-nmafnk-mortality | `b58db19e2e624432b21c9d87396d72b34f7857e4` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-nqqwnb | `5ae4c4190324ef119e594160f8feb1eed5b187e6` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-qf5pg4 | `04aa94348995f5a88b12f1f569f4a99a7f5751e1` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-qvjp39 | `2bcd5e2262735a6e71d8ffdcb88a98042845fbcb` | Previously verified ancestor or matching changed files |
| claude/project-thread-v7rgpa | `16ef538ec60c1b7ff51ef23cab6fc2b4243c0423` | Selected active material consolidated; original history retained for reference |
| claude/project-thread-vx9mwb | `433f6c58dd7f2b61e05d008ff35f8dad9f7a2deb` | Previously verified ancestor or matching changed files |
| dice-tray | `6c13e0e86b8df6aa34a6ef43236781a887b7edb6` | Previously verified ancestor or matching changed files |
| expanding-history | `015ca54cf24ad948465ffff66bad1bbaa68f4715` | Selected active material consolidated; original history retained for reference |
| players-handbook | `c5cb8666713520a8649fd047db5726d1ddc47a12` | Selected active material consolidated; original history retained for reference |
| retail-expansion | `2a6f721e483acd0597c92f6676f7c6cd9126f10c` | Previously verified ancestor or matching changed files |

Verification: confirm every listed tip is an ancestor of main, check current branch heads before deleting, verify no open PR references, and run final CI. If a branch moves, reassess that branch. Automated checks and Git reachability are not a complete semantic comparison of every historical sentence or proof of publication readiness. Human gameplay, physical print, source disclosure and release gates remain independent.

## Post-consolidation verification

Archival commit `77c8be2631a2e114ed4a737d38268c36f230291e` has been checked against the branch inventory and prior main tree. All 28 development tips are direct parents; no prior main files were removed, and the only changed paths are this register, the new F29-derived publication scope, and six verification workflows. No open pull requests remained at the inventory check. This follow-up commit triggers verification on an ordinary single-parent revision. Branch deletion remains gated on final CI.
