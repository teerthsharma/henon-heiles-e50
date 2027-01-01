# Hénon–Heiles positive entropy at E = 1/50 (independent long-chain proof)

This package is a mathematical review candidate for OpenPhysics-Bench / Physics Commons Problem 30, not an official checker-format submission. The construction uses 4,993 distinct centre rows, two long flights totalling 9,986 genuine first returns, reflected equations and zero-time chart splices. At exact E=1/50, the claimed lower bound for the Poincare first-return map is h_top > 2654/2001327 per return (natural logarithm); the proof also supplies the extremely small local tolerance |E-1/50| <= 10^-180. It claims neither a macroscopic energy interval nor the least energy admitting chaos. The 200-h-set one-return constraint is not satisfied. There is no official checker verdict, milestone, score, or public acceptance. The author seeks independent mathematical review.

## Contents and independent evidence

- e50-draft.pdf and e50-draft.tex: canonical eight-page reviewed manuscript and source, preserved byte-for-byte. The manuscript's private-archive wording reflects its author-review version; this accompanying package supplies the intended reproducibility materials.
- code/centres50/: original exact centre inputs only.
- code/validated.py, bridge.py, variational.py, inspect_runs.py, one_arc.py, markers.py: original author verifier and arithmetic/diagnostic code.
- code/fast_centres.cpp, multiple.py, probe.cpp, return.hpp: original optional discovery code; no nonvalidated discovery result is used as proof.
- code/bridge50.json and second50.json: original two-route interval report summaries. These reports do not constitute an independently rerun full second route by themselves.
- code/full-cache.json, full-report.json, full-replay.log: independently regenerated full first-route interval output and strict geometry report.
- code/targeted-variation.json, targeted-variation.log: independently replayed selected second-route checks; not a full independent second route.
- code/independent_full.py and targeted_variation.py: audited original replay orchestration. Their portable counterparts add main guards and strict field checks; syntax was verified, full replay not rerun through the portable wrappers.
- code/E50.md and code/README.md are historical author notes with two links to a private project removed. Some optional relative links refer to files outside this package. The complete 70-test suite mentioned there is not included in this focused core package.
- SHA256SUMS: hashes of this review candidate's files. The centre inputs, verifier source, numerical reports and reviewed manuscript retain their original hashes.

No gated benchmark task files, official checker, other contributors' certificates, private repository links, credentials, raw private AI trajectory, or user contact details are included. The cited public benchmark and prior result are external scientific references, not supplied code or data.

## Reproduction

Use Python 3.11/3.12 and python-flint 0.8.0 (fresh independent full run used CPython 3.12.16 / FLINT 3.3.1). From code/ in a clean working copy, install requirements-core.txt and run with assertions enabled:

    python -B bridge.py centres50 --denominator 50 --jobs 4 --save-enclosures first-cache.json --report first.json
    python -B variational.py centres50 --denominator 50 --jobs 4 --save second-cache.json --report second-run.json
    python -B inspect_runs.py centres50 first-cache.json second-cache.json --denominator 50

A full run takes substantial CPU time. These are reproducibility commands; nothing is run automatically. Cache comparisons alone do not certify the ODE integrations. To replicate the independent checkpointed audit, use independent_full.py in a clean POSIX working copy without prior chunk/cache files; copy the newly generated first-route cache to full-cache.json if running targeted_variation.py. Do not use Python -O. Optional full-tree tests require additional packages not needed by the core replay.

Canonical centre SHA-256:
- neg.json: 2f29348a15a6ab4ce41562bd063682345fcbcea5f71f0df5d743172e63c742ad
- pos.json: f5adb51a3d265f35c46e74fb9edc847893c537451f156ba075f0aa158f3b15a8
- independent full-report.json: c3af7ae7c1b16f53100fcfa882448ddecb33adbdd923d25e8c95cc4bdf12808c

## Credit and scope

Teerth Sharma formulated the research direction and mathematical constraints, drawing connections to his earlier topology research and observation tools. AI-assisted tools helped develop, computationally test, and formalize those connections. Codex/Astra assisted exploratory search, proof construction, verifier implementation and original replays; ChatGPT/Dot assisted independent computation, proof audit, literature review and drafting. No AI system is an author. The original Hénon-Heiles system and covering relations are credited in the manuscript, as is the external OpenPhysics problem and prior community record.

This is an independent draft/review package; no peer review or acceptance is claimed. Publication and licensing by the author require approval of this exact release and relevant contributor terms.
