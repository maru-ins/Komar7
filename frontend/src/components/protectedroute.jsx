import { Navigate } from "react-router-dom";

export default function ProtectedRoute({ token, children }) {
  // Jika tidak ada token, redirect ke login
  if (!token) {
    return <Navigate to="/login" replace />;
  }

  // Jika token ada, tampilkan halaman aslinya
  return children;
}
