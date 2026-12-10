# Adversarial review log

Two stages (after the reproduction, after the model), each reviewed in several rounds by an
external reasoning model instructed to act as a hostile referee. It saw the full method, numbers
and code excerpts but not the repository. Every objection is answered with a fix, a computation,
or an evidenced rebuttal. Claims by the reviewer that it "ran" something are marked UNVERIFIED
until our own run matches. Raw prompts and replies: `review/in-*.txt`, `review/out-*.md`.

## Stage 1, round 0: internal hostile review (before the external rounds)

A separate reviewer with read access to the repository and the raw data, but not to the author's
reasoning, was asked to find errors ranked by impact.

| # | Objection | Severity | Response | Status |
|---|---|---|---|---|
| 0.1 | The free-text UUID regex looked for uppercase `GPU-` in lower-cased text, so it could never match; 3 L20D UUIDs that appear only in `nvidia-smi` output of five 2026-10-21 validation runs were missed, and 2 re-sightings of known boards were lost. | MATERIAL | Confirmed by grep. Added an `nvidia-smi` row parser and a case-insensitive fallback. Census 87 → 90; installed floor 11 servers / 88 → 12 / 96; the five runs became capture occasions. | FIXED |
| 0.2 | One benchmark folder is not one independent capture: each holds 2–4 separate scheduler jobs; the 20 Nsight runs were one batch (16 launched within 15 s, overlapping); boards are re-issued within minutes. Batching biases Chao upward, quick reuse downward. The README's "Chao1 under-, never over-, estimates" was false under negative dependence. | MATERIAL | Removed the claim. Added four dependence variants (each batch merged into one draw-without-replacement occasion): Chao2 293–402. The headline now gives the central value plus this range. | FIXED |
| 0.3 | Data are presence/absence per run, so the incidence form Chao2 applies, not Chao1. | MINOR | Switched to bias-corrected Chao2 with its variance and log-normal interval. | FIXED |
| 0.4 | The Chapman two-source estimate assumes one closed pool, but the two pipelines use partly different sub-pools on different dates, which inflates it. | MINOR | Kept as a labelled upper-side scenario, excluded from the central range. | FIXED |
| 0.5 | `schema_discussion/` holds a byte-identical copy of one benchmark folder, counted as a 21st Nsight capture; the post's "20 profile captures" is a match. | MINOR | Per-run counts now use only `kernel_wiki/`. Reproduction check 8 is now MATCH (20 folders). Nsight record count 211 → 201. | FIXED |
| 0.6 | README overclaims: "each UUID maps to exactly one PCI bus" (only 38 have one); "records from 2026-10-29" (data span 10-21 to 10-29); GB200 UUIDs from an issue that reports the true model name, not a disguised one; the H200 source count was wrong. | MINOR | Reworded; GB200 true-name UUIDs excluded from the class table; H200 sources now computed (6 posts, 3 repositories). | FIXED |
| 0.7 | Floors: logic valid, but n = 90 gives ≥ 12 servers / 96. | – | Applied with 0.1. | FIXED |

