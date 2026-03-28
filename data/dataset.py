
import csv
import random


# ==============================
# CONFIGURATION
# ==============================

LOCATIONS = [
    "Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata",
    "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Surat", "Nagpur", "Indore", "Bhopal", "Patna", "Goa"
]

TOTAL_ROWS = 10000


# ==============================
# HELPER FUNCTIONS
# ==============================

def generate_base_conditions():
    return {
        "rainfall": random.uniform(0, 120),
        "aqi": random.randint(50, 500),
        "temperature": random.uniform(20, 48),
        "flood_risk": random.uniform(0, 1),
        "zone_risk": random.uniform(0, 1),
        "wind": random.uniform(0, 60),
        "curfew": 0
    }


def apply_extreme_event(data):
    data["rainfall"] = random.uniform(80, 120)
    data["aqi"] = random.randint(350, 500)
    data["temperature"] = random.uniform(42, 48)
    data["flood_risk"] = random.uniform(0.7, 1)
    data["wind"] = random.uniform(30, 60)


def apply_pollution_spike(data):
    data["aqi"] = random.randint(400, 500)


def apply_heatwave(data):
    data["temperature"] = random.uniform(42, 48)


def apply_flood_zone(data):
    data["flood_risk"] = random.uniform(0.7, 1)


def apply_curfew(data):
    data["curfew"] = 1


def round_values(data):
    data["rainfall"] = round(data["rainfall"], 2)
    data["temperature"] = round(data["temperature"], 2)
    data["flood_risk"] = round(data["flood_risk"], 2)
    data["zone_risk"] = round(data["zone_risk"], 2)
    data["wind"] = round(data["wind"], 2)
    return data


# ==============================
# MAIN DATA GENERATION
# ==============================

def generate_row():
    data = generate_base_conditions()

    # Event probabilities
    event_roll = random.random()

    if event_roll < 0.10:
        apply_extreme_event(data)

    elif event_roll < 0.20:
        apply_pollution_spike(data)

    elif event_roll < 0.30:
        apply_heatwave(data)

    elif event_roll < 0.40:
        apply_flood_zone(data)

    # Curfew (separate probability)
    if random.random() < 0.05:
        apply_curfew(data)

    data = round_values(data)

    return {
        "location": random.choice(LOCATIONS),
        **data
    }


# ==============================
# CSV WRITER
# ==============================

def generate_dataset(file_name="dataset_10000.csv", rows=TOTAL_ROWS):
    fieldnames = [
        "location",
        "rainfall",
        "aqi",
        "temperature",
        "flood_risk",
        "zone_risk",
        "wind",
        "curfew"
    ]

    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for _ in range(rows):
            writer.writerow(generate_row())

    print(f"✅ Dataset created: {file_name} ({rows} rows)")


# ==============================
# ENTRY POINT
# ==============================

if __name__ == "__main__":
    generate_dataset()