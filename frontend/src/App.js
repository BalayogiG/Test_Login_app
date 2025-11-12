import React, { useState } from "react";
import "./App.css";
import AuthCard from "./components/AuthCard";

function App() {
  const [mode, setMode] = useState("login");

  return (
    <div className="App">
      <AuthCard mode={mode} setMode={setMode} />
    </div>
  );
}

export default App;
