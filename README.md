# 🎭 Multimodal Emotion Recognition System

A Deep Learning-based system that detects human emotions using **Speech**, **Text**, and a **Fusion** of both modalities — built with CNNs, DNNs, and the TESS dataset.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Emotion Classes](#emotion-classes)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Model Architectures](#model-architectures)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Results](#results)
- [Future Improvements](#future-improvements)

---

## 🧠 Overview

This project implements a **Multimodal Emotion Recognition System** capable of predicting emotions from:

- 🎙️ **Speech** — Audio-based recognition using CNN on MFCC features
- 📝 **Text** — Text-based recognition using TF-IDF + DNN
- 🔀 **Fusion** — Combined speech + text prediction using a multimodal DNN

The system includes a **Flask REST API** backend and an interactive **React frontend**.

---

## ✨ Features

- Upload `.wav` audio files for speech emotion recognition
- Enter text for text-based emotion recognition
- Combine audio + text for multimodal emotion prediction
- Interactive and responsive React frontend
- REST API integration via Flask backend
- Deep Learning based predictions with high accuracy

---

## 😀 Emotion Classes

The system recognizes the following **7 emotions**:

| # | Emotion           |
|---|-------------------|
| 1 | Angry             |
| 2 | Disgust           |
| 3 | Fear              |
| 4 | Happy             |
| 5 | Neutral           |
| 6 | Pleasant Surprise |
| 7 | Sad               |

---

## 🛠️ Technologies Used

### Frontend
- React.js + Vite
- Tailwind CSS
- Axios

### Backend
- Flask
- Flask-CORS

### Machine Learning / Deep Learning
- TensorFlow / Keras
- Scikit-learn
- Librosa
- NumPy
- Matplotlib / Seaborn

### Dataset
- [TESS — Toronto Emotional Speech Set](https://tspace.library.utoronto.ca/handle/1807/24487)

---

## 📁 Project Structure

```
speech_emotion_project/
│
├── app/
│   └── server.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── models/
│   ├── speech_pipeline/
│   ├── text_pipeline/
│   └── fusion_pipeline/
│
├── speech_emotion_cnn.h5
├── text_emotion_model.h5
├── fusion_emotion_model.h5
│
├── requirements.txt
└── README.md
```

---

## 🏗️ Model Architectures

### 1. Speech Emotion Model
- **Feature Extraction:** MFCC (Mel-Frequency Cepstral Coefficients)
- **Architecture:** Convolutional Neural Network (CNN)
- **Accuracy:** ~99.82%

### 2. Text Emotion Model
- **Feature Extraction:** TF-IDF Vectorization
- **Architecture:** Deep Neural Network (DNN)
- **Note:** Limited accuracy due to sparse text-only information

### 3. Multimodal Fusion Model
- **Input:** Combined speech + text features
- **Architecture:** Deep Neural Network (DNN)
- **Accuracy:** ~99.46%

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository_link>
cd speech_emotion_project
```

### 2. Create & Activate a Virtual Environment

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Frontend Dependencies

```bash
cd frontend
npm install
```

---

## 🚀 Running the Application

### Start the Backend Server

From the project root directory:

```bash
python app/server.py
```

Backend will be running at: `http://127.0.0.1:5000`

### Start the Frontend

Open a new terminal:

```bash
cd frontend
npm run dev
```

Frontend will be running at: `http://localhost:5173`

---

## 📡 API Endpoints

### 🎙️ Speech Emotion Recognition

```http
POST /predict/audio
```

**Input:** `.wav` audio file (form-data)

---

### 📝 Text Emotion Recognition

```http
POST /predict/text
```

**Input:**
```json
{
  "text": "I am very happy today"
}
```

---

### 🔀 Multimodal Fusion Recognition

```http
POST /predict/fusion
```

**Input:** Audio file (form-data) + text input

---

## 📊 Results

| Model                   | Accuracy    |
|-------------------------|-------------|
| Speech-only Model       | ~99.82%     |
| Text-only Model         | Very Low    |
| Multimodal Fusion Model | ~99.46%     |

> **Key Finding:** Speech features are highly dominant for emotion recognition. The fusion model successfully combines both modalities, with speech remaining the primary contributor to accuracy.

---

## 🔮 Future Improvements

- [ ] Integrate transformer-based NLP models (e.g., BERT) for better text emotion recognition
- [ ] Add real-time microphone-based emotion detection
- [ ] Train on richer text datasets with emotional sentences
- [ ] Implement attention-based multimodal fusion
- [ ] Deploy on cloud platforms (AWS / GCP / Heroku)

---

## 👨‍💻 Author

Developed as a **Deep Learning & Multimodal Emotion Recognition** project.

---

## 📄 License

This project is for academic and research purposes.