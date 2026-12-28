# Automatic Cardiac Phase Identification using Video-Level Multi-Structure Segmentation in Echocardiography

**Authors**: Darshan Dathiya, Akram Mikaeilpour, Keith Brunt, and Khashayar Namdar

Accepted at **SPIE Medical Imaging 2027**

### Overview

This repository provides the implementation of our work on automatic cardiac phase identification using video-level multi-structure segmentation in echocardiography.

The main contributions of this work are:

- **Video-level multi-structure segmentation:** Simultaneous delineation of the left ventricular (LV) cavity, LV myocardium, and left atrium (LA) throughout echocardiographic sequences.

- **Automatic cardiac phase identification:** Localization of end-diastolic (ED) and end-systolic (ES) frames using frame-wise changes in the predicted LV cavity area.

- **Integrated segmentation and phase identification:** Anatomical segmentation and cardiac phase localization within a unified approach, without requiring a separate cardiac phase detection model.


### Repository Contents

| Folder/File | Description |
|:---|:---|
| `nnUNetV2/` | nnU-Net v2 implementation and trained model files |
| `scripts/` | Scripts for model training, inference, segmentation, and ED/ES identification |
| `Results/` | Experimental results, evaluation metrics, and visualizations |
| `README.md` | Project documentation |


### Proposed Framework

![Proposed Framework](frameworkNew.png)

### Dataset

This study uses the publicly available CAMUS dataset, comprising echocardiographic examinations from 500 patients.

- Views: Two-chamber (2CH) and four-chamber (4CH).
- Sequences: Echocardiographic half-sequences for both views.
- Annotated structures: LV cavity, LV epicardium, and left atrium (LA).
- Reference cardiac phases: Ground-truth end-diastolic (ED) and end-systolic (ES) frames.
- Data split: 400 patients for model development and 100 independent patients for testing.
- Cross-validation: Five-fold patient-level cross-validation on the training set.

The annotations were used for multi-structure segmentation, while the reference ED and ES frames were used to evaluate automatic cardiac phase identification.
