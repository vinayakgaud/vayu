import { useState } from "react";
import { executeGoal } from "../src/services/api";

export default function Home() {
  const [goal, setGoal] = useState("");

  const [status, setStatus] = useState("Idle");

  const [result, setResult] = useState("");

  async function execute() {
    try {
      setStatus("Planning...");

      const response = await executeGoal({ goal });

      console.log("API Response:", response);

      setStatus(response.status);

      setResult(JSON.stringify(response, null, 2));
    } catch (error) {
      console.error(error);
      setStatus("Failed");
    }
  }

  return (
    <div className="min-h-screen bg-zinc-950 text-white">

      <div className="mx-auto max-w-5xl p-10">

        <h1 className="text-5xl font-black">
          🌬️ Vayu
        </h1>

        <p className="mt-3 text-zinc-400 text-lg">
          Autonomous Agent Runtime
        </p>

        <div className="mt-10 rounded-2xl bg-zinc-900 border border-zinc-800 p-6">

          <textarea
            value={goal}
            onChange={(e) => setGoal(e.target.value)}
            placeholder="Tell today's weather and should I carry an umbrella?"
            className="w-full h-44 rounded-xl bg-zinc-950 border border-zinc-700 p-4 resize-none outline-none"
          />

          <button
            onClick={execute}
            className="mt-5 w-full rounded-xl bg-blue-600 py-3 text-lg font-semibold hover:bg-blue-500 transition"
          >
            Execute Goal
          </button>

        </div>

        <div className="grid grid-cols-2 gap-6 mt-10">

          <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6">

            <h2 className="text-xl font-bold">
              Runtime
            </h2>

            <div className="mt-6 space-y-4">

              <div>🧠 Planning</div>

              <div>🛠 Selecting Tool</div>

              <div>⚡ Executing</div>

              <div>🔁 Reflection</div>

            </div>

            <div className="mt-8 rounded-lg bg-zinc-950 p-4">

              <span className="font-semibold">
                Status:
              </span>

              <div className="mt-2 text-green-400">
                {status}
              </div>

            </div>

          </div>

          <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6">

            <h2 className="text-xl font-bold">
              Result
            </h2>

            <pre className="mt-5 whitespace-pre-wrap text-sm text-zinc-300">
              {result || "No execution yet."}
            </pre>

          </div>

        </div>

      </div>

    </div>
  );
}
