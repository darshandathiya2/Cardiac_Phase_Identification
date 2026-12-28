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

This study uses the **Cardiac Acquisitions for Multi-structure Ultrasound Segmentation (CAMUS) dataset**, a publicly available echocardiography dataset comprising clinical examinations from 500 patients. It includes apical two-chamber (2CH) and four-chamber (4CH) echocardiographic sequences, together with manual annotations of cardiac structures and corresponding clinical information. 

The dataset is not included in this repository. 

<details>

<summary>Dataset access and reference</summary>

The original dataset is not included in this repository. It can be downloaded from the [official CAMUS website](https://camus.creatis.insa-lyon.fr/challenge/).

**Reference**

Leclerc, S., Smistad, E., Pedrosa, J., et al. (2019). *Deep Learning for Segmentation Using an Open Large-Scale Dataset in 2D Echocardiography*. IEEE Transactions on Medical Imaging, 38(9), 2198–2210.

[https://doi.org/10.1109/TMI.2019.2900516](https://doi.org/10.1109/TMI.2019.2900516)

</details>




