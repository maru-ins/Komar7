import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { API } from "../api";

export default function CreateScan({ token, role }) {
  const [target, setTarget] = useState("");
  const [profile, setProfile] = useState("fast");
  const navigate = useNavigate();

  if (role !== "admin") return <div className="p-6">Access Denied</div>;

  const submit = async () => {
    await API.createScan(token, { target, profile });
    navigate("/");
  };

  return (
    <div className="p-6 max-w-md mx-auto space-y-4">
      <h2 className="text-xl font-bold">Create Scan Job</h2>
      <input className="border p-2 w-full" placeholder="Target" onChange={e=>setTarget(e.target.value)} />
      <select className="border p-2 w-full" onChange={e=>setProfile(e.target.value)}>
        <option value="fast">Fast</option>
        <option value="full">Full</option>
      </select>
      <button className="bg-green-600 text-white w-full p-2 rounded" onClick={submit}>Submit</button>
    </div>
  );
}