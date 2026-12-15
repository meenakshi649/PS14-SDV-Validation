
# PS 14 – Validating Trust in the Software-Defined Vehicle

## 1. Project Overview

Software-Defined Vehicles (SDVs) use software to control and manage different vehicle functions. These vehicles require reliable software validation to ensure safe and consistent operation.

This project presents a simulated Software-Defined Vehicle validation system focusing on Battery Management System (BMS) monitoring, fault detection, risk-based test prioritisation and Over-the-Air (OTA) update validation.

The prototype uses Python to generate simulated battery sensor readings, identify abnormal conditions, perform automated testing and evaluate OTA firmware integrity.

A Streamlit dashboard provides visual representations of battery readings, fault conditions, risk priorities and OTA validation results.

## 2. Problem Statement

Software-defined vehicles depend on software for several important operations. Software errors, abnormal sensor readings and modified firmware can affect vehicle reliability.

Therefore, a systematic validation approach is required to identify faults, verify software behaviour and detect firmware modifications.

This project addresses these challenges through a simulated battery monitoring and software validation prototype.

## 3. Project Objectives

- To simulate battery sensor data using Python.
- To identify abnormal battery conditions using predefined thresholds.
- To perform fault injection and automated testing.
- To prioritise potential faults using Risk Priority Number (RPN).
- To validate firmware integrity using SHA-256 hashing.
- To check software version compatibility.
- To demonstrate simulated OTA update failure and rollback.
- To display validation results through an interactive Streamlit dashboard.

## 4. System Architecture

The proposed system consists of the following modules:

1. **Battery Data Simulation:** Generates simulated battery sensor readings such as voltage, current, temperature and State of Charge (SOC).

2. **Fault Detection:** Identifies abnormal battery conditions using predefined voltage and temperature thresholds.

3. **Fault Injection:** Introduces simulated faults such as low voltage, high voltage and overheating.

4. **Automated Testing:** Executes test cases to verify sensor data generation, fault classification and OTA validation logic.

5. **Risk-Based Test Prioritisation:** Calculates the Risk Priority Number using severity, occurrence and detection difficulty scores.

6. **OTA Validation:** Checks firmware integrity using SHA-256 hashing and verifies software version compatibility. It also demonstrates simulated update failure and rollback.

7. **Dashboard:** Displays sensor readings, fault information, risk analysis and OTA test results using Streamlit.

### System Architecture Diagram
              Simulated Battery Data
                       |
                       v
              Battery Data Simulator
                       |
                       v
                 Fault Detection
                       |
          +------------+------------+
          |            |            |
          v            v            v
     Fault         Risk-Based    Validation
    Injection     Prioritisation   Metrics

          Automated Testing
                 |
          +------+------+
          |             |
          v             v
      Basic and      OTA Test
     Regression       Cases
       Tests

              OTA Validation
                    |
                    v
             Streamlit Dashboard
                    |
                    v
           Visualisation and Results

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Sensor data handling |
| NumPy | Numerical data generation |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| Hashlib | SHA-256 firmware integrity checking |
| Unittest | Automated test execution |
| VS Code | Development environment |

## 6. Implementation

The prototype is implemented using Python and consists of the following modules.

### 6.1 Battery Management System Simulator

The `bms_simulator.py` module generates 100 simulated battery readings containing:

- Voltage
- Current
- Temperature
- State of Charge (SOC)

Readings are classified as NORMAL or FAULT using predefined voltage and temperature thresholds.

### 6.2 Fault Injection

The `fault_injection.py` module introduces different simulated battery fault conditions:

- Low voltage
- High voltage
- Overheating

It displays the detected fault categories and their frequency.

### 6.3 Automated Testing

The `test_cases.py` module contains four automated tests to verify sensor data generation, required columns and fault classification.

The `regression_tests.py` module contains five regression tests to check data consistency and classification behaviour.

### 6.4 Risk-Based Test Prioritisation

The `risk_analysis.py` module calculates the Risk Priority Number (RPN).

RPN = Severity × Occurrence × Detection Difficulty

The scores are illustrative assumptions used for demonstration.

### 6.5 OTA Update Validation

The `ota_validation.py` module demonstrates:

- SHA-256 checksum comparison.
- Detection of modified firmware.
- Software version compatibility checking.
- Simulated update failure and rollback.

### 6.6 Validation Metrics

The `validation_metrics.py` module calculates the number of normal and fault-classified simulated readings and their respective percentages.

### 6.7 Interactive Dashboard

The `dashboard.py` module displays:

- Battery sensor readings.
- Battery status distribution.
- Temperature analysis.
- Voltage analysis.
- Fault detection results.
- Risk prioritisation.
- OTA validation.
- OTA automated test results.

## 7. Testing and Results

The prototype was tested using simulated battery data and automated Python test cases.

### 7.1 Battery Simulation Results

- Total simulated readings: 100
- Normal readings: 49
- Fault readings: 51
- Normal classification rate: 49%
- Fault classification rate: 51%

### 7.2 Automated Test Results

| Test Module | Total Tests | Passed |
|---|---:|---:|
| Basic test cases | 4 | 4 |
| Regression tests | 5 | 5 |
| OTA test cases | 5 | 5 |

All recorded automated test cases passed successfully.

### 7.3 OTA Validation Results

- Genuine firmware: Passed.
- Modified firmware: Detected.
- Version compatibility: Passed.
- Update failure: Simulated.
- Rollback: Simulated successfully.

### 7.4 Risk Analysis Results

The risk analysis identified overheating as the highest-priority fault, with an illustrative Risk Priority Number of 420.

### 7.5 Dashboard Results

The Streamlit dashboard successfully displayed battery sensor information, fault analysis, risk prioritisation and OTA validation results.

NOTE: All battery readings and risk scores are simulated or illustrative. The results do not represent real vehicle testing.
### 7.6 Project Deliverables

- Python source code for all implemented modules.
- Automated test scripts and test reports.
- OTA validation module and test results.
- Interactive Streamlit dashboard.
- Dashboard screenshots.
- Technical documentation.

## 8. Limitations

The current prototype has the following limitations:

1. Battery sensor readings are synthetically generated and are not collected from a real vehicle.
2. Fault detection uses predefined thresholds rather than a trained fault prediction model.
3. Risk scores are illustrative and require validation using real engineering data.
4. OTA validation demonstrates checksum comparison and version checking but does not perform actual firmware installation.
5. Rollback is simulated and has not been tested on a real Electronic Control Unit (ECU).
6. The prototype does not include physical Hardware-in-the-Loop (HIL) testing.

## 9. Future Enhancements

The system can be improved through the following enhancements:

- Integration with real vehicle sensors and battery management systems.
- Machine learning-based predictive fault detection.
- Digital signature verification for firmware authentication.
- Secure OTA update installation and rollback mechanisms.
- Hardware-in-the-Loop testing with simulated ECUs.
- Real-time vehicle communication and monitoring.
- Advanced test coverage and fault detection metrics.

## 10. Conclusion

The project demonstrates a simulated software validation framework for a Software-Defined Vehicle.

It integrates battery sensor data simulation, fault detection, fault injection, automated testing, risk-based test prioritisation and OTA update validation.

The interactive Streamlit dashboard provides a convenient interface for monitoring sensor readings and examining validation results.

The prototype demonstrates basic techniques for improving software validation and identifying potential faults in software-defined vehicle systems.

Further development and testing with real vehicle hardware and authenticated firmware would be required before considering deployment in an actual vehicle.
