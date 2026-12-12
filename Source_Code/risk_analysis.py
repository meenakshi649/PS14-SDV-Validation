import pandas as pd


def calculate_risk():

    data = {
        "Fault": [
            "LOW VOLTAGE",
            "HIGH VOLTAGE",
            "OVERHEATING",
            "NORMAL"
        ],
        "Severity": [8, 9, 10, 1],
        "Occurrence": [5, 4, 6, 1],
        "Detection Difficulty": [4, 5, 7, 1]
    }

    df = pd.DataFrame(data)

    df["Risk Priority Number"] = (
        df["Severity"] *
        df["Occurrence"] *
        df["Detection Difficulty"]
    )

    df["Priority"] = df["Risk Priority Number"].apply(
        lambda x: "HIGH" if x >= 200
        else "MEDIUM" if x >= 100
        else "LOW"
    )

    return df


if __name__ == "__main__":

    result = calculate_risk()

    print("RISK-BASED TEST PRIORITISATION")
    print(result.to_string(index=False))

    print("\nPriority Summary:")
    print(result["Priority"].value_counts())