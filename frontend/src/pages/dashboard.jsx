import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { API } from "../api";

export default function Dashboard({ token, role }) {
  const [assets, setAssets] = useState([]);
  const [scans, setScans] = useState([]);

  useEffect(() => {
    const load = async () => {
      setAssets(await API.getAssets(token));
      setScans(await API.getScans(token));
    };
    load();
  }, []);

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">Komar7 Dashboard</h1>

      {role === "admin" && (
        <Link to="/scan/create" className="bg-green-600 text-white p-2 rounded">+ New Scan</Link>
      )}

      <div className="grid grid-cols-2 gap-4">
        <div className="p-4 border rounded">
          <h2 className="font-bold mb-2">Assets</h2>
          <ul className="list-disc ml-4">
            {assets.map(a => <li key={a.id}>{a.name} — {a.target}</li>)}
          </ul>
        </div>

        <div className="p-4 border rounded">
          <h2 className="font-bold mb-2">Scan Jobs</h2>
          <table className="w-full text-left">
            <thead>
              <tr><th>ID</th><th>Target</th><th>Status</th><th>Detail</th></tr>
            </thead>
            <tbody>
              {scans.map(s => (
                <tr key={s.id} className="border-b">
                  <td>{s.id}</td>
                  <td>{s.target}</td>
                  <td>{s.status}</td>
                  <td><Link to={`/scan/${s.id}`} className="text-blue-600">view</Link></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}