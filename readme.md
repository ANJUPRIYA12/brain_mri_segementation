# Brain Tumour Segmentation with U-Net

A beginner project that trains a 2D U-Net in PyTorch to find brain tumours in MRI scans.
This is for learning only. It is not for diagnosis.

## Dataset

[Medical Segmentation Decathlon](http://medicaldecathlon.com/), Task01 BrainTumour (BraTS data, CC-BY-SA 4.0).
The download is about 7.6 GB and is not included in this repository.

Each scan has four MRI types: FLAIR, T1, T1 with contrast, and T2.

## How it works

1. Load 40 scans: 28 for training, 6 for validation, 6 for testing.
2. Shrink each slice to half size and normalise each MRI type.
3. Train a small U-Net for 10 epochs with BCE + Dice loss.
4. Score the test scans with the Dice score and draw the predictions.

The model finds the whole tumour. It does not separate the tumour parts.

## How to run

1. Upload `brain_tumor_simple.ipynb` to [Google Colab](https://colab.research.google.com).
2. Choose Runtime > Change runtime type > T4 GPU.
3. Run the cells from top to bottom and allow access to Google Drive.

## Results

| Metric | Value |
| --- | --- |
| Average test Dice (6 scans) | _add your cell 26 result_ |

A Dice score of 1 is a perfect match. Six test scans are too few to draw strong conclusions.

## Experiment: what if one MRI type is missing?

`brain_tumour_missing_mri.ipynb` extends the notebook above. It uses 100 scans (70 train, 15 validation, 15 test) and:

1. trains a baseline U-Net on all four MRI types,
2. tests it with each type set to zero, one at a time,
3. trains a second U-Net that sees one random type hidden in about half of its training slices, and tests it the same way,
4. makes a table, a bar chart and pictures of the worst cases,
5. saves models and results to Google Drive after each step, and writes `report.md`.

Hiding inputs during training is a known technique (modality dropout), not a new idea.

The results of one run (on a CPU, not the Colab GPU) are in `results_cpu_run/`. See `results_cpu_run/report.md`.

## Next steps

- Train on more scans.
- Use full-size images.
- Predict the separate tumour regions.
