import matplotlib.pyplot as plt
import os
import librosa
import numpy as np
import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Conv2D,
    MaxPooling2D,
    Flatten,
    Dense,
    Dropout,
    BatchNormalization
)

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

                emotion = file.split("_")[-1].replace(".wav", "")

                data.append({
                    "path": file_path,
                    "emotion": emotion
                })

df = pd.DataFrame(data)

print("Dataset Loaded:", len(df))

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

    # Trim silence
    audio, _ = librosa.effects.trim(audio)

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sr,
        n_mfcc=n_mfcc
    )

    # Padding / Truncating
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
# CREATE FEATURES
# =========================

X = []
y = []

for index, row in df.iterrows():

    mfcc = extract_mfcc(row["path"])

    X.append(mfcc)

    y.append(row["emotion"])

print("\nFeature extraction completed")

X = np.array(X)
y = np.array(y)

print("\nX Shape:", X.shape)

# =========================
# LABEL ENCODING
# =========================

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)

# One-hot encoding
y_categorical = to_categorical(y_encoded)

# =========================
# RESHAPE FOR CNN
# =========================

# CNN expects:
# (samples, height, width, channels)

X = X[..., np.newaxis]

print("\nCNN Input Shape:", X.shape)

# =========================
# TRAIN TEST SPLIT
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_categorical,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

print("\nTraining Samples:", X_train.shape[0])
print("Testing Samples:", X_test.shape[0])

# =========================
# BUILD CNN MODEL
# =========================

model = Sequential()

model.add(
    Conv2D(
        32,
        (3, 3),
        activation='relu',
        input_shape=(40, 150, 1)
    )
)

model.add(BatchNormalization())

model.add(MaxPooling2D((2, 2)))

model.add(Dropout(0.3))

model.add(
    Conv2D(
        64,
        (3, 3),
        activation='relu'
    )
)

model.add(BatchNormalization())

model.add(MaxPooling2D((2, 2)))

model.add(Dropout(0.3))

model.add(Flatten())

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

# =========================
# MODEL SUMMARY
# =========================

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

model.save("speech_emotion_cnn.h5")

print("\nModel Saved Successfully")

# =========================
# CREATE PLOTS DIRECTORY
# =========================

plots_dir = os.path.join(
    BASE_DIR,
    "Results",
    "plots"
)

os.makedirs(plots_dir, exist_ok=True)

# =========================
# ACCURACY PLOT
# =========================

plt.figure(figsize=(8, 5))

plt.plot(history.history['accuracy'])

plt.plot(history.history['val_accuracy'])

plt.title('Model Accuracy')

plt.xlabel('Epoch')

plt.ylabel('Accuracy')

plt.legend(['Train', 'Validation'])

accuracy_plot_path = os.path.join(
    plots_dir,
    "speech_accuracy.png"
)

plt.savefig(accuracy_plot_path)

plt.close()

# =========================
# LOSS PLOT
# =========================

plt.figure(figsize=(8, 5))

plt.plot(history.history['loss'])

plt.plot(history.history['val_loss'])

plt.title('Model Loss')

plt.xlabel('Epoch')

plt.ylabel('Loss')

plt.legend(['Train', 'Validation'])

loss_plot_path = os.path.join(
    plots_dir,
    "speech_loss.png"
)

plt.savefig(loss_plot_path)

plt.close()

print("\nPlots Saved Successfully")