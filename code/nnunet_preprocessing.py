import os
import subprocess

# ==========================================================
# nnU-Net Paths
# ==========================================================

os.environ["nnUNet_raw"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"
os.environ["nnUNet_preprocessed"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_preprocessed"
os.environ["nnUNet_results"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_results"

os.makedirs(os.environ["nnUNet_preprocessed"], exist_ok=True)
os.makedirs(os.environ["nnUNet_results"], exist_ok=True)

# ==========================================================
# Dataset ID
# ==========================================================

DATASET = 7

print("=" * 70)
print(f"Preprocessing Dataset {DATASET}")
print("=" * 70)

try:

    subprocess.run(
        [
            "nnUNetv2_plan_and_preprocess",
            "-d", str(DATASET),
            "--verify_dataset_integrity"
        ],
        check=True,
        env=os.environ.copy()
    )

    print(f"✓ Dataset {DATASET} preprocessing completed.\n")

except subprocess.CalledProcessError as e:

    print(f"✗ Dataset {DATASET} preprocessing failed.")
    print(e)

print("=" * 70)
print("Done.")
print("=" * 70)