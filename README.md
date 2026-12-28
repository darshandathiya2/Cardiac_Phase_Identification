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
| `code/` | Code for model training, inference, segmentation, and ED/ES identification |
| `Results/` | Experimental results, evaluation metrics, and visualizations |


### Proposed Framework

![Proposed Framework](frameworkNew.png)

### Dataset

This study uses the **Cardiac Acquisitions for Multi-structure Ultrasound Segmentation (CAMUS) dataset**, a publicly available echocardiography dataset comprising clinical examinations from 500 patients. It includes apical two-chamber (2CH) and four-chamber (4CH) echocardiographic sequences, together with manual annotations of cardiac structures and corresponding clinical information. 

The original dataset is not included in this repository. It can be downloaded from the [official CAMUS website](https://camus.creatis.insa-lyon.fr/challenge/).

### Citation

If you use this repository, please cite our work:

```bibtex
@inproceedings{dathiya2027automatic,
  author    = {Dathiya, Darshan and Mikaeilpour, Akram and Brunt, Keith and Namdar, Khashayar},
  title     = {Automatic Cardiac Phase Identification using Video-Level Multi-Structure Segmentation in Echocardiography},
  booktitle = {Proceedings of SPIE Medical Imaging 2027},
  year      = {2027},
  note      = {Accepted}
}




