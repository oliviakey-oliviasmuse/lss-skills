# Fixed case

The fixed case proves the calculator still adds the 1.5 shift and still treats 3.4 defects per million as 6.0 sigma.

## Sub-features

- `self-test-pass` exits 0 and reports sigma 6.0.
- `shift-present` reports the unshifted figure as 4.5, separate from sigma.

## How to get to it (user POV)

- Run the self-test from the repo root before scoring any record.

## Driving it with sigma_check.py

Preconditions:

- Working directory is the repo root.
- Doctor has not already failed in this run.

- **Run the self-test.** Run `python checking-six-sigma/scripts/sigma_check.py --self-test`. Exit code `0`. Stdout contains `"sigma": 6.0`, `"dpmo": 3.4`, `"unshifted_sigma": 4.5`, and `"pushed_forward": true`.
- **Proof.** Save stdout, stderr, and the exit code to `artifacts/fixed-case/`.

## Gotchas

- A sigma of 4.5 in the `sigma` field means the shift was dropped. That is a failed drive even if the exit code is 0.
- `unshifted_sigma` is the control value. It is not the result to announce.
