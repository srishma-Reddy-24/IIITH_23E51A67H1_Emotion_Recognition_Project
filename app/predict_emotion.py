import os
import librosa
import numpy as np

from tensorflow.keras.models import load_model

# =========================
# LOAD MODEL
# =========================

model = load_model("speech_emotion_cnn.h5")

# Emotion labels
emotion_labels = [
    'angry',
    'disgust',
    'fear',
    'happy',
    'neutral',
    'ps',
    'sad'
]

# =========================
# FEATURE EXTRACTION
# =========================

def extract_mfcc(file_path,
                 n_mfcc=40,
                 max_len=150):

    audio, sr = librosa.load(
        file_path,
        sr=22050
    )

    audio, _ = librosa.effects.trim(audio)

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sr,
        n_mfcc=n_mfcc
    )

    # Padding / truncating
    if mfcc.shape[1] < max_len:

        pad_width = max_len - mfcc.shape[1]

        mfcc = np.pad(
            mfcc,
            pad_width=((0, 0), (0, pad_width)),
            mode='constant'
        )

    else:
        mfcc = mfcc[:, :max_len]

    return mfcc

# =========================
# TEST AUDIO FILE
# =========================

test_file = input("Enter audio file path: ")

# Extract features
mfcc = extract_mfcc(test_file)

# Reshape for CNN
mfcc = np.expand_dims(mfcc, axis=0)
mfcc = np.expand_dims(mfcc, axis=-1)

# =========================
# PREDICTION
# =========================

prediction = model.predict(mfcc)

predicted_class = np.argmax(prediction)

predicted_emotion = emotion_labels[predicted_class]

# =========================
# OUTPUT
# =========================

print("\nPredicted Emotion:")
print(predicted_emotion)