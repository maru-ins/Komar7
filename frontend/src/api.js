export const API = {
  login: async (username, password) => {
    const form = new FormData();
    form.append("username", username);
    form.append("password", password);

    const res = await fetch("http://backend:8000/api/auth/token", {
      method: "POST",
      body: form,
    });
    return res.json();
  },

  getAssets: async token =>
    (await fetch("http://backend:8000/api/assets", {
      headers: { Authorization: `Bearer ${token}` },
    })).json(),

  getScans: async token =>
    (await fetch("http://backend:8000/api/scans", {
      headers: { Authorization: `Bearer ${token}` },
    })).json(),

  getScanDetails: async (token, id) =>
    (await fetch(`http://backend:8000/api/scans/${id}`, {
      headers: { Authorization: `Bearer ${token}` },
    })).json(),

  createScan: async (token, data) =>
    await fetch("http://backend:8000/api/scans", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(data),
    }),
};
