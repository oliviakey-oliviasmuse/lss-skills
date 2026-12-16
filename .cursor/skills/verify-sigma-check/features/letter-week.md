# Letter week

Letter week is the recorded count that must fail. 150,000 letters, 750 defects, seven days, one opportunity per letter.

## Sub-features

- `letter-score` reports about 4.08 sigma and 5,000 DPMO.
- `letter-fail` does not push the result forward.

## How to get to it (user POV)

- Score a seven-day mail log after the self-test has passed.

## Driving it with sigma_check.py

Preconditions:

- `python checking-six-sigma/scripts/sigma_check.py --self-test` exited 0 in this run.

- **Score the week.** Run `python checking-six-sigma/scripts/sigma_check.py --units 150000 --opportunities-per-unit 1 --defects 750 --span-days 7 --source "mail log" --start 2026-12-01 --end 2026-12-07`. Exit code `1`. Stdout contains `"dpmo": 5000`, `"yield_percent": 99.5`, `"pushed_forward": false`, and a sigma beginning `4.07`.
- **Proof.** Save stdout, stderr, and the exit code to `artifacts/letter-week/`.

## Gotchas

- Sigma near 2.58 means the 1.5 shift was omitted. That fails this drive.
- Exit code 0 on this count is a failed drive.
