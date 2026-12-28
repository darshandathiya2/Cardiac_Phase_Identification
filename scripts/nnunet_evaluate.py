import os
import subprocess

# ==========================================================
# nnU-Net Paths
# ==========================================================

os.environ["nnUNet_raw"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"
os.environ["nnUNet_preprocessed"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_preprocessed"
os.environ["nnUNet_results"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_results"

NNUNET_RAW = os.environ["nnUNet_raw"]
NNUNET_PREPROCESSED = os.environ["nnUNet_preprocessed"]
NNUNET_RESULTS = os.environ["nnUNet_results"]

# ==========================================================
# Datasets
# ==========================================================

DATASETS = {
    7: "Dataset007_CAMUS_SEQUENCE",
}

# ==========================================================

for dataset_id, dataset_name in DATASETS.items():

    labels = os.path.join(
        NNUNET_RAW,
        dataset_name,
        "labelsTs"
    )

    predictions = os.path.join(
        NNUNET_RESULTS,
        dataset_name,
        "Predictions"
    )

    dataset_json = os.path.join(
        NNUNET_RAW,
        dataset_name,
        "dataset.json"
    )

    plans_file = os.path.join(
        NNUNET_PREPROCESSED,
        dataset_name,
        "nnUNetPlans.json"
    )

    print("=" * 70)
    print(f"Evaluating Dataset {dataset_id}")
    print("=" * 70)

    # Check required files
    if not os.path.exists(labels):
        print(f"❌ labelsTs not found:\n{labels}\n")
        continue

    if not os.path.exists(predictions):
        print(f"❌ Predictions folder not found:\n{predictions}\n")
        continue

    if not os.path.exists(dataset_json):
        print(f"❌ dataset.json not found:\n{dataset_json}\n")
        continue

    if not os.path.exists(plans_file):
        print(f"❌ Plans file not found:\n{plans_file}\n")
        continue

    try:

        subprocess.run(
            [
                "nnUNetv2_evaluate_folder",
                labels,
                predictions,
                "-djfile",
                dataset_json,
                "-pfile",
                plans_file
            ],
            check=True,
            env=os.environ.copy()
        )

        print(f"✓ Dataset {dataset_id} evaluation completed.\n")

    except subprocess.CalledProcessError as e:

        print(f"✗ Dataset {dataset_id} evaluation failed.")
        print(e)
        break

print("=" * 70)
print("All evaluations completed.")
print("=" * 70)