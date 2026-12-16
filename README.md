# Six Sigma check-in

**Python 3.11 or newer is required before you download this skill.** The calculator does not run without it.

This repository holds the check that has to pass before a count is reported as Six Sigma.

The calculator is `checking-six-sigma/scripts/sigma_check.py`. The skill that tells an agent to use it, and nothing else, is `checking-six-sigma/SKILL.md`.

A result is pushed forward only when the recorded span is at least seven days and the count is at most 3.4 defects per million, which is 6.0 sigma on the shifted scale. Control-chart limits at three standard deviations are not that result.

## Check it

```
python checking-six-sigma/scripts/sigma_check.py --self-test
python -m pip install -r requirements.txt
python -m pytest checking-six-sigma/scripts/test_sigma_check.py -q
```

The self-test prints sigma 6.0 and defects per million 3.4. The unshifted figure, 4.5, is printed beside it so a dropped shift is visible. The calculator does not import pytest. Pytest is the test module, listed in `requirements.txt`, and it is installed before the tests run.

## Every 30 days

On the 1st of each month at 14:00 UTC, GitHub runs `.github/workflows/thirty-day-sigma-check.yml`. You can also start that run by hand.

The run does three things, in this order:

1. Installs Python 3.12.
2. Installs pytest from `requirements.txt`.
3. Runs `python -m pytest checking-six-sigma/scripts/test_sigma_check.py -q`.

It then opens an issue titled with the test result. The calculator is working when the self-test prints sigma 6.0, 3.4 defects per million, and an unshifted figure of 4.5. Close the issue after you have looked at the run.

## License

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The procedure and the calculator are original. The CSSC manual and other certification texts are not included.
