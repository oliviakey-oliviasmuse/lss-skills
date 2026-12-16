---
name: verify-sigma-check
description: Python 3.11 or newer must be installed before downloading this skill. Use when checking that the Six Sigma calculator still accepts only a 6.0 result, from the command line, before or after a change to checking-six-sigma.
---

# Verify the Six Sigma calculator

The surface is the command line. There is no server. Each drive is one process. Two drives can run at the same time because the calculator writes nothing except stdout.

## Launch

From the repo root, Python 3.11 or newer is the runtime. There is nothing to start and no port. A drive is:

```
python checking-six-sigma/scripts/sigma_check.py --self-test
```

Ready means that command exits 0 and stdout contains `"sigma": 6.0` and `"dpmo": 3.4`.

## Doctor

Run the same command. Worth driving means exit code 0, `"unshifted_sigma": 4.5`, and `"pushed_forward": true`. Exit 2, or a sigma of 4.5 in the `sigma` field, means stop.

## Drive

The harness is the calculator itself. Recipes are in `features/`. Run a recipe from the repo root. Capture stdout, stderr, and the exit code.

## Evidence

Write proof under `.cursor/skills/verify-sigma-check/artifacts/<feature>/`. Save `stdout.txt`, `stderr.txt`, and `exit-code.txt` for the command you ran. The proof is the command plus that output, not a retelling of it.

## Cleanup

Nothing stays running. Do not delete `artifacts/`.

## Helpers

The calculator is `checking-six-sigma/scripts/sigma_check.py`. Invoke it as shown in each feature file.
