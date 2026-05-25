import os
import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

import tensorflow as tf

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.utils import to_categorical

# =========================
# DATASET PATH
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "data",
    "TESS Toronto emotional speech set data"
)

# =========================
# LOAD DATASET
# =========================

data = []

for folder in os.listdir(DATASET_PATH):

    folder_path = os.path.join(DATASET_PATH, folder)

    if os.path.isdir(folder_path):

        for file in os.listdir(folder_path):

            if file.endswith(".wav"):

                file_path = os.path.join(folder_path, file)

                parts = file.replace(".wav", "").split("_")

                text = parts[1]

                emotion = parts[2]

                data.append({
                    "path": file_path,
                    "text": text,
                    "emotion": emotion
                })

df = pd.DataFrame(data)

print("Dataset Loaded:", len(df))

# =========================
# SPEECH FEATURE EXTRACTION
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

    if mfcc.shape[1] < max_len:

        pad_width = max_len - mfcc.shape[1]

        mfcc = np.pad(
            mfcc,
            pad_width=((0, 0), (0, pad_width)),
            mode='constant'
        )

    else:
        mfcc = mfcc[:, :max_len]

    return mfcc.flatten()

# =========================
# CREATE SPEECH FEATURES
# =========================

speech_features = []

for path in df["path"]:

    mfcc = extract_mfcc(path)

    speech_features.append(mfcc)

speech_features = np.array(speech_features)

print("\nSpeech Feature Shape:")
print(speech_features.shape)

# =========================
# TEXT FEATURES
# =========================

vectorizer = TfidfVectorizer()

text_features = vectorizer.fit_transform(
    df["text"]
)

text_features = text_features.toarray()

print("\nText Feature Shape:")
print(text_features.shape)

# =========================
# FEATURE FUSION
# =========================

X = np.concatenate(
    [speech_features, text_features],
    axis=1
)

print("\nFusion Feature Shape:")
print(X.shape)

# =========================
# LABEL ENCODING
# =========================

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(
    df["emotion"]
)

y = to_categorical(y)

print("\nEmotion Classes:")
print(label_encoder.classes_)

# =========================
# TRAIN TEST SPLIT
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=df["emotion"]
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# =========================
# BUILD FUSION MODEL
# =========================

model = Sequential()

model.add(
    Dense(
        512,
        activation='relu',
        input_shape=(X.shape[1],)
    )
)

model.add(Dropout(0.3))

model.add(Dense(256, activation='relu'))

model.add(Dropout(0.3))

model.add(Dense(128, activation='relu'))

model.add(Dropout(0.3))

model.add(Dense(7, activation='softmax'))

# =========================
# COMPILE MODEL
# =========================

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print("\nMODEL SUMMARY\n")

model.summary()

# =========================
# TRAIN MODEL
# =========================

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=10,
    batch_size=32
)

# =========================
# EVALUATE MODEL
# =========================

loss, accuracy = model.evaluate(
    X_test,
    y_test
)

print("\nFusion Test Accuracy:", accuracy)

# =========================
# SAVE MODEL
# =========================

model.save("fusion_emotion_model.h5")

print("\nFusion Model Saved")

# =========================
# SAVE PLOTS
# =========================

plots_dir = os.path.join(
    BASE_DIR,
    "Results",
    "plots"
)

os.makedirs(plots_dir, exist_ok=True)

# Accuracy Plot
plt.figure(figsize=(8, 5))

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])

plt.title('Fusion Model Accuracy')

plt.xlabel('Epoch')
plt.ylabel('Accuracy')

plt.legend(['Train', 'Validation'])

plt.savefig(
    os.path.join(
        plots_dir,
        "fusion_accuracy.png"
    )
)

plt.close()

# Loss Plot
plt.figure(figsize=(8, 5))

plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])

plt.title('Fusion Model Loss')

plt.xlabel('Epoch')
plt.ylabel('Loss')

plt.legend(['Train', 'Validation'])

plt.savefig(
    os.path.join(
        plots_dir,
        "fusion_loss.png"
    )
)

plt.close()

print("\nFusion Plots Saved")