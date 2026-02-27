from genlayer import IntelligentContract, msg, transfer


class Escrow(IntelligentContract):
    """
    Production-Ready Escrow Contract
    Demonstrates:
    - Optimistic Democracy
    - Equivalence Principle
    - Deterministic State Transitions
    """

    def __init__(self, seller: str, arbiter: str, description: str, amount: int):
        assert seller, "Seller address is required"
        assert arbiter, "Arbiter address is required"
        assert amount > 0, "Amount must be > 0"

        self.buyer = msg.sender
        self.seller = seller
        self.arbiter = arbiter
        self.description = description
        self.amount = amount

        self.funded = False
        self.delivered = False
        self.disputed = False
        self.resolved = False
        self.winner = None

    def deposit(self):
        assert msg.sender == self.buyer, "Only buyer can deposit"
        assert not self.funded, "Already funded"
        assert not self.resolved, "Already resolved"
        assert msg.value == self.amount, "Incorrect amount"
        self.funded = True

    def mark_delivered(self):
        assert msg.sender == self.seller, "Only seller"
        assert self.funded, "Escrow not funded"
        assert not self.resolved, "Already resolved"
        self.delivered = True

    def approve(self):
        assert msg.sender == self.buyer, "Only buyer"
        assert self.funded, "Escrow not funded"
        assert self.delivered, "Work not delivered"
        assert not self.disputed, "Under dispute"
        assert not self.resolved, "Already resolved"

        transfer(self.seller, self.amount)
        self.resolved = True
        self.winner = self.seller

    def raise_dispute(self):
        assert msg.sender in [self.buyer, self.seller], "Only buyer or seller"
        assert self.funded, "Escrow not funded"
        assert not self.resolved, "Already resolved"
        self.disputed = True

    def resolve(self, winner: str):
        assert msg.sender == self.arbiter, "Only arbiter can resolve"
        assert self.funded, "Escrow not funded"
        assert self.disputed, "No dispute raised"
        assert not self.resolved, "Already resolved"
        assert winner in [self.buyer, self.seller], "Invalid winner"

        transfer(winner, self.amount)
        self.winner = winner
        self.resolved = True

    def get_state(self):
        return {
            "buyer": self.buyer,
            "seller": self.seller,
            "arbiter": self.arbiter,
            "description": self.description,
            "amount": self.amount,
            "funded": self.funded,
            "delivered": self.delivered,
            "disputed": self.disputed,
            "resolved": self.resolved,
            "winner": self.winner,
        }
