from premium_model import calculate_premium


def display_result(result):
    print("\n" + "=" * 40)
    print("🔥 INSURANCE ANALYSIS RESULT")
    print("=" * 40)

    print(f"📊 Risk Score : {result['risk_score']}")
    print(f"💰 Premium   : ₹{result['premium']}")

    print("\n🔍 Key Factors:")
    for key, value in result["factors"].items():
        print(f"   - {key}: {value}")

    print("=" * 40 + "\n")


# ==============================
# TEST SCENARIOS (VERY IMPORTANT)
# ==============================

normal = {
    "rainfall": 10,
    "aqi": 120,
    "temperature": 30,
    "flood_risk": 0.2,
    "zone_risk": 0.3,
    "wind": 10,
    "curfew": 0
}

rain = {
    "rainfall": 90,
    "aqi": 200,
    "temperature": 32,
    "flood_risk": 0.8,
    "zone_risk": 0.6,
    "wind": 25,
    "curfew": 0
}

extreme = {
    "rainfall": 100,
    "aqi": 450,
    "temperature": 46,
    "flood_risk": 0.9,
    "zone_risk": 0.8,
    "wind": 40,
    "curfew": 1
}


# RUN
display_result(calculate_premium(normal))
display_result(calculate_premium(rain))
display_result(calculate_premium(extreme))