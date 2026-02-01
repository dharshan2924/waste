import React, { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://localhost:5000/classify", {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    setResult(data.result || "Error classifying image");
  };

  return (
    <div className="App">
      <h1>♻️ Waste Classification System</h1>
      <form onSubmit={handleUpload}>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
          required
        />
        <button type="submit">Classify Waste</button>
      </form>
      {result && <div className="result">{result}</div>}
    </div>
  );
}

export default App;
