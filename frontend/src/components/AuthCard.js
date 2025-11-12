import React, { useState } from "react";

const API_URL = "/auth";

export default function AuthCard({ mode, setMode }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");

  async function handleSubmit() {
    const endpoint = mode === "login" ? "login" : "register";

    try {
      const res = await fetch(`${API_URL}/${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong");
      setMsg(data.message);
    } catch (err) {
      setMsg(err.message);
    }
  }

  return (
    <div className="auth-card">
      <h2>{mode === "login" ? "Welcome Back" : "Create Account"}</h2>
      <input
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />
      <button onClick={handleSubmit}>
        {mode === "login" ? "Login" : "Register"}
      </button>

      <p className={`msg ${msg.includes("success") ? "success" : "error"}`}>
        {msg}
      </p>

      <p className="switch">
        {mode === "login" ? (
          <>
            Don’t have an account?{" "}
            <span onClick={() => setMode("register")}>Register</span>
          </>
        ) : (
          <>
            Already have an account?{" "}
            <span onClick={() => setMode("login")}>Login</span>
          </>
        )}
      </p>
    </div>
  );
}
