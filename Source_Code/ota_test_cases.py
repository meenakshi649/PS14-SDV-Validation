
import unittest
from ota_validation import check_integrity


def is_compatible(old_version, new_version):
    old = tuple(map(int, old_version.split(".")))
    new = tuple(map(int, new_version.split(".")))
    return new > old


class OTATestCases(unittest.TestCase):

    def setUp(self):
        self.firmware = "SIMULATED_VEHICLE_FIRMWARE"

    def test_genuine_firmware(self):
        self.assertTrue(
            check_integrity(self.firmware, self.firmware)
        )

    def test_modified_firmware(self):
        modified = self.firmware + "_MODIFIED"
        self.assertFalse(
            check_integrity(self.firmware, modified)
        )

    def test_newer_version(self):
        self.assertTrue(is_compatible("1.0.0", "1.1.0"))

    def test_older_version(self):
        self.assertFalse(is_compatible("1.1.0", "1.0.0"))

    def test_same_version(self):
        self.assertFalse(is_compatible("1.0.0", "1.0.0"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
