import { useState, useEffect } from "react";
import { API } from "../api";
import { useParams } from "react-router-dom";

export default function ScanDetail({ token }) {
  const { id } = useParams();
  const [scan, setScan] = useState(null);

  useEffect(() => {
    const load = async () => setScan(await API.getScanDetails(token, id));
    load();
  }, []);

  if (!scan) return <div className="p-6">Loading...</div>;

  return (
    <div className="p-6 space-y-4">
      <h1 className="text-xl font-bold">Scan Detail #{id}</h1>
      <p><b>Target:</b> {scan.target}</p>
      <p><b>Status:</b> {scan.status}</p>
      <p><b>Profile:</b> {scan.profile}</p>

      <h2 className="font-bold mt-4">Findings</h2>
      <ul className="list-disc ml-6">
        {(scan.findings || []).map(f => (
          <li key={f.id}>{f.port}/{f.service} — {f.state}</li>
        ))}
      </ul>

      <a href={`http://localhost:8000/api/scans/${id}/report`} className="bg-blue-600 text-white p-2 rounded inline-block mt-4">Download PDF Report</a>
    </div>
  );
}
