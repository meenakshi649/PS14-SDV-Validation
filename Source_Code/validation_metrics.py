
import pandas as pd
from bms_simulator import generate_battery_data


def calculate_validation_metrics():

    # Generate simulated battery sensor data
    df = generate_battery_data(100)

    total_tests = len(df)
    passed_tests = (df["Status"] == "NORMAL").sum()
    failed_tests = (df["Status"] == "FAULT").sum()

    pass_rate = (passed_tests / total_tests) * 100
    failure_rate = (failed_tests / total_tests) * 100

    metrics = {
        "Total Test Cases": total_tests,
        "Passed Test Cases": passed_tests,
        "Failed Test Cases": failed_tests,
        "Pass Rate (%)": round(pass_rate, 2),
        "Failure Rate (%)": round(failure_rate, 2)
    }

    return metrics


if __name__ == "__main__":

    results = calculate_validation_metrics()

    print("SOFTWARE DEFINED VEHICLE")
    print("VALIDATION METRICS")
    print("------------------------------")

    for metric, value in results.items():
        print(f"{metric}: {value}")

    print("------------------------------")
    print("Validation metrics calculated successfully.")
