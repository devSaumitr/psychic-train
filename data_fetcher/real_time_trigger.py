"""
real_time_trigger.py

FINAL VERSION (Trigger + Claim Engine + Clean Output)
"""

from triggers.trigger_engine import (
    TriggerEngine,
    RULES,
    event_to_dict
)

from data_fetcher.data_fetcher import get_real_time_data
from claim_engine.claim_engine import ClaimEngine


# =========================================================
# 🎯 DISPLAY FUNCTION
# =========================================================

def display_results(data, events, claims, mode="SIMULATION"):

    print("\n🚀 REAL-TIME INSURANCE TRIGGER SYSTEM\n")
    print(f"📡 MODE: {mode}\n")

    print("📊 INPUT DATA:")
    print(f"Location      : {data['location']}")
    print(f"Rainfall      : {data['rainfall']} mm/hr")
    print(f"AQI           : {data['aqi']}")
    print(f"Temperature   : {data['temperature']} °C")
    print(f"Flood Risk    : {data['flood_risk']}")
    print(f"Curfew        : {'YES' if data['curfew'] == 1 else 'NO'}")

    print("\n" + "-"*55)

    print(f"\n🚨 EVENTS DETECTED ({len(events)}):\n")

    if not events:
        print("No disruptions detected.\n")
    else:
        for i, e in enumerate(events, 1):
            print(f"{i}. {e['event_type']} | Severity: {e['severity']}")
            print(f"   → {e['reason'].split(' (')[0]}\n")

    print("-"*55)

    print("\n💰 CLAIMS GENERATED:\n")

    if not claims:
        print("No claims generated.\n")
    else:
        for c in claims:
            print(f"✔ {c.status} | Event: {c.event_type} | ₹{c.payout}")

    print("\n" + "-"*55)
    print("\n✅ SYSTEM STATUS: FULLY AUTOMATED CLAIM PROCESSING\n")


# =========================================================
# 🚀 MAIN SYSTEM
# =========================================================

def run_system():

    engine = TriggerEngine(RULES)
    claim_engine = ClaimEngine()

    data, mode = get_real_time_data("Delhi")

    events = engine.process(data)

    clean_events = [event_to_dict(e) for e in events]

    claims = []
    for e in events:
        claims.append(claim_engine.process_claim(e))

    display_results(data, clean_events, claims, mode)


# =========================================================
# 🧪 RUN
# =========================================================

if __name__ == "__main__":
    run_system()