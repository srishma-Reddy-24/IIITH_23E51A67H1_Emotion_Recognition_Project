import os
import pandas as pd
import numpy as np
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

                parts = file.replace(".wav", "").split("_")

                text = parts[1]

                emotion = parts[2]

                data.append({
                    "text": text,
                    "emotion": emotion
                })

df = pd.DataFrame(data)

print("Dataset Loaded:", len(df))

# =========================
# LABEL ENCODING
# =========================

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(df["emotion"])

y = to_categorical(y)

print("\nEmotion Classes:")
print(label_encoder.classes_)

# =========================
# TF-IDF VECTORIZATION
# =========================

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(df["text"])

X = X.toarray()

print("\nTF-IDF Shape:", X.shape)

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
# BUILD MODEL
# =========================

model = Sequential()

model.add(
    Dense(
        256,
        activation='relu',
        input_shape=(X.shape[1],)
    )
)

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
    epochs=15,
    batch_size=32
)

# =========================
# EVALUATE MODEL
# =========================

loss, accuracy = model.evaluate(
    X_test,
    y_test
)

print("\nTest Accuracy:", accuracy)

# =========================
# SAVE MODEL
# =========================

model.save("text_emotion_model.h5")

print("\nModel Saved Successfully")

# =========================
# CREATE PLOTS
# =========================

plots_dir = os.path.join(
    BASE_DIR,
    "Results",
    "plots"
)

os.makedirs(plots_dir, exist_ok=True)

# Accuracy plot
plt.figure(figsize=(8, 5))

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])

plt.title('Text Model Accuracy')

plt.xlabel('Epoch')
plt.ylabel('Accuracy')

plt.legend(['Train', 'Validation'])

plt.savefig(
    os.path.join(
        plots_dir,
        "text_accuracy.png"
    )
)

plt.close()

# Loss plot
plt.figure(figsize=(8, 5))

plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])

plt.title('Text Model Loss')

plt.xlabel('Epoch')
plt.ylabel('Loss')

plt.legend(['Train', 'Validation'])

plt.savefig(
    os.path.join(
        plots_dir,
        "text_loss.png"
    )
)

plt.close()

print("\nPlots Saved Successfully")