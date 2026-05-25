from flask import Flask, request, jsonify
from flask_cors import CORS

import os
import librosa
import numpy as np

from keras.models import load_model

app = Flask(__name__)
CORS(app)

# =========================
# LOAD AUDIO MODEL
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "..",
    "speech_emotion_cnn.h5"
)

speech_model = load_model(MODEL_PATH)

# =========================
# EMOTIONS
# =========================

EMOTIONS = [
    "angry 😡",
    "disgust",
    "fear 😰",
    "happy 😊",
    "neutral 😐",
    "ps",
    "sad 😔"
]

# =========================
# AUDIO FEATURE EXTRACTION
# =========================

def extract_features(file_path):

    audio, sample_rate = librosa.load(
        file_path,
        duration=3,
        offset=0.5
    )

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sample_rate,
        n_mfcc=40
    )

    mfcc = np.pad(
        mfcc,
        pad_width=((0,0),(0,150-mfcc.shape[1])),
        mode='constant'
    )

    mfcc = mfcc[:, :150]

    return mfcc

# =========================
# SIMPLE TEXT EMOTION
# =========================

def predict_text_emotion(text):

    text = text.lower()

    if any(word in text for word in ["happy", "joy", "good", "great"]):
        return "happy 😊"

    elif any(word in text for word in ["sad", "cry", "upset"]):
        return "sad 😔"

    elif any(word in text for word in ["angry", "mad", "hate"]):
        return "angry 😡"

    elif any(word in text for word in ["fear", "scared", "afraid"]):
        return "fear 😰"

    else:
        return "neutral 😐"

# =========================
# AUDIO PREDICTION
# =========================

@app.route("/predict/audio", methods=["POST"])
def predict_audio():

    if "file" not in request.files:
        return jsonify({
            "error": "No file uploaded"
        })

    file = request.files["file"]

    temp_path = "temp.wav"
    file.save(temp_path)

    features = extract_features(temp_path)

    features = np.expand_dims(features, axis=0)
    features = np.expand_dims(features, axis=-1)

    prediction = speech_model.predict(features)

    emotion = EMOTIONS[np.argmax(prediction)]

    os.remove(temp_path)

    return jsonify({
        "emotion": emotion
    })

# =========================
# TEXT PREDICTION
# =========================

@app.route("/predict/text", methods=["POST"])
def predict_text():

    data = request.json

    text = data["text"]

    emotion = predict_text_emotion(text)

    return jsonify({
        "emotion": emotion
    })

# =========================
# FUSION PREDICTION
# =========================

@app.route("/predict/fusion", methods=["POST"])
def predict_fusion():

    if "file" not in request.files:
        return jsonify({
            "error": "No audio uploaded"
        })

    file = request.files["file"]

    text = request.form.get("text")

    temp_path = "temp.wav"
    file.save(temp_path)

    # AUDIO PREDICTION
    features = extract_features(temp_path)

    features = np.expand_dims(features, axis=0)
    features = np.expand_dims(features, axis=-1)

    prediction = speech_model.predict(features)

    audio_emotion = EMOTIONS[np.argmax(prediction)]

    # TEXT PREDICTION
    text_emotion = predict_text_emotion(text)

    os.remove(temp_path)

    return jsonify({
        "audio_emotion": audio_emotion,
        "text_emotion": text_emotion,
        "final_emotion": audio_emotion
    })

# =========================

if __name__ == "__main__":
    app.run(debug=True)