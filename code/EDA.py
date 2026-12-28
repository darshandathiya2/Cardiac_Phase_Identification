import os
import nibabel as nib
import numpy as np
from pathlib import Path

CAMUS_ROOT = "/home/ubuntu/workspace/database_nifti"

all_labels = set()

patients = sorted([p for p in Path(CAMUS_ROOT).iterdir() if p.is_dir()])

for patient in patients:

    for gt_name in [
        f"{patient.name}_2CH_half_sequence_gt.nii.gz",
        f"{patient.name}_4CH_half_sequence_gt.nii.gz"
    ]:

        gt_path = patient / gt_name

        if gt_path.exists():

            mask = nib.load(str(gt_path)).get_fdata()

            labels = np.unique(mask).astype(int)

            print(f"{gt_name}: {labels}")

            all_labels.update(labels.tolist())

print("\n==============================")
print("Unique labels in entire dataset:")
print(sorted(all_labels))
print("==============================")