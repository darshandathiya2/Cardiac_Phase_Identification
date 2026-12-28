import os
import json
import shutil
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

CAMUS_ROOT = "/home/ubuntu/workspace/database_nifti"
NNUNET_RAW = "/home/ubuntu/workspace/CAMUS_Project/nnUNetV2/nnUNet_raw"

TRAIN_FILE = "/home/ubuntu/workspace/database_split/subgroup_training.txt"
VAL_FILE   = "/home/ubuntu/workspace/database_split/subgroup_validation.txt"
TEST_FILE  = "/home/ubuntu/workspace/database_split/subgroup_testing.txt"

# ==========================================================

DATASET_NAME = "Dataset007_CAMUS_SEQUENCE"

VIEWS = {
    "2CH": (
        "_2CH_half_sequence.nii.gz",
        "_2CH_half_sequence_gt.nii.gz"
    ),
    "4CH": (
        "_4CH_half_sequence.nii.gz",
        "_4CH_half_sequence_gt.nii.gz"
    )
}


def read_split(file):
    with open(file, "r") as f:
        return [x.strip() for x in f.readlines() if x.strip()]


train_patients = read_split(TRAIN_FILE)
val_patients   = read_split(VAL_FILE)
test_patients  = read_split(TEST_FILE)

# validation + testing
test_patients = val_patients + test_patients


dataset_dir = os.path.join(NNUNET_RAW, DATASET_NAME)

imagesTr = os.path.join(dataset_dir, "imagesTr")
labelsTr = os.path.join(dataset_dir, "labelsTr")
imagesTs = os.path.join(dataset_dir, "imagesTs")
labelsTs = os.path.join(dataset_dir, "labelsTs")

for d in [imagesTr, labelsTr, imagesTs, labelsTs]:
    os.makedirs(d, exist_ok=True)

train_count = 0
test_count = 0

# ==========================================================
# TRAIN
# ==========================================================

for patient in train_patients:

    patient_dir = Path(CAMUS_ROOT) / patient
    pid = patient.replace("patient", "")

    for view, (img_suffix, gt_suffix) in VIEWS.items():

        image = patient_dir / f"{patient}{img_suffix}"
        label = patient_dir / f"{patient}{gt_suffix}"

        if not image.exists():
            continue

        case_id = f"CAMUS_{pid}_{view}"

        shutil.copy(
            image,
            os.path.join(imagesTr, case_id + "_0000.nii.gz")
        )

        shutil.copy(
            label,
            os.path.join(labelsTr, case_id + ".nii.gz")
        )

        train_count += 1

# ==========================================================
# TEST
# ==========================================================

for patient in test_patients:

    patient_dir = Path(CAMUS_ROOT) / patient
    pid = patient.replace("patient", "")

    for view, (img_suffix, gt_suffix) in VIEWS.items():

        image = patient_dir / f"{patient}{img_suffix}"
        label = patient_dir / f"{patient}{gt_suffix}"

        if not image.exists():
            continue

        case_id = f"CAMUS_{pid}_{view}"

        shutil.copy(
            image,
            os.path.join(imagesTs, case_id + "_0000.nii.gz")
        )

        shutil.copy(
            label,
            os.path.join(labelsTs, case_id + ".nii.gz")
        )

        test_count += 1


dataset_json = {
    "channel_names": {
        "0": "echocardiography"
    },
    "labels": {
        "background": 0,
        "LV": 1,
        "MYO": 2,
        "LA": 3
    },
    "numTraining": train_count,
    "file_ending": ".nii.gz"
}

with open(os.path.join(dataset_dir, "dataset.json"), "w") as f:
    json.dump(dataset_json, f, indent=4)

print("=" * 60)
print(DATASET_NAME)
print("=" * 60)
print("Training cases :", train_count)
print("Testing cases  :", test_count)
print("Done.")