

import hashlib


def calculate_checksum(content):
    return hashlib.sha256(content.encode()).hexdigest()


def check_integrity(original, received):
    return calculate_checksum(original) == calculate_checksum(received)


def validate_ota():

    original_firmware = "SIMULATED_VEHICLE_FIRMWARE"

    print("OTA UPDATE VALIDATION")
    print("------------------------------")

    # Test 1: Genuine firmware
    print("Test 1: Genuine Firmware")
    if check_integrity(original_firmware, original_firmware):
        print("Firmware Integrity: PASSED")
    else:
        print("Firmware Integrity: FAILED")

    # Test 2: Modified firmware
    print("\nTest 2: Modified Firmware")
    modified_firmware = original_firmware + "_MODIFIED"

    if check_integrity(original_firmware, modified_firmware):
        print("Firmware Integrity: PASSED")
    else:
        print("Firmware Integrity: FAILED - Modification Detected")

    # Version compatibility
    old_version = "1.0.0"
    new_version = "1.1.0"

    if tuple(map(int, new_version.split("."))) > tuple(map(int, old_version.split("."))):
        print("\nVersion Compatibility: PASSED")
    else:
        print("\nVersion Compatibility: FAILED")

    # Simulated update failure and rollback
    update_successful = False

    if update_successful:
        current_version = new_version
        print("Update Status: SUCCESS")
    else:
        current_version = old_version
        print("Update Status: FAILED (Simulated)")
        print("Rollback: SUCCESS (Simulated)")

    print("Current Software Version:", current_version)
    print("------------------------------")


if __name__ == "__main__":
    validate_ota()
