import random

# ----- Constants -----
ALERT_THRESHOLD = 3
CRITICAL_ALERT_LIMIT = 2
INTERVALS = 10

# ----- Variables -----
consecutive_alerts = 0
critical_risk_flag = False
soil_moisture_history = []

# ----- Functions -----
def simulate_sensor_input():
    return {
        "temperature": random.uniform(25, 40),
        "humidity": random.uniform(20, 60),
        "light": random.randint(100, 1300),
        "soil_moisture": random.uniform(20, 80),
        "co2": random.randint(800, 1500)
    }

def control_watering(temp, humidity, light, soil_moisture):
    if soil_moisture < 35 and (humidity < 40 or temp > 30):
        return "Watering initiated (low moisture + hot/dry)"
    elif 35 <= soil_moisture <= 50 and temp > 35:
        return "Light watering (medium moisture + very hot)"
    elif soil_moisture > 70:
        return "Skip watering (soil too wet)"
    elif light > 1100:
        return "Watering due to high light intensity"
    else:
        return "No watering needed"

def control_shading(light):
    match light:
        case l if l < 300:
            return "Open shades (very low light)"
        case l if 300 <= l <= 800:
            return "No action (moderate light)"
        case l if 801 <= l <= 1000:
            return "Close partially (high light)"
        case _:
            return "Close fully (very high light)"

def generate_alerts(temp, humidity, co2, soil_moisture):
    risks = 0
    if temp > 36:
        risks += 1
    if humidity < 25:
        risks += 1
    if co2 > 1200:
        risks += 1
    if soil_moisture < 30:
        risks += 1
    return risks >= ALERT_THRESHOLD

def recommend_watering_schedule():
    if not soil_moisture_history:
        return "No data"
    avg = sum(soil_moisture_history) / len(soil_moisture_history)
    if avg < 40:
        return "Increase watering frequency"
    elif avg > 65:
        return "Reduce watering frequency"
    else:
        return "Maintain current schedule"

# ----- Main Simulation Loop -----
for interval in range(1, INTERVALS + 1):
    print(f"\n[Interval {interval}]")

    data = simulate_sensor_input()
    soil_moisture_history.append(data["soil_moisture"])

    watering = control_watering(data["temperature"], data["humidity"], data["light"], data["soil_moisture"])
    shading = control_shading(data["light"])
    alert_triggered = generate_alerts(data["temperature"], data["humidity"], data["co2"], data["soil_moisture"])

    if alert_triggered:
        consecutive_alerts += 1
    else:
        consecutive_alerts = 0

    critical_risk_flag = consecutive_alerts > CRITICAL_ALERT_LIMIT

    print(f"Sensors => Temp: {data['temperature']:.1f}°C | Humidity: {data['humidity']:.1f}% | Light: {data['light']} lux")
    print(f"           Soil Moisture: {data['soil_moisture']:.1f}% | CO₂: {data['co2']} ppm")
    print(f"Decision => Watering: {watering} | Shading: {shading}")
    print(f"Alert => {'ALERT TRIGGERED' if alert_triggered else 'No alert'} | Critical Risk: {'YES' if critical_risk_flag else 'NO'}")
    print(f"AI Dashboard Recommendation => {recommend_watering_schedule()}")
