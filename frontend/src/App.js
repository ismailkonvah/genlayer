import React, { useState } from "react";
import { GenLayerClient } from "genlayer-js";

const client = new GenLayerClient({
  rpcUrl: process.env.REACT_APP_GENLAYER_RPC || "http://localhost:3000"
});

function App() {
  const [contract, setContract] = useState(null);
  const [seller, setSeller] = useState("");
  const [arbiter, setArbiter] = useState("");
  const [description, setDescription] = useState("");
  const [amount, setAmount] = useState("");
  const [winner, setWinner] = useState("");
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState("Not deployed");

  function parseAmount() {
    const value = Number.parseInt(amount, 10);
    return Number.isFinite(value) && value > 0 ? value : null;
  }

  async function deploy() {
    const parsedAmount = parseAmount();
    if (!seller || !arbiter || !description || parsedAmount === null) {
      setStatus("Seller, arbiter, description and a valid amount are required.");
      return;
    }

    try {
      setBusy(true);
      const deployed = await client.deploy("Escrow", [
        seller,
        arbiter,
        description,
        parsedAmount
      ]);
      setContract(deployed);
      setWinner(seller);
      setStatus("Escrow deployed successfully.");
    } catch (err) {
      setStatus("Deployment failed: " + err.message);
    } finally {
      setBusy(false);
    }
  }

  async function callMethod(method, args = [], value = null, okMessage = null) {
    if (!contract) return setStatus("Deploy contract first.");
    try {
      setBusy(true);
      await contract.call(method, args, value ? { value } : {});
      setStatus(okMessage || method + " executed successfully.");
    } catch (err) {
      setStatus(method + " failed: " + err.message);
    } finally {
      setBusy(false);
    }
  }

  const parsedAmount = parseAmount();

  return (
    <div style={{ padding: 40, fontFamily: "Arial" }}>
      <h1>GenLayer Escrow (Production Demo)</h1>

      <h3>Create Escrow</h3>
      <input placeholder="Seller Address" onChange={e => setSeller(e.target.value)} />
      <br /><br />
      <input placeholder="Arbiter Address" onChange={e => setArbiter(e.target.value)} />
      <br /><br />
      <input placeholder="Description" onChange={e => setDescription(e.target.value)} />
      <br /><br />
      <input placeholder="Amount" type="number" onChange={e => setAmount(e.target.value)} />
      <br /><br />
      <button onClick={deploy} disabled={busy}>Deploy Escrow</button>

      <h3>Actions</h3>
      <button
        disabled={busy || parsedAmount === null}
        onClick={() => callMethod("deposit", [], parsedAmount, "Escrow funded successfully.")}
      >
        Deposit
      </button>
      <button disabled={busy} onClick={() => callMethod("mark_delivered")}>Mark Delivered</button>
      <button disabled={busy} onClick={() => callMethod("approve")}>Approve</button>
      <button disabled={busy} onClick={() => callMethod("raise_dispute")}>Raise Dispute</button>
      <br /><br />
      <input
        placeholder="Winner Address (Buyer or Seller)"
        value={winner}
        onChange={e => setWinner(e.target.value)}
      />
      <button disabled={busy || !winner} onClick={() => callMethod("resolve", [winner])}>
        Resolve Dispute
      </button>

      <h3>Status</h3>
      <p>{status}</p>
    </div>
  );
}

export default App;
