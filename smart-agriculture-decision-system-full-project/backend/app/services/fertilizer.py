def recommend_fertilizer(data: dict) -> dict:
    # Educational screening only: no dose is prescribed because soil-test units,
    # crop stage, local recommendations and fertilizer formulations vary.
    levels = {}
    for nutrient in ("nitrogen", "phosphorus", "potassium"):
        value = data[nutrient]
        levels[nutrient] = "entered value is relatively low" if value < 40 else (
            "entered value is moderate" if value < 100 else "entered value is relatively high"
        )
    return {
        "crop": data["crop"],
        "soil_screening": levels,
        "guidance": "Use the soil-test report and state agricultural university package of practices to select fertilizer and dose.",
        "disclaimer": "This prototype does not calculate fertilizer dosage. Consult a qualified local agronomist before application."
    }
