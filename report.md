# Brain tumour segmentation when one MRI type is missing

*Written automatically by the notebook from its own results. For learning only, not for diagnosis.*

## Question

How well does a simple 2D U-Net find brain tumours when one of the four MRI types (FLAIR, T1, T1 with contrast, T2) is missing?
And does it help to hide one random type during training?

## Data

- Medical Segmentation Decathlon, Task01 BrainTumour (BraTS 2016 and 2017 data, CC-BY-SA 4.0).
- 100 of the 484 scans, picked at random with seed 42.
- Split by scan: 70 train, 15 validation, 15 test. The same split was used for both models.
- Each slice was shrunk from 240 × 240 to 120 × 120. Each MRI type was scaled to mean 0 and spread 1 inside the brain.
- The target is the whole tumour (labels 1, 2 and 3 joined), not its separate parts.

## Method

1. **Baseline:** a small 2D U-Net trained for 10 epochs on all four types (Adam, learning rate 0.001, batch size 16, loss BCE + (1 − Dice)).
2. **Test with a missing type:** each type in turn was set to zero in every test slice. After scaling, zero is the average brain value, so this replaces the type with a flat "average" image.
3. **Random hiding model:** the same network and settings, but in each training batch about 50% of the slices had one random type set to zero.
   Hiding inputs during training is a **known technique** (often called modality dropout, for example ModDrop and HeMIS). It is not a new idea. We only test a very simple version here.
4. **Score:** Dice for each whole test scan (all slices together), then the mean and standard deviation (sd) over the 15 test scans. The model after the last epoch was used; the validation scans were only used to watch training.
5. **Comparison:** for each condition we counted how many test scans got better or worse, and ran a Wilcoxon signed-rank test. We call a change "about the same" if the mean moved by less than 0.02 Dice or p ≥ 0.05. This rule is our own simple choice.

## Results

### Mean test Dice (15 test scans)

| Missing type | Baseline mean | Baseline sd | Random hiding mean | Random hiding sd |
| --- | --- | --- | --- | --- |
| none | 0.869 | 0.081 | 0.869 | 0.084 |
| FLAIR | 0.391 | 0.270 | 0.762 | 0.200 |
| T1 | 0.832 | 0.097 | 0.860 | 0.079 |
| T1gd | 0.860 | 0.088 | 0.859 | 0.087 |
| T2 | 0.864 | 0.077 | 0.876 | 0.079 |

### Random hiding compared with the baseline, scan by scan

| Missing type | Mean change (hiding − baseline) | Scans better | Scans worse | Wilcoxon p |
| --- | --- | --- | --- | --- |
| none | 0.000 | 8 | 7 | 1.000 |
| FLAIR | 0.371 | 14 | 1 | < 0.001 |
| T1 | 0.028 | 11 | 4 | 0.008 |
| T1gd | -0.001 | 5 | 10 | 0.524 |
| T2 | 0.012 | 11 | 4 | 0.018 |

![Bar chart](results/dice_bar_chart.png)

### What the numbers say

- With all four types, the baseline scored 0.869 and the random hiding model scored 0.869 (about the same by our rule).
- For the baseline, the Dice fell the most when **FLAIR** was missing (from 0.869 to 0.391) and the least when **T2** was missing (to 0.864).
- Training with random hiding gave a clearly higher Dice when FLAIR or T1 was missing (by our rule).
- Verdict per missing type: FLAIR: better, T1: better, T1gd: about the same, T2: about the same.

## What failed, and why it might have

The three worst test scans of each model (lowest score of each scan over the five conditions):

- Baseline: BRATS_078.nii.gz, missing FLAIR, Dice 0.000 (same model, same scan, all types: 0.686)
- Baseline: BRATS_346.nii.gz, missing FLAIR, Dice 0.084 (same model, same scan, all types: 0.826)
- Baseline: BRATS_213.nii.gz, missing FLAIR, Dice 0.106 (same model, same scan, all types: 0.807)
- Random hiding: BRATS_213.nii.gz, missing FLAIR, Dice 0.287 (same model, same scan, all types: 0.837)
- Random hiding: BRATS_078.nii.gz, missing FLAIR, Dice 0.374 (same model, same scan, all types: 0.659)
- Random hiding: BRATS_329.nii.gz, missing FLAIR, Dice 0.544 (same model, same scan, all types: 0.779)

![Worst cases](results/worst_cases.png)

The biggest weakness of the baseline is a missing **FLAIR** (mean Dice fell by 0.477).
With random hiding, the weakest condition was a missing **FLAIR** (mean Dice 0.762, compared with 0.869 with all types).

**Guess, not tested:** FLAIR shows the swelling around the tumour very brightly, and the 'whole tumour' label includes that swelling, so the model may rely on FLAIR the most.

**Guess, not tested:** the baseline never saw an input with a type set to zero during training, so a zeroed type is an input unlike anything it learned from.

**Guess, not tested:** a scan that also scores low with all types (see the numbers in brackets above) may be hard for other reasons, for example a small or faint tumour, and not only because of the missing type.

## Limits

- Only 15 test scans, so one hard scan can move a mean a lot.
- Each model was trained once, with one seed. A second run could give somewhat different numbers. We did not measure this.
- We used the model after the last epoch. The validation Dice (all types) still moved between epochs: in the last 3 epochs it was 0.848, 0.856, 0.864 for the baseline and 0.851, 0.764, 0.860 for random hiding. A different stopping epoch could change the results.
- Setting a type to zero is a stand-in for a missing scan. Real missing data, or a bad-quality scan, may behave differently.
- We only tested one missing type at a time, one hiding chance (0.5), and 10 epochs.
- Half-size 2D slices, whole tumour only, and a small U-Net. Results may differ for full-size 3D models or for the tumour sub-regions.
- Five comparisons were made at once, so one small p-value can appear by chance.
- The data were already cleaned by the dataset makers (skull removed, the four types lined up). Hospital data may not be.

## Next steps

- Repeat both trainings with 3 to 5 different seeds and report the spread.
- Try other hiding chances (for example 0.25 and 0.75) and hiding two types at once.
- Test more scans, using more of the 484.
- Compare with other ways to handle a missing type, for example filling it in from the other types.
- Score the tumour parts (core, enhancing tumour) separately.
