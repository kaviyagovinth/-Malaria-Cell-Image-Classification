# Malaria Cell Image Classification Using CNN

## Project Overview

This project uses a Convolutional Neural Network (CNN) to classify microscopic blood cell images into two categories:

- **Parasitized:** Cells infected with malaria parasites.
- **Uninfected:** Cells without malaria parasites.

The model is developed using Python and TensorFlow/Keras.

## Problem Statement

Manual examination of blood cell images can be time-consuming. This project explores how deep learning can help classify microscopic cell images into infected and uninfected categories.

## Objectives

- Develop a CNN-based image classification model.
- Preprocess microscopic blood cell images.
- Train a deep learning model to identify malaria-infected cells.
- Evaluate model performance using classification metrics.
- Predict the category of individual cell images.

## Dataset

The project uses the Malaria Cell Images Dataset.

- Parasitized images: 13,779
- Uninfected images: 13,779
- Total images: 27,558

**Dataset source:** [Kaggle – Cell Images for Detecting Malaria](https://www.kaggle.com/datasets/iarunava/cell-images-for-detecting-malaria)

The dataset is not included in this GitHub repository because of its size. Download it separately and place the extracted `cell_images` folder in the project directory.

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- OpenCV
- Matplotlib
- Pillow
- Scikit-learn
- Pandas

## CNN Architecture

The model uses the following layers:

1. Convolutional Layer – 32 filters
2. Max Pooling Layer
3. Convolutional Layer – 32 filters
4. Max Pooling Layer
5. Convolutional Layer – 64 filters
6. Max Pooling Layer
7. Flatten Layer
8. Dense Layer – 64 neurons
9. Dropout Layer – 0.5
10. Output Layer – Sigmoid activation

The model uses binary cross-entropy loss for binary classification.

## Project Structure

```text
Malaria-Cell-Image-Classification/
│
├── malaria_classification.py
├── check_dataset.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── cell_images/
│   ├── Parasitized/
│   └── Uninfected/
│
└── malaria_model.keras
```

**Note:** The dataset, virtual environment and trained model are excluded from the GitHub source repository. The trained model must be available locally to run the evaluation script.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Malaria-Cell-Image-Classification
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Prepare the dataset

Download the dataset from Kaggle and place the extracted `cell_images` folder inside the project directory.

### 7. Add the trained model

Place the trained `malaria_model.keras` file in the project root directory. It is not included in the GitHub repository.

### 8. Run the project

```bash
python malaria_classification.py
```

## Model Evaluation

The project includes evaluation using:

- Accuracy
- Confusion Matrix
- Classification Report
- ROC Curve
- Area Under the Curve (AUC)
- Individual image predictions

**Evaluation note:** Metrics calculated using the entire dataset are not independent test metrics because the dataset includes images used during training. A separate held-out test set is needed for an unbiased performance estimate.

## Future Improvements

- Build a web interface for image upload and prediction.
- Improve model performance through data augmentation.
- Evaluate using a separate unseen test dataset.
- Deploy the trained model as a web application.

## Author

**Kaviya Govinth**

B.Tech – Artificial Intelligence and Data Science

## Acknowledgement

Thanks to the dataset contributors and the open-source Python and deep learning communities for their resources and tools.