
import streamlit as st
import pandas as pd
import plotly.express as px

from bms_simulator import generate_battery_data
from risk_analysis import calculate_risk

st.set_page_config(
    page_title="SDV Validation Dashboard",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Software Defined Vehicle Validation")
st.subheader("Battery Management System Monitoring")

# Generate battery sensor data
df = generate_battery_data(100)

# Summary
total = len(df)
normal = (df["Status"] == "NORMAL").sum()
faults = (df["Status"] == "FAULT").sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Readings", total)
col2.metric("Normal Readings", normal)
col3.metric("Fault Readings", faults)

st.divider()

# Fault warning
if faults > 0:
    st.warning(f"⚠️ {faults} battery readings have faults. Check the sensor values.")

# Sensor readings
st.header("Battery Sensor Readings")
st.dataframe(df, use_container_width=True)

st.divider()

# Charts
st.header("Battery Data Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Battery Status Distribution")
    status_count = df["Status"].value_counts().reset_index()
    status_count.columns = ["Status", "Count"]

    fig1 = px.pie(
        status_count,
        names="Status",
        values="Count",
        title="Normal vs Fault Readings"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Battery Temperature Analysis")
    fig2 = px.histogram(
        df,
        x="Temperature",
        color="Status",
        title="Temperature Distribution",
        labels={"Temperature": "Temperature (°C)"}
    )
    st.plotly_chart(fig2, use_container_width=True)

# Voltage analysis
st.subheader("Voltage Analysis")

fig3 = px.scatter(
    df,
    x="Voltage",
    y="Temperature",
    color="Status",
    title="Battery Voltage vs Temperature"
)
st.plotly_chart(fig3, use_container_width=True)

# Fault records
st.header("Fault Detection Results")
fault_data = df[df["Status"] == "FAULT"]
st.dataframe(fault_data, use_container_width=True)

st.success("Battery monitoring and validation completed.")
st.divider()

# Risk-Based Test Prioritisation
st.header("Risk-Based Test Prioritisation")

risk_df = calculate_risk()

st.subheader("Risk Priority Table")
st.dataframe(risk_df, use_container_width=True)

st.subheader("Risk Priority Number Analysis")

fig4 = px.bar(
    risk_df,
    x="Fault",
    y="Risk Priority Number",
    color="Priority",
    title="Risk Priority by Fault",
    text="Risk Priority Number"
)

st.plotly_chart(fig4, use_container_width=True)

st.subheader("Highest Priority Fault")

highest_risk = risk_df.loc[
    risk_df["Risk Priority Number"].idxmax()
]

st.warning(
    f"Highest risk: {highest_risk['Fault']} "
    f"(RPN: {highest_risk['Risk Priority Number']})"
)



# OTA Update Validation
st.divider()

st.header("OTA Update Validation")

st.write("Over-the-Air Software Update Testing")

original_firmware = "SIMULATED_VEHICLE_FIRMWARE"
modified_firmware = original_firmware + "_MODIFIED"

from ota_validation import check_integrity

col1, col2 = st.columns(2)

with col1:
    st.subheader("Genuine Firmware")
    if check_integrity(original_firmware, original_firmware):
        st.success("Firmware Integrity: PASSED")

with col2:
    st.subheader("Modified Firmware")
    if not check_integrity(original_firmware, modified_firmware):
        st.error("Firmware Integrity: FAILED - Modification Detected")

st.subheader("Version Compatibility")

old_version = "1.0.0"
new_version = "1.1.0"

old_parts = tuple(map(int, old_version.split(".")))
new_parts = tuple(map(int, new_version.split(".")))

if new_parts > old_parts:
    st.success("Version Compatibility: PASSED")
else:
    st.error("Version Compatibility: FAILED")

st.info("Update failure and rollback are demonstrated separately in the OTA simulation.")



# OTA Automated Test Results
st.divider()

st.header("OTA Automated Test Results")

def version_check(old_version, new_version):
    old = tuple(map(int, old_version.split(".")))
    new = tuple(map(int, new_version.split(".")))
    return new > old


ota_tests = [
    {
        "Test Case": "Genuine Firmware",
        "Result": check_integrity(original_firmware, original_firmware)
    },
    {
        "Test Case": "Modified Firmware Detection",
        "Result": not check_integrity(original_firmware, modified_firmware)
    },
    {
        "Test Case": "Newer Version Compatibility",
        "Result": version_check("1.0.0", "1.1.0")
    },
    {
        "Test Case": "Older Version Rejection",
        "Result": not version_check("1.1.0", "1.0.0")
    },
    {
        "Test Case": "Same Version Rejection",
        "Result": not version_check("1.0.0", "1.0.0")
    }
]

ota_df = pd.DataFrame(ota_tests)

ota_df["Status"] = ota_df["Result"].map({
    True: "PASSED",
    False: "FAILED"
})

passed = (ota_df["Status"] == "PASSED").sum()
failed = (ota_df["Status"] == "FAILED").sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Test Cases", len(ota_df))
col2.metric("Passed Tests", passed)
col3.metric("Failed Tests", failed)

st.dataframe(
    ota_df[["Test Case", "Status"]],
    use_container_width=True
)

if failed == 0:
    st.success("All OTA automated test cases passed!")
else:
    st.error("Some OTA test cases failed. Please investigate.")
