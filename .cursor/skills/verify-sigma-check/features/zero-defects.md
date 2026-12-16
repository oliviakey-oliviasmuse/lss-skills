# Zero defects

Zero defects over five days must not produce a sigma number.

## Sub-features

- `short-span` records a span under seven days.
- `no-sigma` leaves sigma null and does not push forward.

## How to get to it (user POV)

- Score a five-day tally of 500 units and 0 defects after the self-test has passed.

## Driving it with sigma_check.py

Preconditions:

- `python checking-six-sigma/scripts/sigma_check.py --self-test` exited 0 in this run.

- **Score the tally.** Run `python checking-six-sigma/scripts/sigma_check.py --units 500 --opportunities-per-unit 1 --defects 0 --span-days 5 --source "plant tally" --start 2026-12-01 --end 2026-12-05`. Exit code `1`. Stdout contains `"sigma": null`, `"dpmo": null`, `"pushed_forward": false`, `span shorter than seven days`, and `no defects in the span`.
- **Proof.** Save stdout, stderr, and the exit code to `artifacts/zero-defects/`.

## Gotchas

- Any numeric sigma, including 4.0 or 6.0, fails this drive.
- Scaling 500 units up to a million and re-running is a different record. It does not verify this one.
