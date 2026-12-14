# 🌿 Crop Disease Detection System

An AI/ML-based application that uses a Convolutional Neural Network (CNN) to identify diseases in crop leaves through image classification.

## 📌 About the Project

This project aims to help identify possible crop leaf diseases using image processing and deep learning. Users can upload a leaf image through a simple desktop application and view the predicted disease along with its confidence score.

The application also displays experimental treatment suggestions for different budget levels.

## ✨ Features

- Detects 15 categories of crop leaves.
- Supports Tomato, Potato and Bell Pepper.
- Upload leaf images for prediction.
- Displays predicted disease and confidence score.
- Provides experimental treatment suggestions.
- Text-to-speech output.
- Simple graphical interface using Tkinter.

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Pillow
- Tkinter
- CNN (Deep Learning)

## 📂 Project Structure

```text
crop-disease-detection/
│
├── cropD_app.py
├── requirements.txt
├── README.md
├── healthy-prediction.png
├── disease-detection.png
└── .gitignore
```

*Note: The trained model is hosted separately because it exceeds GitHub's regular file upload limit.*
**Download the trained model:** [crop_disease_model.h5 (128 MB)](https://github.com/Prathula-kasture/crop-disease-detection/releases/download/v1.0.0/crop_disease_model.h5)

Download the model and place it in the same folder as `cropD_app.py` before running the application.

**Note:** This is an educational project. Model predictions are experimental and should not be treated as confirmed diagnoses.


## ⚙️ Installation and Setup

1. Clone this repository:

```bash
git clone https://github.com/Prathula-kasture/crop-disease-detection.git
```

2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Download the trained model and place it in the project folder.

4. Run the application:

```bash
python cropD_app.py
```

## ⚠️ Disclaimer

This is an educational project developed for learning and demonstration purposes. Predictions and treatment suggestions are experimental and should not replace professional agricultural advice.

## 📸 Application Screenshots

### Healthy Leaf Prediction
![Healthy Prediction](healthy-prediction.png)

### Disease Detection
![Disease Detection](disease-detection.png)

## 👩‍💻 Developed By

**Prathula Kasture**

Information Technology Undergraduate | AI/ML Enthusiast

[GitHub](https://github.com/Prathula-kasture) · [LinkedIn](https://www.linkedin.com/in/prathula-kasture-845429444/)
