// src/services/api.js
const API_BASE = "http://127.0.0.1:8000/api/usuarios/";

export async function registrarUsuario(data) {
  const res = await fetch(`${API_BASE}registro/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  const payload = await res.json().catch(() => ({}));
  if (!res.ok) throw payload;
  return payload;
}