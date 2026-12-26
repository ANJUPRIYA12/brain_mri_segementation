# Brain Tumour Segmentation with U-Net

A beginner project that trains a 2D U-Net in PyTorch to find brain tumours in MRI scans,
and then tests what happens when one MRI type is missing.
This is for learning only. It is not for diagnosis.

## Files

| File | What it is |
| --- | --- |
| `brain_tumour_segementation.ipynb` | The simple U-Net: 40 scans, all four MRI types. |
| `brain_tumour_missing_mri.ipynb` | The experiment: what happens when one MRI type is missing? |
| `report.md` | The experiment's report, written by the notebook from its own numbers. |
| `results/` | Tables, charts and pictures from one full run of the experiment. |
| `results/all_results.png` | All charts, the results table and the worst cases in one picture. |
| `requirements.txt` | The Python libraries needed for a run outside Colab. |

## Dataset

[Medical Segmentation Decathlon](http://medicaldecathlon.com/), Task01 BrainTumour (BraTS data, CC-BY-SA 4.0).
The download is about 7.6 GB and is not included in this repository.

Each scan has four MRI types: FLAIR, T1, T1 with contrast (T1gd), and T2.

## Part 1: the simple U-Net

`brain_tumour_segementation.ipynb`

1. Load 40 scans: 28 for training, 6 for validation, 6 for testing.
2. Shrink each slice to half size and normalise each MRI type.
3. Train a small U-Net for 10 epochs with BCE + Dice loss.
4. Score the test scans with the Dice score and draw the predictions.

The model finds the whole tumour. It does not separate the tumour parts.

| Metric | Value |
| --- | --- |
| Average test Dice (6 scans) | 0.767 |

A Dice score of 1 is a perfect match. Six test scans are too few to draw strong conclusions.

## Part 2: what if one MRI type is missing?

`brain_tumour_missing_mri.ipynb`

**Question:** how well does the U-Net find tumours when one MRI type is missing?

1. Use 100 scans, split by scan: 70 train, 15 validation, 15 test. Both models use the same split.
2. Train a **baseline** U-Net on all four MRI types.
3. Test it with each type set to zero, one at a time.
4. Train a second U-Net with **random hiding**: one random type is set to zero in about half of the training slices. Test it the same way.
5. Compare both models in a table and a bar chart, and draw the worst cases.
6. Save models and results to Google Drive after every step, and write `report.md`.

Hiding inputs during training is a known technique (often called *modality dropout*), not a new idea.

### Results (one run, 15 test scans)

Mean test Dice:

| Missing type | Baseline | Random hiding | Scans better / worse | Wilcoxon p |
| --- | --- | --- | --- | --- |
| none | 0.869 | 0.869 | 8 / 7 | 1.000 |
| FLAIR | 0.391 | 0.762 | 14 / 1 | < 0.001 |
| T1 | 0.832 | 0.860 | 11 / 4 | 0.008 |
| T1gd | 0.860 | 0.859 | 5 / 10 | 0.524 |
| T2 | 0.864 | 0.876 | 11 / 4 | 0.018 |

![All results](results/all_results.png)

**What this shows**

- **Missing FLAIR is the big problem.** The baseline fell from 0.869 to 0.391. On one scan it found nothing (Dice 0.000).
- **The other types matter much less.** Without T1, T1gd or T2, the baseline fell by 0.037 or less.
- **Random hiding helped most where it was needed.** Without FLAIR it scored 0.762 instead of 0.391, better on 14 of 15 scans. It also scored a little higher without T1 (+0.028).
- **It cost nothing with all four types.** Both models scored 0.869.
- **It did not fully solve the problem.** Missing FLAIR is still its weakest case (0.762 against 0.869).
- In the worst-case pictures, the baseline without FLAIR outlined the fluid spaces in the middle of the brain on one scan (BRATS_213) instead of the tumour. Why it did this is a guess, not tested.

**Limits:** only 15 test scans, one training run with one seed, and the model from the last epoch.
"Missing" means set to zero, which is not the same as a truly missing or bad scan.
The full report, with all limits and next steps, is in [`report.md`](report.md).

**This run was made on a CPU, not the Colab GPU** (only the Drive and download cells were pointed at local folders).
A run on Colab will give similar but not identical numbers. See `results/ABOUT.md`.

## How to run

1. Upload a notebook to [Google Colab](https://colab.research.google.com).
2. Choose Runtime > Change runtime type > T4 GPU.
3. Run the cells from top to bottom and allow access to Google Drive.

The missing-type notebook saves everything to `MyDrive/brain-mri/missing-types`.
If Colab disconnects, run all cells again: finished steps are loaded from Drive.

To run outside Colab, install the libraries with `pip install -r requirements.txt`,
and change the Google Drive and download cells to use local folders.

## Next steps

- Repeat both trainings with several seeds and report the spread.
- Try other hiding chances, and hiding two types at once.
- Train and test on more of the 484 scans.
- Use full-size images, or a 3D model.
- Predict the separate tumour regions.
