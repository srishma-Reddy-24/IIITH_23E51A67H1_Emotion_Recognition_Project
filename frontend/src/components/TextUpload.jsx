import { useState } from "react";
import axios from "axios";

function TextUpload() {

  const [text, setText] = useState("");
  const [emotion, setEmotion] = useState("");

  const handleSubmit = async () => {

    try {

      const response = await axios.post(
        "http://127.0.0.1:5000/predict/text",
        {
          text: text
        }
      );

      setEmotion(response.data.emotion);

    } catch (error) {
      console.log(error);
    }
  };

  return (

    <div className="bg-white p-6 rounded-2xl shadow-lg">

      <h2 className="text-2xl font-bold mb-4">
        Text Emotion Recognition
      </h2>

      <textarea
        rows="5"
        placeholder="Enter text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        className="w-full border p-3 rounded-lg"
      />

      <button
        onClick={handleSubmit}
        className="mt-4 bg-green-600 text-white px-5 py-2 rounded-lg hover:bg-green-700"
      >
        Analyze Text
      </button>

      {emotion && (
        <h3 className="mt-4 text-xl font-semibold text-green-600">
          Predicted Emotion: {emotion}
        </h3>
      )}

    </div>
  );
}

export default TextUpload;