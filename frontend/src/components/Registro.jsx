// src/components/Registro.jsx
import { useState } from "react";
import { registrarUsuario } from "../services/api";
import "../styles/registro.css";

export default function Registro() {
  const [form, setForm] = useState({ usuario: "", correo: "", password: "" });
  const [mensaje, setMensaje] = useState("");
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMensaje("");
    setError(null);
    setLoading(true);

    try {
      const resp = await registrarUsuario(form);
      setMensaje(resp.mensaje || "Registrado");
      setForm({ usuario: "", correo: "", password: "" });
    } catch (err) {
      // err puede contener { correo: [...], password: [...], detail: "..." }
      if (err && typeof err === "object") {
        const first = err.usuario?.[0] || err.correo?.[0] || err.password?.[0] || err.detail;
        setError(first || JSON.stringify(err));
      } else {
        setError("Error desconocido");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="card">
        <h2>Crear cuenta</h2>
        <form onSubmit={handleSubmit} className="form">
          <input name="usuario" value={form.usuario} onChange={handleChange} placeholder="Usuario" required />
          <input name="correo" type="email" value={form.correo} onChange={handleChange} placeholder="Correo" required />
          <input name="password" type="password" value={form.password} onChange={handleChange} placeholder="Contraseña" required />
          <button type="submit" disabled={loading}>{loading ? "Registrando…" : "Registrarse"}</button>
        </form>

        {mensaje && <div className="msg success">{mensaje}</div>}
        {error && <div className="msg error">{error}</div>}
      </div>
    </div>
  );
}