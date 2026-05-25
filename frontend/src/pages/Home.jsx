import Navbar from "../components/Navbar";
import AudioUpload from "../components/AudioUpload";
import TextUpload from "../components/TextUpload";
import FusionUpload from "../components/FusionUpload";
import Footer from "../components/Footer";

export default function Home() {
  return (
    <div className="bg-gray-100 min-h-screen">

      <Navbar />

      <div className="max-w-7xl mx-auto p-8">

        <div className="text-center mb-10">
          <h1 className="text-5xl font-bold mb-4">
            Multimodal Emotion Recognition
          </h1>

          <p className="text-gray-600 text-lg">
            Detect emotions using Speech, Text, and Fusion AI models
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-6">
          <AudioUpload />
          <TextUpload />
          <FusionUpload />
        </div>

      </div>

      <Footer />

    </div>
  );
}