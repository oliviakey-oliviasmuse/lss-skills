# Six Sigma calculator verification map

Read this index, then drive one feature file. The calculator is a one-shot command. There is no shared process.

## Baseline preconditions

- Repo root is the working directory.
- `python --version` is 3.11 or newer.
- Doctor passes: `python checking-six-sigma/scripts/sigma_check.py --self-test` exits 0 and prints `"sigma": 6.0`.

## Driving conventions

- Run the command in the feature file exactly.
- Save stdout, stderr, and the exit code under `artifacts/<feature>/`.
- A second command is a second drive, not a substitute for the first.

## Proof and skip reporting

- Proof is the command, the exit code, and stdout.
- An unmet precondition is a failed drive. Name the command and the missing piece.
- Do not mark a skipped feature as verified by another feature.

## Features

- [Fixed case](./fixed-case.md) is the self-test. It must report 6.0 sigma and 3.4 DPMO.
- [Letter week](./letter-week.md) is 750 defects in 150,000 letters over seven days. It must fail at about 4.08 sigma.
- [Zero defects](./zero-defects.md) is 0 defects in 500 units over five days. It must send no sigma.
