import React, { useState } from "react";
import axios from "axios";

function App() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [token, setToken] = useState("");
  const [aiResponse, setAiResponse] = useState("");

  const login = async () => {
    try {
      const res = await axios.post("http://127.0.0.1:5000/login", {
        email,
        password,
      });
      setToken(res.data.access_token);
      alert("Login Successful");
    } catch (err) {
      alert("Login Failed");
    }
  };

  const getAiSuggestion = async () => {
    try {
      const res = await axios.post(
        "http://127.0.0.1:5000/ai-suggest",
        { description: "Prepare for Python interview" },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      setAiResponse(res.data.ai_suggestion);
    } catch (err) {
      alert("AI Error");
    }
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>AI Smart Task Manager</h2>

      <input
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />
      <br /><br />

      <input
        placeholder="Password"
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />
      <br /><br />

      <button onClick={login}>Login</button>
      <br /><br />

      <button onClick={getAiSuggestion}>Get AI Suggestion</button>

      <pre>{aiResponse}</pre>
    </div>
  );
}

export default App;
