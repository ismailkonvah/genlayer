# Zero to GenLayer in 90 Minutes

A practical, multi-part tutorial project for learning GenLayer by building a complete escrow dApp.

What you will build:
- A Python Intelligent Contract (`contracts/escrow.py`)
- A React frontend using `genlayer-js` (`frontend/src/App.js`)
- A test suite for core contract behavior (`tests/test_escrow.py`)

What you will learn:
- How GenLayer Studio fits your local workflow
- Optimistic Democracy and why deterministic code matters
- The Equivalence Principle and how to design for validator agreement
- End-to-end dApp flow from deploy to dispute resolution

## Tutorial Structure

### Part 1: Core Concepts First

GenLayer introduces two critical concepts:

1. Optimistic Democracy Consensus
- Validators independently simulate your contract call.
- If enough validators get equivalent outcomes, execution finalizes fast.
- If outcomes diverge, the network falls back to democratic resolution.

2. Equivalence Principle
- Your contract logic must lead validators to equivalent state transitions.
- Deterministic transitions are mandatory for smooth consensus.
- Avoid ambiguous, non-deterministic, or environment-dependent behavior.

This repo is intentionally designed around deterministic escrow transitions:
- `funded -> delivered -> approved`
- `funded -> disputed -> resolved`

## Part 2: Run GenLayer Studio

1. Start Studio:

```bash
python -m spark.cli up
```

2. Keep Studio running; it provides the local environment and RPC endpoint.

## Part 3: Contract Walkthrough (Python Intelligent Contract)

Open:
- `contracts/escrow.py`

Design decisions:
- `buyer` is auto-captured from deployer (`msg.sender`)
- `seller`, `arbiter`, and `amount` are validated at creation
- Only buyer can fund escrow
- Only seller can mark delivery
- Only buyer can approve payment
- Buyer or seller can raise a dispute
- Only arbiter can resolve disputes

Why this maps to GenLayer principles:
- Strict role checks prevent ambiguous authority.
- State guards (`not resolved`, `funded`, `disputed`) enforce deterministic flow.
- Winner selection is constrained to known parties (`buyer` or `seller`).

## Part 4: Frontend Walkthrough (`genlayer-js`)

Open:
- `frontend/src/App.js`

UI flow:
1. Enter seller, arbiter, description, and amount
2. Deploy `Escrow` contract
3. Run lifecycle actions:
- `deposit`
- `mark_delivered`
- `approve`
- `raise_dispute`
- `resolve`

Implementation notes:
- Input validation prevents invalid deploys/transactions.
- Busy state (`busy`) avoids double-submits.
- Errors are surfaced directly from contract call failures.

## Part 5: Testing the Contract

Open:
- `tests/test_escrow.py`

Included scenarios:
- Happy path payout to seller
- Authorization checks (`deposit`, `resolve`)
- Dispute path and arbiter-only resolution
- Constructor validation (`amount > 0`)

Run tests:

```bash
pytest -q
```

If `pytest` is missing:

```bash
pip install pytest
```

## Part 6: Run the Full Demo

1. Start Studio:

```bash
python -m spark.cli up
```

2. Start frontend:

```bash
cd frontend
npm install
npm start
```

3. Configure RPC in frontend environment (if needed):

```bash
REACT_APP_GENLAYER_RPC=http://localhost:3000
```

## What to Improve Next (for Production)

- Add event logs for all state transitions
- Add timeout-based refunds and cancellation flows
- Add richer frontend state display from `get_state`
- Add integration tests against a running Studio instance
- Pin a specific tested `genlayer-js` version once your environment is fixed

## Submission Positioning (Builders Program)

This tutorial is best submitted as:
- A written multi-part post (copy sections from this README)
- Plus a short demo video showing:
1. Contract deployment
2. Successful escrow completion
3. Dispute and arbiter resolution

That format demonstrates both educational quality and practical execution.
