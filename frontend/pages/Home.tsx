import { useState } from "react";
import { executeGoal } from "../src/services/api";

export default function Home() {
  const [goal, setGoal] = useState("");
  const [status, setStatus] = useState("Waiting...");
  const [result, setResult] = useState("");

  async function execute() {
    try {
      setStatus("Executing...");

      const response = await executeGoal({
        goal,
      });

      setStatus(response.status);
      setResult(response.result);
    } catch {
      setStatus("Execution failed.");
    }
  }

  return (
    <main
      style={{
        maxWidth: 900,
        margin: "0 auto",
        padding: 40,
      }}
    >
      <h1>🌬️ Vayu</h1>

      <textarea
        rows={6}
        value={goal}
        onChange={(e) => setGoal(e.target.value)}
        style={{ width: "100%" }}
      />

      <br />
      <br />

      <button onClick={execute}>
        Execute
      </button>

      <hr />

      <h3>Status</h3>

      <p>{status}</p>

      <h3>Result</h3>

      <p>{result}</p>
    </main>
  );
}
