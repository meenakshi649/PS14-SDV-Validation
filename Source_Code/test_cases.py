
import unittest
from bms_simulator import generate_battery_data


class TestBatterySystem(unittest.TestCase):

    def test_data_generation(self):
        df = generate_battery_data(100)
        self.assertEqual(len(df), 100)

    def test_required_columns(self):
        df = generate_battery_data(100)

        required = [
            "Voltage",
            "Current",
            "Temperature",
            "SOC",
            "Status"
        ]

        for column in required:
            self.assertIn(column, df.columns)

    def test_status_values(self):
        df = generate_battery_data(100)

        for status in df["Status"]:
            self.assertIn(status, ["NORMAL", "FAULT"])

    def test_fault_detection(self):
        df = generate_battery_data(100)

        for _, row in df.iterrows():
            if (row["Temperature"] > 45 or
                row["Voltage"] < 320 or
                row["Voltage"] > 410):

                self.assertEqual(row["Status"], "FAULT")


if __name__ == "__main__":
    unittest.main()
