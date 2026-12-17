def calculate_bmi(weight, height):
    """Calculate BMI using weight in kg and height in metres."""
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive.")

    return weight / (height ** 2)


def classify_bmi(bmi):
    """Provide a basic BMI category."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def monitor_growth(name, age, gender, weight, height):
    """Generate a basic growth monitoring record."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")

    if age < 0 or age > 72:
        raise ValueError("Age must be between 0 and 72 months.")

    bmi = calculate_bmi(weight, height)

    return {
        "name": name,
        "age_months": age,
        "gender": gender,
        "weight_kg": weight,
        "height_m": height,
        "bmi": round(bmi, 2),
        "bmi_category": classify_bmi(bmi)
    }


if __name__ == "__main__":
    record = monitor_growth(
        "Child 1", 36, "Female", 12, 0.90
    )

    print("INTELLIGENT GROWTH MONITORING SYSTEM")
    for key, value in record.items():
        print(f"{key}: {value}")
