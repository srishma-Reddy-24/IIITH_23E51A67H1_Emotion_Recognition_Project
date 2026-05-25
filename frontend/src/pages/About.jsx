import Navbar from "../components/Navbar";
import Footer from "../components/Footer";

export default function About() {
  return (
    <div className="bg-gray-100 min-h-screen">

      <Navbar />

      <div className="max-w-5xl mx-auto p-10">

        {/* ── Hero ── */}
        <p className="text-sm uppercase tracking-widest text-center text-gray-400 mb-2">
          About Us
        </p>
        <h1 className="text-5xl font-bold mb-4 text-center">
          We believe every emotion<br />deserves to be understood
        </h1>
        <p className="text-center text-gray-500 text-lg mb-3 max-w-xl mx-auto">
          Because how you feel isn't just data — it's the most human thing about you.
        </p>
        <div className="w-10 h-1 bg-purple-500 rounded mx-auto mb-10" />

        {/* ── Main card ── */}
        <div className="bg-white p-8 rounded-2xl shadow-lg">

          {/* Pull quote */}
          <blockquote className="border-l-4 border-purple-400 pl-5 mb-8">
            <p className="text-xl italic text-gray-700 leading-relaxed font-serif">
              "Emotions are the language the heart speaks before the mind finds the words."
            </p>
          </blockquote>

          {/* Story */}
          <p className="text-lg mb-4 text-gray-600 leading-relaxed">
            We started with a simple question:{" "}
            <span className="text-gray-900 font-semibold">
              what if technology could truly listen?
            </span>{" "}
            Not just to what you say, but to the emotion woven into the words — the slight
            tremor in your voice, the weight of a sentence, the pause between thoughts.
          </p>
          <p className="text-lg mb-4 text-gray-600 leading-relaxed">
            Our platform was born from that curiosity. We built something that bridges the gap
            between what we express and what we feel — using the power of AI to recognize
            emotions from{" "}
            <span className="text-gray-900 font-semibold">
              your voice, your words, or both together.
            </span>
          </p>
          <p className="text-lg mb-8 text-gray-600 leading-relaxed">
            Whether you speak it out loud or type it from the heart, we're here to reflect it
            back to you — with clarity, compassion, and zero judgment.
          </p>

          {/* What it does */}
          <p className="text-lg mb-6 text-gray-600 leading-relaxed">
            This project is a{" "}
            <span className="text-gray-900 font-semibold">
              Multimodal Emotion Recognition System
            </span>{" "}
            developed using Deep Learning and Artificial Intelligence.
          </p>

          {/* Feature cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-10">
            <div className="bg-gray-50 rounded-xl p-5 text-center">
              <div className="text-3xl mb-3">🎙️</div>
              <h3 className="font-semibold text-gray-800 mb-1">Audio Analysis</h3>
              <p className="text-sm text-gray-500 leading-relaxed">
                Upload a voice recording and let us read the emotion in your tone and rhythm.
              </p>
            </div>
            <div className="bg-gray-50 rounded-xl p-5 text-center">
              <div className="text-3xl mb-3">💬</div>
              <h3 className="font-semibold text-gray-800 mb-1">Text Analysis</h3>
              <p className="text-sm text-gray-500 leading-relaxed">
                Type or paste your words — we'll gently uncover the feelings behind them.
              </p>
            </div>
            <div className="bg-gray-50 rounded-xl p-5 text-center">
              <div className="text-3xl mb-3">🔀</div>
              <h3 className="font-semibold text-gray-800 mb-1">Combined Insight</h3>
              <p className="text-sm text-gray-500 leading-relaxed">
                Use both together for the most accurate, nuanced emotional picture.
              </p>
            </div>
          </div>

          {/* Emotions we detect */}
          <h2 className="text-2xl font-bold mb-3">Emotions We Recognize</h2>
          <p className="text-gray-500 text-sm mb-4">
            Each emotion is honoured with the same care and attention.
          </p>
          <div className="flex flex-wrap gap-2 mb-10">
            {[
              { label: "😊 Happy",     bg: "bg-green-100",  text: "text-green-800"  },
              { label: "😔 Sad",       bg: "bg-blue-100",   text: "text-blue-800"   },
              { label: "😠 Angry",     bg: "bg-red-100",    text: "text-red-800"    },
              { label: "😨 Fearful",   bg: "bg-yellow-100", text: "text-yellow-800" },
              { label: "😲 Surprised", bg: "bg-purple-100", text: "text-purple-800" },
              { label: "😌 Calm",      bg: "bg-teal-100",   text: "text-teal-800"   },
              { label: "😒 Disgusted", bg: "bg-pink-100",   text: "text-pink-800"   },
            ].map(({ label, bg, text }) => (
              <span
                key={label}
                className={`${bg} ${text} text-sm font-medium px-4 py-1.5 rounded-full`}
              >
                {label}
              </span>
            ))}
          </div>

          {/* Technologies */}
          <h2 className="text-2xl font-bold mb-4">Technologies Used</h2>

          {/* Project Objective */}
          <h2 className="text-2xl font-bold mb-4">Project Objective</h2>
          <p className="text-lg text-gray-600 leading-relaxed mb-8">
            The goal of this project is to identify human emotions from speech and text using
            Artificial Intelligence models. We're not here to fix how you feel —{" "}
            <span className="text-gray-900 font-semibold">we're here to help you see it.</span>{" "}
            Sometimes that's all we need: a mirror that reflects our inner world honestly, so we
            can understand ourselves a little better, one emotion at a time.
          </p>

          {/* Mission box */}
          <div className="bg-purple-50 rounded-xl p-6 text-center">
            <h3 className="text-lg font-semibold text-purple-900 mb-2">Our Mission</h3>
            <p className="text-purple-800 leading-relaxed">
              To make emotional awareness accessible to everyone — by giving technology a heart,
              and giving people a voice that is truly heard.
            </p>
          </div>

        </div>

        {/* Footer note */}
        <p className="text-center text-xs text-gray-400 mt-6">
          Built with care &nbsp;·&nbsp; Powered by AI &nbsp;·&nbsp; Guided by empathy
        </p>

      </div>

      <Footer />

    </div>
  );
}