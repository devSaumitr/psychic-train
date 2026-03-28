import math


def calculate_premium(data, prev_premium=30):
    """
    Final AI pricing function (non-linear + penalties + explainable)
    """

    # ==============================
    # INPUT
    # ==============================
    rainfall = float(data["rainfall"])
    aqi = float(data["aqi"])
    temperature = float(data["temperature"])
    flood_risk = float(data["flood_risk"])
    zone_risk = float(data["zone_risk"])
    wind = float(data["wind"])
    curfew = int(data["curfew"])

    # ==============================
    # NORMALIZATION
    # ==============================
    r = min(rainfall / 100, 1)
    a = min(aqi / 500, 1)
    t = min(max((temperature - 20) / 25, 0), 1)
    f = flood_risk
    z = zone_risk
    w = min(wind / 80, 1)
    c = curfew

    # ==============================
    # RISK
    # ==============================
    rain_impact = r ** 2
    aqi_impact = a ** 2
    temp_impact = t ** 2

    risk = (
        0.20 * rain_impact +
        0.15 * aqi_impact +
        0.15 * temp_impact +
        0.15 * f +
        0.10 * z +
        0.10 * w +
        0.10 * (r * f) +
        0.05 * (t * a)
    )

    # ==============================
    # PENALTIES
    # ==============================
    if aqi > 400:
        risk += 0.3
    if temperature > 45:
        risk += 0.3
    if rainfall > 80:
        risk += 0.4

    risk += 0.3 * c

    # ==============================
    # PRICING
    # ==============================
    premium = 20 + 30 * (1 - math.exp(-1.5 * risk))

    if risk < 0.3:
        premium -= 2
    elif risk > 1:
        premium += 3

    # 👉 DEMO MODE (no smoothing)
    final_premium = premium

    # 👉 Clamp
    final_premium = max(20, min(50, final_premium))

    # ==============================
    # OUTPUT
    # ==============================
    return {
        "risk_score": round(risk, 3),
        "premium": round(final_premium, 2),
        "factors": {
            "rainfall_impact": round(rain_impact, 2),
            "aqi_impact": round(aqi_impact, 2),
            "temperature_impact": round(temp_impact, 2),
            "flood_risk": round(f, 2),
            "zone_risk": round(z, 2),
            "wind": round(w, 2),
            "curfew": c
        }
    }