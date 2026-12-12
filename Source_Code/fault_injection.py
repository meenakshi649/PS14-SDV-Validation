
import pandas as pd

def inject_faults():

    data = {
        "Voltage": [380, 300, 420, 370],
        "Temperature": [30, 35, 32, 60],
        "Current": [40, 50, 45, 70],
        "SOC": [80, 70, 60, 50]
    }

    df = pd.DataFrame(data)

    df["Fault"] = "NORMAL"

    df.loc[df["Voltage"] < 320, "Fault"] = "LOW VOLTAGE"

    df.loc[df["Voltage"] > 410, "Fault"] = "HIGH VOLTAGE"

    df.loc[df["Temperature"] > 45, "Fault"] = "OVERHEATING"

    return df


if __name__ == "__main__":

    result = inject_faults()

    print("FAULT INJECTION RESULTS")
    print(result.to_string(index=False))

    print("\nFault Summary:")
    print(result["Fault"].value_counts())
