"""
claim_engine.py

ULTRA Claim Engine (Clean Final Version)
"""

from dataclasses import dataclass
import uuid
import time

from ml_model.ml_model import predict_ml
# =========================================================
# 📦 DOMAIN MODELS
# =========================================================

@dataclass
class Policy:
    user_id: str
    active: bool
    coverage_amount: int


@dataclass
class Claim:
    claim_id: str
    event_type: str
    status: str
    payout: int
    fraud_flag: bool
    risk_score: float
    fraud_score: float
    reason: str


# =========================================================
# 🧠 POLICY SERVICE
# =========================================================

class PolicyService:

    def get_policy(self, user_id: str) -> Policy:
        return Policy(user_id, True, 1000)

    def validate(self, policy: Policy):
        if not policy.active:
            return False, "Policy inactive"
        return True, "Policy valid"


# =========================================================
# 📊 RISK ENGINE
# =========================================================

class RiskEngine:

    def calculate(self, event):

        severity_weight = {
            "LOW": 0.3,
            "MEDIUM": 0.6,
            "HIGH": 1.0
        }

        score = severity_weight.get(event.severity, 0)

        if event.value > 80:
            score += 0.2

        return min(score, 1.0)


# =========================================================
# 🚨 FRAUD ENGINE
# =========================================================

class FraudEngine:

    def __init__(self):
        self.recent_events = {}

    def calculate_score(self, event):

        score = 0.0
        key = f"{event.event_type}_{event.location}"
        now = time.time()

        # duplicate detection
        if key in self.recent_events:
            if now - self.recent_events[key] < 5:
                score += 0.7

        self.recent_events[key] = now

        # unrealistic data
        if event.event_type == "HEAVY_RAIN" and event.value > 500:
            score += 1.0

        return min(score, 1.0)

    def is_fraud(self, score):
        return score > 0.8


# =========================================================
# 💰 PAYOUT ENGINE (FIXED 🔥)
# =========================================================

class PayoutEngine:

    BASE = {
        "LOW": 200,
        "MEDIUM": 500,
        "HIGH": 1000
    }

    def calculate(self, event, policy, risk_score):

        base = self.BASE.get(event.severity, 0)

        multiplier = 1 + (risk_score * 0.5)

        # ✅ CLEAN ROUNDING
        payout = int(round((base * multiplier) / 50) * 50)

        return min(payout, policy.coverage_amount)


# =========================================================
# 🚀 CLAIM ENGINE ULTRA
# =========================================================

class ClaimEngine:

    def __init__(self):
        self.policy_service = PolicyService()
        self.risk_engine = RiskEngine()
        self.fraud_engine = FraudEngine()
        self.payout_engine = PayoutEngine()

    def process_claim(self, event, user_id="U123") -> Claim:

        claim_id = str(uuid.uuid4())

        # STEP 1: POLICY VALIDATION
        policy = self.policy_service.get_policy(user_id)
        valid, msg = self.policy_service.validate(policy)

        if not valid:
            return Claim(claim_id, event.event_type,
                         "REJECTED", 0, False, 0, 0, msg)

        # STEP 2: RISK SCORE
        risk_score = self.risk_engine.calculate(event)

        # STEP 3: FRAUD SCORE
        fraud_score = self.fraud_engine.calculate_score(event)

        if self.fraud_engine.is_fraud(fraud_score):
            return Claim(claim_id, event.event_type,
                         "REJECTED", 0, True,
                         risk_score, fraud_score,
                         "Fraud suspected")

        # STEP 4: PAYOUT
        payout = self.payout_engine.calculate(event, policy, risk_score)

        # STEP 5: APPROVAL
        return Claim(
            claim_id,
            event.event_type,
            "APPROVED",
            payout,
            False,
            risk_score,
            fraud_score,
            "Valid parametric claim"
        )