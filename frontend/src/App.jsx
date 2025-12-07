import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { useState } from "react";

import Login from "./pages/login";
import Dashboard from "./pages/dashboard";
import ScanDetail from "./pages/scan_detail";
import CreateScan from "./pages/create_scan";

import Navbar from "./components/navbar";
import ProtectedRoute from "./components/protectedroute";

export default function App() {
  const [token, setToken] = useState(null);
  const [role, setRole] = useState("user");

  return (
    <Router>
      {token && <Navbar role={role} />}

      <Routes>

        {/* LOGIN */}
        <Route
          path="/login"
          element={<Login setToken={setToken} setRole={setRole} />}
        />

        {/* DASHBOARD */}
        <Route
          path="/"
          element={
            <ProtectedRoute token={token}>
              <Dashboard token={token} role={role} />
            </ProtectedRoute>
          }
        />

        {/* CREATE SCAN */}
        <Route
          path="/scan/create"
          element={
            <ProtectedRoute token={token}>
              <CreateScan token={token} role={role} />
            </ProtectedRoute>
          }
        />

        {/* SCAN DETAIL */}
        <Route
          path="/scan/:id"
          element={
            <ProtectedRoute token={token}>
              <ScanDetail token={token} />
            </ProtectedRoute>
          }
        />

      </Routes>
    </Router>
  );
}
