# About these files

These are the outputs of `brain_tumour_missing_mri.ipynb`, run once from top to bottom with the settings in the notebook (100 scans, 10 epochs, seed 42).

This run was made **on a CPU, not on the Colab T4 GPU**. The only cells changed were the two that connect Google Drive and download the data: they pointed at local folders instead. A run on the Colab GPU will give similar but not identical numbers, because GPU and CPU calculations differ slightly.

`report.md` was written by the notebook itself. A copy is at the top of the repository (`../report.md`), with only the picture links changed to point into this folder. `all_results.png` puts the charts, table and worst cases in one picture; `make_combined_figure.py` makes it from the files here. The two model files (`baseline.pt`, `dropout.pt`) are not included here.
