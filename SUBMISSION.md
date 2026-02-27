# GenLayer Builders Program Submission

## Project

**Title:** Zero to GenLayer: Escrow dApp Tutorial  
**Track:** Educational Resource / Hands-on Intro Tutorial  
**Format:** Written tutorial + runnable codebase + demo-ready flow

## Submission Goal

This project teaches newcomers how to build on GenLayer from zero through a practical dApp:
- Run GenLayer Studio locally
- Write a Python Intelligent Contract
- Build a frontend with `genlayer-js`
- Understand how Optimistic Democracy and the Equivalence Principle affect contract design

The tutorial project is intentionally opinionated toward deterministic state transitions and clear role-based permissions, so builders learn secure defaults from the start.

## Why This Project

Escrow is a compact but high-signal use case for GenLayer:
- It needs trust-minimized flows between buyer and seller.
- It includes subjective conflict handling (disputes).
- It demonstrates role-aware resolution logic without requiring a complex domain model.

This makes it ideal for first-time builders who need to quickly understand both GenLayer concepts and implementation patterns.

## GenLayer Concepts Demonstrated

### 1) Optimistic Democracy Consensus

How this tutorial maps to it:
- Contract actions are deterministic and explicit (`deposit`, `mark_delivered`, `approve`, `raise_dispute`, `resolve`).
- Invalid transitions fail with clear assertions.
- A dispute path exists and is resolved by a designated arbiter role.

Builder takeaway:
- Consensus quality improves when state transitions and permissions are precise and predictable.

### 2) Equivalence Principle

How this tutorial maps to it:
- Strict role checks (`buyer`, `seller`, `arbiter`) prevent ambiguous actor authority.
- State guards (`funded`, `disputed`, `resolved`) constrain valid execution paths.
- Winner selection is constrained to known participants (`buyer` or `seller`).

Builder takeaway:
- Write contracts so equivalent inputs produce equivalent outcomes across validators.

## What Was Built

### Intelligent Contract
- File: `contracts/escrow.py`
- Features:
  - Constructor validation for seller, arbiter, amount
  - Escrow lifecycle state machine
  - Arbiter-only dispute resolution
  - Read helper `get_state()`

### Frontend
- File: `frontend/src/App.js`
- Features:
  - Deploy with seller/arbiter/description/amount
  - Full action lifecycle from funding to dispute resolution
  - Input validation and busy-state prevention for double submits
  - Runtime status/error feedback from contract calls

### Tests
- File: `tests/test_escrow.py`
- Coverage:
  - Happy path payout
  - Authorization checks
  - Constructor validation
  - Invalid amount/winner checks
  - Invalid transition checks (before funding, before delivery, after resolution)

## Evidence of Correctness

Latest local test run:

```bash
python -m pytest -q
..........                                                               [100%]
10 passed in 0.09s
```

## Tutorial Artifacts Included

- Main tutorial narrative: `README.md`
- Step-by-step teaching format: `TUTORIAL.md`
- Runnable sample app and tests in this repository

## Demo Flow (for video)

1. Start GenLayer Studio
```bash
python -m spark.cli up
```
2. Start frontend
```bash
cd frontend
npm install
npm start
```
3. Demonstrate happy path:
- Deploy
- Deposit
- Mark delivered
- Approve
4. Demonstrate dispute path:
- Raise dispute
- Resolve by arbiter with selected winner

## Why This Is Useful for New Builders

- Uses one realistic use case instead of isolated snippets.
- Teaches security and determinism as first principles.
- Gives a minimal baseline builders can fork for their own dApps.
- Bridges contract code, frontend integration, and testing in one flow.

## Planned Extensions

- Event/log-based state history in UI
- Timeout/refund/cancellation branches
- Integration tests against live local Studio execution
- Pinned tested `genlayer-js` version for stricter reproducibility

## Repository Quick Map

- `contracts/escrow.py` - Intelligent Contract
- `frontend/src/App.js` - Frontend integration
- `tests/test_escrow.py` - Test suite
- `README.md` - Multi-part tutorial
- `TUTORIAL.md` - Modular workshop format
