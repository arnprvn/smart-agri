def analyze_soil(data: dict) -> dict:
    ph = data["ph"]
    if ph < 5.5:
        ph_status = "Acidic"
    elif ph <= 7.5:
        ph_status = "Near-neutral"
    else:
        ph_status = "Alkaline"
    return {
        "input": data,
        "ph_status": ph_status,
        "nutrient_values": {
            "nitrogen": data["nitrogen"],
            "phosphorus": data["phosphorus"],
            "potassium": data["potassium"],
        },
        "notes": [
            "NPK values are shown as entered; interpret them using the soil-test method and units.",
            "pH category is a broad screening indicator, not a complete soil fertility diagnosis.",
            "Use a local laboratory soil test for crop-specific decisions."
        ]
    }
