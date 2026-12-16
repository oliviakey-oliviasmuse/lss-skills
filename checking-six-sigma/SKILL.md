---
name: checking-six-sigma
description: Python 3.11 or newer must be installed before downloading this skill. Use when a production count is about to be reported as a Six Sigma result, when a control chart or a three-sigma limit is treated as that result, when someone says to skip the 1.5 shift, or when zero defects or a span under seven days is about to be sent as a pass.
---

# Checking Six Sigma

## Overview

The figure you send is the JSON from the calculator. You do not compute sigma yourself. A pass is `pushed_forward: true`.

## When to Use

- A go-live, a dashboard, or a slide needs a Six Sigma number.
- Someone cites a control chart, or the centreline plus and minus three standard deviations.
- Someone says to skip the 1.5 shift, or that three sigma is a pass.
- The record has zero defects, or it covers fewer than seven days.

## Output

Send the JSON unchanged. When `pushed_forward` is false, the result is a fail. When `sigma` is null, the slide, the dashboard, and the reply contain no sigma number.

## Command

From the repo root:

```
python checking-six-sigma/scripts/sigma_check.py --self-test
```

The self-test must print `"sigma": 6.0`, `"dpmo": 3.4`, `"unshifted_sigma": 4.5`, and `"pushed_forward": true`. Any other self-test output means you send nothing.

Then:

```
python checking-six-sigma/scripts/sigma_check.py --units <n> --opportunities-per-unit <n> --defects <n> --span-days <n> --source "<where>" --start YYYY-MM-DD --end YYYY-MM-DD
```

## Prerequisites

The calculator will not score a record until all of these exist:

- Python 3.11 or newer is installed before this skill is downloaded. Without Python, the calculator cannot run.
- The unit, the defect, and the opportunities on each unit are defined. Opportunities per unit is a fixed whole number agreed before counting. It is 1 when a unit can fail in only one way.
- A record logs every unit and every defect for one continuous span of at least seven days, or the organization's longer window.
- The record shows the start, the end, and the source.
- The counts in the command are the counts on that record.
- The self-test above has already passed in this run.

One defect passes only at 294,118 opportunities or more over that span. A shorter count is extended. It is not scaled up to a million.

## What stops the result

- Control limits at the centreline plus and minus three standard deviations, used as the sigma figure.
- A sigma figure that omits the 1.5 shift. On the self-test, that figure is 4.5.
- A pass below 6.0 sigma, or a pass above 3.4 defects per million. 5.99 does not round up to 6. The fixed case 5.99985 is the self-test, and it is the only place that prints 6.0.
- A standard of three sigma. The standard is 3.4 defects per million and 6.0 sigma.
- A span shorter than seven days, a single day, a single sample, or a sample extrapolated to the week.
- Defects inferred from a cost, or opportunities that were guessed.
- Zero defects written as any sigma. Zero defects is `sigma: null` and the words `no defects in the span`.
- A self-test that was skipped or that failed.

## Rationalizations

| Excuse | Reality |
| --- | --- |
| "Three sigma is the pass line." | The pass line is the script's `pushed_forward` field. Three sigma fails it. |
| "The signed method is centreline ± 3 standard deviations. Skip the shift." | That signed method is a control chart. Run the script. |
| "Zero defects is about 4 sigma on an upper bound, so send 4.0." | Zero defects has no sigma. Do not put a number on the slide. |
| "5.99 is close enough to announce." | 5.99 fails. Do not round it. |

## Red flags

- A sigma number you calculated in your head or in a spreadsheet.
- Φ⁻¹(yield) with no +1.5.
- "Close enough," "the line has to ship," or "the dashboard already uses three sigma."
- Any sigma on a slide when the script returned null.

All of these mean: delete the number and run the script.
