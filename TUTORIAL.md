# GenLayer Intro Tutorial: From Zero to First dApp

This is a hands-on tutorial for newcomers to GenLayer. You will build and run a simple escrow dApp end to end.

## Learning Goals

By the end, you should be able to:
- Explain Optimistic Democracy Consensus in practical terms
- Apply the Equivalence Principle while writing contract logic
- Run GenLayer Studio locally
- Build a Python Intelligent Contract
- Connect a frontend through `genlayer-js`

## Prerequisites

- Python 3.10+
- Node.js 18+
- npm

## Module 1: Understand the New Concepts

### Optimistic Democracy Consensus

In GenLayer, validators simulate your transaction. If they reach equivalent outcomes, finality is fast. If they disagree, the protocol resolves with democratic mechanisms.

Practical takeaway:
- Your code must be written so different validators arrive at the same transition for the same input.

### Equivalence Principle

Equivalent outcomes matter more than byte-identical execution traces.

Practical takeaway:
- Favor explicit role checks and strict state guards.
- Avoid non-deterministic behavior and ambiguous branching.

## Module 2: Start Studio

```bash
python -m spark.cli up
```

Keep it running while you test the frontend and contract interactions.

## Module 3: Read the Contract

File: `contracts/escrow.py`

You will see:
- Constructor validations (`seller`, `arbiter`, `amount`)
- Role-based actions (`buyer`, `seller`, `arbiter`)
- Deterministic states (`funded`, `delivered`, `disputed`, `resolved`)

Checkpoint:
- Confirm you understand who can call each method and why.

## Module 4: Run Frontend

```bash
cd frontend
npm install
npm start
```

If needed, set:

```bash
REACT_APP_GENLAYER_RPC=http://localhost:3000
```

Frontend file: `frontend/src/App.js`

You can:
- Deploy escrow
- Deposit funds
- Mark delivery
- Approve payout
- Raise dispute
- Resolve dispute by selecting winner address

Checkpoint:
- Complete one success path and one dispute path.

## Module 5: Run Tests

```bash
pytest -q
```

Tests file: `tests/test_escrow.py`

The suite covers:
- Happy path payout
- Unauthorized action failures
- Arbiter-only resolution
- Constructor validation

Checkpoint:
- Make one intentional logic change and observe a test fail, then fix it.

## Module 6: Build Your Next Project

Use this scaffold to build:
- Subjective event oracle settlement
- P2P social bets
- Milestone-based bounty payouts
- Community moderation with dispute escalation

## Common Pitfalls

- Missing role restrictions around payout methods
- Allowing transitions after `resolved == True`
- Frontend not validating transaction amount before calls
- Writing logic that can diverge across validators

## Recommended Submission Format

For the Builders Program:
1. Publish a multi-part article from this tutorial flow
2. Include diagrams of the escrow state machine
3. Attach a 3-5 minute walkthrough video of both happy/dispute paths
