# Dataset and processing

The original product source is P. Aggarwal, [Fashion Product Images Dataset](https://doi.org/10.34740/KAGGLE/DS/139630). Obtain the source separately for the full filtering step. These are inputs for inference and evaluation. There is no SDXL training step here.

| Notebook | Input | Output |
|---|---|---|
| 01_filter_dataset | data/raw/styles.csv and data/raw/images/ | runs/filtered/ by article type |
| 02_extract_texture | examples/original/ and examples/mask/ | runs/crops/ |
| 03_prepare_dataset | runs/crops/ and examples/mask/ | runs/renamed/ and runs/texture/ |
| 04_resize_images | examples/output/ | runs/resized/ |

Step 01 is optional. For a new dataset supply matching segmentation masks before step 02. Keep the same relative path and stem, including spaces, with a JPG product and PNG mask. The final recorded extraction cell uses the largest interior rectangle, a random 256-pixel crop and a Canny filter with thresholds 100 and 200. A crop may be rejected. Successful samples are tracked in `runs/processed_files.txt`. Use a fresh run directory to resample.

[Reconstruction pairs](../examples/samples.csv) use the original image as the reference. [Transfer pairs](../examples/transfer/pairs.csv) change the requested material and are for visual inspection. The original filename spelling `red-frabic.jpg` is preserved for traceability.
