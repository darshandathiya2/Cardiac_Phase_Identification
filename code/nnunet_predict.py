import os
import subprocess

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

# ==========================================================
# nnU-Net Paths
# ==========================================================

os.environ["nnUNet_raw"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"
os.environ["nnUNet_preprocessed"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_preprocessed"
os.environ["nnUNet_results"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_results"


# ==========================================================
# Configuration
# ==========================================================

NNUNET_RAW = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"
NNUNET_RESULTS = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_results"

DATASETS = {
    7: "Dataset007_CAMUS_SEQUENCE",
}

CONFIGURATION = "3d_fullres"

FOLDS = ["0", "1", "2", "3", "4"]

# ==========================================================

for dataset_id, dataset_name in DATASETS.items():

    imagesTs = os.path.join(
        NNUNET_RAW,
        dataset_name,
        "imagesTs"
    )

    output_folder = os.path.join(
        NNUNET_RESULTS,
        dataset_name,
        "Predictions"
    )

    os.makedirs(output_folder, exist_ok=True)

    print("=" * 70)
    print(f"Predicting Dataset {dataset_id}")
    print("=" * 70)

    try:

        subprocess.run(
            [
                "nnUNetv2_predict",
                "-i", imagesTs,
                "-o", output_folder,
                "-d", str(dataset_id),
                "-c", CONFIGURATION,
                "-tr", "nnUNetTrainer_100epochs",
                "-f",
                *FOLDS,
                "--save_probabilities"
            ],
            check=True,
            env=os.environ.copy()
        )

        print(f"✓ Dataset {dataset_id} prediction completed.\n")

    except subprocess.CalledProcessError as e:

        print(f"✗ Dataset {dataset_id} prediction failed.")
        print(e)
        break

print("=" * 70)
print("Prediction Finished.")
print("=" * 70)