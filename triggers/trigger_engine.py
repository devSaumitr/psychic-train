"""
trigger_engine.py

ELITE Trigger Engine (Hackathon + Production Ready)

Features:
- Rule Engine Pattern
- Domain-driven design
- Configurable triggers
- Severity classification
- Explainable outputs
- Demo-ready claim simulation
- Scalable & extensible

Author: Senior Backend Engineer
"""

from dataclasses import dataclass
from typing import Dict, List, Callable, Any
import uuid
from datetime import datetime
import logging

# =========================================================
# 🔍 LOGGING (OBSERVABILITY)
# =========================================================

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger("TriggerEngine")


# =========================================================
# 📦 DOMAIN MODELS
# =========================================================

@dataclass(frozen=True)
class TriggerEvent:
    event_id: str
    event_type: str
    severity: str
    metric: str
    value: float
    threshold: float
    location: str
    timestamp: str
    reason: str


@dataclass(frozen=True)
class TriggerRule:
    name: str
    field: str
    threshold: float
    comparator: Callable[[float, float], bool]
    severity_bands: Dict[str, float]
    message: str


# =========================================================
# ⚙️ COMPARATORS
# =========================================================

def greater_than(a, b): return a > b
def equals(a, b): return a == b


# =========================================================
# 🧠 RULE REGISTRY (EASY TO EXTEND)
# =========================================================

RULES: List[TriggerRule] = [
    TriggerRule("HEAVY_RAIN", "rainfall", 50, greater_than,
                {"LOW": 50, "MEDIUM": 70, "HIGH": 100},
                "Heavy rainfall detected"),

    TriggerRule("AQI_SPIKE", "aqi", 300, greater_than,
                {"LOW": 300, "MEDIUM": 400, "HIGH": 500},
                "Hazardous air quality"),

    TriggerRule("HEATWAVE", "temperature", 40, greater_than,
                {"LOW": 40, "MEDIUM": 45, "HIGH": 48},
                "Extreme heatwave conditions"),

    TriggerRule("FLOOD", "flood_risk", 0.6, greater_than,
                {"LOW": 0.6, "MEDIUM": 0.75, "HIGH": 0.9},
                "Flood risk is high"),

    TriggerRule("CURFEW", "curfew", 1, equals,
                {"LOW": 1, "MEDIUM": 1, "HIGH": 1},
                "Curfew imposed")
]


# =========================================================
# 🧪 VALIDATION LAYER
# =========================================================

class DataValidator:

    REQUIRED_FIELDS = [
        "location", "rainfall", "aqi",
        "temperature", "flood_risk", "curfew"
    ]

    @staticmethod
    def validate(data: Dict[str, Any]):
        for field in DataValidator.REQUIRED_FIELDS:
            if field not in data:
                raise ValueError(f"Missing field: {field}")

            if field != "location" and not isinstance(data[field], (int, float)):
                raise TypeError(f"{field} must be numeric")


# =========================================================
# 📊 SEVERITY ENGINE
# =========================================================

class SeverityEngine:

    @staticmethod
    def classify(value: float, bands: Dict[str, float]) -> str:
        if value >= bands["HIGH"]:
            return "HIGH"
        elif value >= bands["MEDIUM"]:
            return "MEDIUM"
        return "LOW"


# =========================================================
# 🧱 EVENT FACTORY
# =========================================================

class EventFactory:

    @staticmethod
    def build(rule: TriggerRule, value: float, location: str) -> TriggerEvent:
        severity = SeverityEngine.classify(value, rule.severity_bands)

        return TriggerEvent(
            event_id=str(uuid.uuid4()),
            event_type=rule.name,
            severity=severity,
            metric=rule.field,
            value=value,
            threshold=rule.threshold,
            location=location,
            timestamp=datetime.utcnow().isoformat(),
            reason=f"{rule.message} (value={value}, threshold={rule.threshold})"
        )


# =========================================================
# 🚀 CORE ENGINE
# =========================================================

class TriggerEngine:

    def __init__(self, rules: List[TriggerRule]):
        self.rules = rules

    def process(self, data: Dict[str, Any]) -> List[TriggerEvent]:
        DataValidator.validate(data)

        location = data.get("location", "UNKNOWN")
        triggered_events: List[TriggerEvent] = []

        for rule in self.rules:
            value = data.get(rule.field)

            try:
                if rule.comparator(value, rule.threshold):

                    event = EventFactory.build(rule, value, location)

                    logger.info(
                        f"[TRIGGER] {event.event_type} | "
                        f"{event.severity} | {location}"
                    )

                    triggered_events.append(event)

            except Exception as e:
                logger.error(f"[ERROR] Rule={rule.name} | {str(e)}")

        return triggered_events


# =========================================================
# 🎯 DEMO HELPERS (VERY IMPORTANT)
# =========================================================

def event_to_dict(event: TriggerEvent) -> Dict:
    """
    Clean output for frontend / judges
    """
    return {
        "event_type": event.event_type,
        "severity": event.severity,
        "location": event.location,
        "reason": event.reason
    }


def simulate_claim(event: TriggerEvent) -> Dict:
    """
    Demo-only claim simulation
    """
    return {
        "claim_id": str(uuid.uuid4()),
        "event_type": event.event_type,
        "status": "APPROVED",
        "payout": 500,
        "message": f"Claim triggered due to {event.event_type}"
    }


# =========================================================
# 🧪 DEMO RUNNER
# =========================================================

if __name__ == "__main__":

    engine = TriggerEngine(RULES)

    sample_data = {
        "location": "Delhi",
        "rainfall": 95,
        "aqi": 420,
        "temperature": 46,
        "flood_risk": 0.85,
        "curfew": 1
    }

    events = engine.process(sample_data)

    print("\n🚨 EVENTS DETECTED:\n")
    for e in events:
        print(event_to_dict(e))

    print("\n💰 CLAIMS GENERATED:\n")
    for e in events:
        print(simulate_claim(e))