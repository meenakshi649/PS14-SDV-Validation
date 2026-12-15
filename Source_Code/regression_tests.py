
import unittest
from bms_simulator import generate_battery_data


class TestBatteryRegression(unittest.TestCase):

    def test_sample_count(self):
        df = generate_battery_data(100)
        self.assertEqual(len(df), 100)

    def test_reproducible_data(self):
        df1 = generate_battery_data(100)
        df2 = generate_battery_data(100)

        self.assertTrue(df1.equals(df2))

    def test_sensor_value_ranges(self):
        df = generate_battery_data(100)

        self.assertTrue(df["Voltage"].between(300, 420).all())
        self.assertTrue(df["Current"].between(10, 100).all())
        self.assertTrue(df["Temperature"].between(20, 55).all())
        self.assertTrue(df["SOC"].between(10, 100).all())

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

    def test_status_classification(self):
        df = generate_battery_data(100)

        expected = (
            (df["Temperature"] > 45) |
            (df["Voltage"] < 320) |
            (df["Voltage"] > 410)
        )

        self.assertTrue(
            (df["Status"] == "FAULT").equals(expected)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
