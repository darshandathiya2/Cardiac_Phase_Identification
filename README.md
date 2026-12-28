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
| `ED_ES_Identification.ipynb` | Notebok for ED/ES frame identification and performance analysis. |


### Proposed Framework

![Proposed Framework](frameworkNew.png)

### Dataset

This study uses the **Cardiac Acquisitions for Multi-structure Ultrasound Segmentation (CAMUS) dataset**, a publicly available echocardiography dataset comprising clinical examinations from 500 patients. It includes apical two-chamber (2CH) and four-chamber (4CH) echocardiographic sequences, together with manual annotations of cardiac structures and corresponding clinical information. 

The original dataset is not included in this repository. It can be downloaded from the [official CAMUS website](https://camus.creatis.insa-lyon.fr/challenge/).

### Multi-structure Segmentation Workflow

The following scripts describe the workflow for preparing the CAMUS dataset, training the nnU-Net v2 model, generating segmentation predictions, and evaluating the results. Before running the scripts, configure the standard nnU-Net v2 environment variables (`nnUNet_raw`, `nnUNet_preprocessed`, and `nnUNet_results`) to point to the corresponding directories on your system.

1.  `EDA.py`: Exploratory data analysis of the CAMUS dataset.
2. `dataset_create.py`: Preparation of the dataset in form of nnU-Net v2.
3. `nnunet_preprocessing.py`: Preprocessing using nnU-Net v2.
4. `nnunet_training.py`: Training the 3D nnU-Net v2 model.
5. `nnunet_predict.py`: Generation of segmentation predictions.
6. `nnunet_evaluate.py`: Evaluation of the predicted segmentations.

### ED/ES Identification

The Jupyter notebook `ED_ES_Identification.ipynb` identifies the ED and ES frames from the predicted LV cavity segmentation masks using the maximum and minimum LV cavity areas, respectively. It evaluates automatic cardiac phase identification by reporting exact frame identification accuracy and the number of predictions within ±1 frame and beyond ±1 frame of the expert annotations. For cases with non-exact frame identification, it also calculates the L1 distance and mean pixel-wise L1 intensity difference between the predicted and expert-annotated ED/ES images across both 2CH and 4CH views.

### Overall Performance

**Table 1. Performance of automatic cardiac phase identification on the independent test set.** Exact frame identification accuracy and the number of predictions within ±1 frame and beyond ±1 frame of the expert annotations across 2CH and 4CH views.

<table>
  <thead>
    <tr>
      <th>View</th>
      <th>Frame</th>
      <th>Exact Accuracy</th>
      <th>Within ±1 frame</th>
      <th>Beyond ±1 frame</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2" align="center" valign="middle">2CH</td>
      <td>ED</td>
      <td>95.00%</td>
      <td>5</td>
      <td>0</td>
    </tr>
    <tr>
      <td>ES</td>
      <td>98.00%</td>
      <td>0</td>
      <td>2</td>
    </tr>
    <tr>
      <td rowspan="2" align="center" valign="middle">4CH</td>
      <td>ED</td>
      <td>85.00%</td>
      <td>13</td>
      <td>2</td>
    </tr>
    <tr>
      <td>ES</td>
      <td>96.00%</td>
      <td>0</td>
      <td>4</td>
    </tr>
  </tbody>
</table>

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
