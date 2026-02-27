import importlib.util
import pathlib
import sys
import types


class FakeMsg:
    def __init__(self):
        self.sender = ""
        self.value = 0


def load_contract():
    msg = FakeMsg()
    transfers = []

    def fake_transfer(to, amount):
        transfers.append((to, amount))

    fake_genlayer = types.ModuleType("genlayer")
    fake_genlayer.IntelligentContract = object
    fake_genlayer.msg = msg
    fake_genlayer.transfer = fake_transfer
    sys.modules["genlayer"] = fake_genlayer

    path = pathlib.Path(__file__).resolve().parents[1] / "contracts" / "escrow.py"
    spec = importlib.util.spec_from_file_location("escrow_contract", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module.Escrow, msg, transfers


def deploy_default():
    Escrow, msg, transfers = load_contract()
    msg.sender = "buyer"
    msg.value = 0
    escrow = Escrow("seller", "arbiter", "Design landing page", 100)
    return escrow, msg, transfers


def test_happy_path_buyer_approves():
    escrow, msg, transfers = deploy_default()

    msg.sender = "buyer"
    msg.value = 100
    escrow.deposit()

    msg.sender = "seller"
    msg.value = 0
    escrow.mark_delivered()

    msg.sender = "buyer"
    escrow.approve()

    assert escrow.resolved is True
    assert escrow.winner == "seller"
    assert transfers == [("seller", 100)]


def test_only_buyer_can_deposit():
    escrow, msg, _ = deploy_default()
    msg.sender = "attacker"
    msg.value = 100

    try:
        escrow.deposit()
        assert False, "Expected authorization failure"
    except AssertionError as exc:
        assert str(exc) == "Only buyer can deposit"


def test_dispute_requires_arbiter_for_resolution():
    escrow, msg, transfers = deploy_default()

    msg.sender = "buyer"
    msg.value = 100
    escrow.deposit()

    msg.sender = "buyer"
    escrow.raise_dispute()

    msg.sender = "seller"
    try:
        escrow.resolve("seller")
        assert False, "Expected authorization failure"
    except AssertionError as exc:
        assert str(exc) == "Only arbiter can resolve"

    msg.sender = "arbiter"
    escrow.resolve("buyer")

    assert escrow.resolved is True
    assert escrow.winner == "buyer"
    assert transfers == [("buyer", 100)]


def test_constructor_rejects_invalid_amount():
    Escrow, msg, _ = load_contract()
    msg.sender = "buyer"
    msg.value = 0

    try:
        Escrow("seller", "arbiter", "Bad amount", 0)
        assert False, "Expected validation failure"
    except AssertionError as exc:
        assert str(exc) == "Amount must be > 0"


def test_constructor_rejects_missing_seller_and_arbiter():
    Escrow, msg, _ = load_contract()
    msg.sender = "buyer"
    msg.value = 0

    try:
        Escrow("", "arbiter", "Missing seller", 100)
        assert False, "Expected validation failure"
    except AssertionError as exc:
        assert str(exc) == "Seller address is required"

    try:
        Escrow("seller", "", "Missing arbiter", 100)
        assert False, "Expected validation failure"
    except AssertionError as exc:
        assert str(exc) == "Arbiter address is required"


def test_deposit_rejects_incorrect_amount():
    escrow, msg, _ = deploy_default()
    msg.sender = "buyer"
    msg.value = 99

    try:
        escrow.deposit()
        assert False, "Expected validation failure"
    except AssertionError as exc:
        assert str(exc) == "Incorrect amount"


def test_mark_delivered_requires_funding_first():
    escrow, msg, _ = deploy_default()
    msg.sender = "seller"
    msg.value = 0

    try:
        escrow.mark_delivered()
        assert False, "Expected state validation failure"
    except AssertionError as exc:
        assert str(exc) == "Escrow not funded"


def test_approve_requires_delivery_first():
    escrow, msg, _ = deploy_default()

    msg.sender = "buyer"
    msg.value = 100
    escrow.deposit()

    msg.sender = "buyer"
    try:
        escrow.approve()
        assert False, "Expected state validation failure"
    except AssertionError as exc:
        assert str(exc) == "Work not delivered"


def test_resolve_rejects_invalid_winner():
    escrow, msg, _ = deploy_default()

    msg.sender = "buyer"
    msg.value = 100
    escrow.deposit()

    msg.sender = "buyer"
    escrow.raise_dispute()

    msg.sender = "arbiter"
    try:
        escrow.resolve("attacker")
        assert False, "Expected validation failure"
    except AssertionError as exc:
        assert str(exc) == "Invalid winner"


def test_actions_rejected_after_resolution():
    escrow, msg, _ = deploy_default()

    msg.sender = "buyer"
    msg.value = 100
    escrow.deposit()

    msg.sender = "seller"
    escrow.mark_delivered()

    msg.sender = "buyer"
    escrow.approve()

    msg.sender = "buyer"
    try:
        escrow.deposit()
        assert False, "Expected resolved-state failure"
    except AssertionError as exc:
        assert str(exc) == "Already funded"

    msg.sender = "seller"
    try:
        escrow.mark_delivered()
        assert False, "Expected resolved-state failure"
    except AssertionError as exc:
        assert str(exc) == "Already resolved"

    msg.sender = "buyer"
    try:
        escrow.approve()
        assert False, "Expected resolved-state failure"
    except AssertionError as exc:
        assert str(exc) == "Already resolved"
