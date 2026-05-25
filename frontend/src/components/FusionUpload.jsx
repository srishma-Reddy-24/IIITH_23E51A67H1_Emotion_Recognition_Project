import { useState } from "react";
import axios from "axios";

function FusionUpload() {

  const [file, setFile] = useState(null);
  const [text, setText] = useState("");
  const [result, setResult] = useState("");

  const handleSubmit = async () => {

    const formData = new FormData();

    formData.append("file", file);
    formData.append("text", text);

    try {

      const response = await axios.post(
        "http://127.0.0.1:5000/predict/fusion",
        formData
      );

      setResult(response.data.final_emotion);

    } catch (error) {
      console.log(error);
    }
  };

  return (

    <div className="bg-white p-6 rounded-2xl shadow-lg">

      <h2 className="text-2xl font-bold mb-4">
        Multimodal Emotion Fusion
      </h2>

      <input
        type="file"
        accept=".wav"
        onChange={(e) => setFile(e.target.files[0])}
        className="w-full border p-3 rounded-lg mb-4"
      />

      <textarea
        rows="5"
        placeholder="Enter text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        className="w-full border p-3 rounded-lg"
      />

      <button
        onClick={handleSubmit}
        className="mt-4 bg-purple-600 text-white px-5 py-2 rounded-lg hover:bg-purple-700"
      >
        Analyze Fusion
      </button>

      {result && (
        <h3 className="mt-4 text-xl font-semibold text-purple-600">
          Final Emotion: {result}
        </h3>
      )}

    </div>
  );
}

export default FusionUpload;