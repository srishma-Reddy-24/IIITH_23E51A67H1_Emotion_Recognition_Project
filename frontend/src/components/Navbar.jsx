import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="bg-black text-white p-4 shadow-lg">
      <div className="max-w-7xl mx-auto flex justify-between items-center">

        <h1 className="text-2xl font-bold">
          Emotion AI
        </h1>

        <div className="flex gap-6">

          <Link to="/" className="hover:text-gray-300">
            Home
          </Link>

          <Link to="/about" className="hover:text-gray-300">
            About Us
          </Link>

        </div>

      </div>
    </nav>
  );
}