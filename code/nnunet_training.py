import os
import subprocess

# ==========================================================
# nnU-Net Paths
# ==========================================================

os.environ["nnUNet_raw"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"
os.environ["nnUNet_preprocessed"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_preprocessed"
os.environ["nnUNet_results"] = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_results"

# ==========================================================
# Runtime settings
# ==========================================================

os.environ["nnUNet_compile"] = "0"

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"


# NCCL (single GPU)
os.environ["NCCL_P2P_DISABLE"] = "1"
os.environ["NCCL_IB_DISABLE"] = "1"

# CUDA
os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"

# Python
os.environ["PYTHONUNBUFFERED"] = "1"
# Optional: avoid tokenizer parallelism warnings
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import torch

torch.set_num_threads(1)
torch.set_num_interop_threads(1)
# ==========================================================
# Configuration
# ==========================================================

DATASETS = [7]

FOLDS = [4] #for 5-fold CV

CONFIGURATION = "3d_fullres"

TRAINER = "nnUNetTrainer_100epochs"

# ==========================================================

for dataset in DATASETS:

    for fold in FOLDS:

        print("=" * 70)
        print(f"Training Dataset {dataset} | Fold {fold}")
        print("=" * 70)

        try:

            subprocess.run(
                [
                    "nnUNetv2_train",
                    str(dataset),
                    CONFIGURATION,
                    str(fold),
                    "-tr",
                    TRAINER
                ],
                check=True,
                env=os.environ.copy()
            )

            print(f"✓ Dataset {dataset} Fold {fold} completed.\n")

        except subprocess.CalledProcessError as e:

            print(f"✗ Dataset {dataset} Fold {fold} failed.")
            print(e)
            break

print("=" * 70)
print("Training Finished.")
print("=" * 70)