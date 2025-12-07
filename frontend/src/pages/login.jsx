import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { API } from "../api";

export default function Login({ setToken, setRole }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const handleLogin = async () => {
    const data = await API.login(username, password);
    if (data.access_token) {
      setToken(data.access_token);
      setRole(data.role || "user");
      navigate("/");
    }
  };

  return (
    <div className="p-6 max-w-sm mx-auto space-y-4">
      <h1 className="text-xl font-bold">Komar7 Login</h1>
      <input className="border p-2 w-full" placeholder="username" onChange={e=>setUsername(e.target.value)} />
      <input className="border p-2 w-full" placeholder="password" type="password" onChange={e=>setPassword(e.target.value)} />
      <button className="bg-blue-500 rounded p-2 text-white w-full" onClick={handleLogin}>Login</button>
    </div>
  );
}