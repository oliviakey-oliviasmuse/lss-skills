# Six Sigma check-in

**Python 3.11 or newer is required before you download this skill.** The calculator does not run without it.

This repository holds the check that has to pass before a count is reported as Six Sigma.

The calculator is `checking-six-sigma/scripts/sigma_check.py`. The skill that tells an agent to use it, and nothing else, is `checking-six-sigma/SKILL.md`.

A result is pushed forward only when the recorded span is at least seven days and the count is at most 3.4 defects per million, which is 6.0 sigma on the shifted scale. Control-chart limits at three standard deviations are not that result.

## Check it

```
python checking-six-sigma/scripts/sigma_check.py --self-test
python -m pytest checking-six-sigma/scripts/test_sigma_check.py -q
```

The self-test prints sigma 6.0 and defects per million 3.4. The unshifted figure, 4.5, is printed beside it so a dropped shift is visible.

## Every 30 days

GitHub runs `.github/workflows/thirty-day-sigma-check.yml` at 14:00 UTC on the 1st of each month and opens an issue with the result. The workflow can also be run by hand.

## License

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The procedure and the calculator are original. The CSSC manual and other certification texts are not included.
