import { Link } from "react-router-dom";
export default function Navbar({ role }) {
  return (
    <nav className="bg-gray-900 text-white p-4 shadow-md flex justify-between items-center">
      <div className="text-xl font-bold">Komar7</div>
      <div className="flex gap-4">
        <Link to="/" className="hover:text-blue-400">Dashboard</Link>
        <Link to="/scans" className="hover:text-blue-400">Scan Result</Link>
        {role === "admin" && (
          <Link to="/admin" className="hover:text-blue-400">Admin Panel</Link>
        )}
      </div>
    </nav>
  );
}