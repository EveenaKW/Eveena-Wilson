import { useState } from "react";
import "./App.css";

function App() {
  const [result, setResult] = useState("");

  const scanFace = async () => {
    setResult("🔍 Scanning Face...");

    try {
      const response = await fetch("http://127.0.0.1:8000/embedding");
      const data = await response.json();

      console.log(data);

      // -----------------------------
      // Success
      // -----------------------------
      if (data.status === "success") {
        setResult(`✅ ${data.message}`);
      }

      // -----------------------------
      // Trial Denied
      // -----------------------------
      else if (data.status === "denied") {
        setResult(
`❌ Trial Denied

You have already received a perfume sample.

Please Try Again After

${data.remaining_hours} Hours
${data.remaining_minutes} Minutes`
        );
      }

      // -----------------------------
      // Other Errors
      // -----------------------------
      else {
        setResult(`⚠️ ${data.message}`);
      }

    } catch (error) {
      console.error(error);
      setResult("❌ Backend Connection Failed");
    }
  };

  return (
    <div className="App">

      <h1>🌸 Perfume AI Vending Machine</h1>

      <button onClick={scanFace}>
        Scan Face
      </button>

      <h2
        style={{
          whiteSpace: "pre-line",
          marginTop: "30px"
        }}
      >
        {result}
      </h2>

    </div>
  );
}

export default App;