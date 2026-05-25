import { useState } from "react";

export default function AudioUpload() {

  const [file, setFile] = useState(null);
  const [emotion, setEmotion] = useState("");

  const handleUpload = async () => {

    if (!file) {
      alert("Please select audio file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {

      const response = await fetch(
        "http://127.0.0.1:5000/predict/audio",
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      setEmotion(data.emotion);

    } catch (error) {
      console.error(error);
      alert("Error connecting to backend");
    }
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-lg">

      <h2 className="text-2xl font-bold mb-4">
        Speech Emotion Recognition
      </h2>

      <input
        type="file"
        accept=".wav"
        onChange={(e) => setFile(e.target.files[0])}
        className="w-full border p-3 rounded-lg"
      />

      <button
        onClick={handleUpload}
        className="mt-4 bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700"
      >
        Upload Audio
      </button>

      {emotion && (
        <div className="mt-4 text-xl font-bold text-green-600">
          Predicted Emotion: {emotion}
        </div>
      )}

    </div>
  );
}