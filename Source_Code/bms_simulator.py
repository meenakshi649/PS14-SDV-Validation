
import pandas as pd
import numpy as np

def generate_battery_data(samples=100):
    np.random.seed(42)

    data = {
        "Voltage": np.random.uniform(300, 420, samples),
        "Current": np.random.uniform(10, 100, samples),
        "Temperature": np.random.uniform(20, 55, samples),
        "SOC": np.random.uniform(10, 100, samples)
    }

    df = pd.DataFrame(data)

    df["Status"] = np.where(
        (df["Temperature"] > 45) |
        (df["Voltage"] < 320) |
        (df["Voltage"] > 410),
        "FAULT",
        "NORMAL"
    )

    return df


if __name__ == "__main__":
    battery = generate_battery_data()

    print("BATTERY MANAGEMENT SYSTEM")
    print(battery.head(10))

    print("\nStatus Summary:")
    print(battery["Status"].value_counts())
