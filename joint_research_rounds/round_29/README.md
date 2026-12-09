# Goldbach Round 29

Date: 2026-12-08, Asia/Shanghai. **Strong Goldbach has not been proved.**

Read `Goldbach_Round29_20261208.md` first. It states the new local proofs, original-source interfaces, unresolved arithmetic inputs, and stopping/reopening conditions for all five routes. The route manuscripts contain complete local arguments.

- `conductor_round29.md`: exact rational-zero closed-walk counting for the original inverse-prime kernel; nonzero-rational phase sum remains open.
- `route1/spectral_round29.md`: complete unit-group centering, common marginal sequences, and original-row threshold replacement; full hard-masked source remains open.
- `route2/ratios_round29.md`: localized positive moments, bidirectional edge-measure comparison, and rare-layer deletion; original signed fiber energy remains open.
- `route3/p7_round29.md`: the single-divisor criterion and original-prime parameter compression; original fine-window prime supply remains open.
- `route3/quaternion_round29.md`: nonconstant factor-graph duals, exact finite LP, and the limits of currently supplied marginal inputs.
- `review_root_round29.md` and route review files: proof review coverage and scope.
- `source_cards_round29.md` and `openai_refresh_round29.json`: primary-source versions, correction checks and actual admission.
- `ledger_round29.json`: inherited and new proof-dependency nodes, frozen budget, explicit open gates and source hashes.
- `verification_round29.json`: isolated finite diagnostics and source-binding checks.
- `manifest_round29.json`: every other package file's size and SHA256.
- `prior_round28/`: all 248 byte-frozen files from Round 28, including its earlier dependencies.

## Reproduction

From this directory, run:

```bash
python verify_manifest.py
python reproduce_round29.py
```

The second command copies the package to a temporary directory and runs the seven current finite diagnostic scripts there. It compares regenerated JSON certificates byte for byte and checks the separate repeated-pole arithmetic example. It does not modify the packaged certificates or frozen prior inputs. A new verification report may be written with `--output /absolute/path/outside-this-package.json`.

No Lean kernel run occurred in this round. A Python PASS records finite algebra, arithmetic examples, exact replay and source integrity; it is not an unconditional Goldbach certificate. The R25 original-source price is counted exactly once. Round 29 adds no payment to the remaining conductor error budget.
