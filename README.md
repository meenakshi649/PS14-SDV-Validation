# PS14 – Validating Trust in the Software-Defined Vehicle

## 1. Project Overview

Software-Defined Vehicles (SDVs) use software to control and manage various vehicle functions. Reliable software validation is essential to ensure safe and consistent vehicle operation.

This project presents a simulated Software-Defined Vehicle validation system focusing on Battery Management System (BMS) monitoring, fault detection, risk-based test prioritisation and Over-the-Air (OTA) update validation.

## 2. Problem Statement

Modern vehicles depend on software for critical operations. Software faults, abnormal battery conditions and unsuccessful OTA updates can affect vehicle reliability.

This project demonstrates a validation framework to identify battery faults, prioritise risks and verify firmware integrity through automated testing.

## 3. Project Objectives

- Simulate battery sensor readings.
- Detect abnormal voltage and temperature conditions.
- Perform fault injection and automated testing.
- Prioritise faults using Risk Priority Number (RPN).
- Validate firmware integrity using SHA-256 checksums.
- Demonstrate software version compatibility and simulated rollback.
- Visualise validation results using a Streamlit dashboard.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Pandas | Sensor data handling |
| NumPy | Simulated data generation |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| Hashlib | SHA-256 checksum calculation |
| Unittest | Automated testing |
| VS Code | Development environment |

## 5. Project Structure

```text
PS 14 - Software Defined Vehicle Validation/
│
├── Dataset/
├── Demo_Video/
├── Documentation/
├── PDF/
├── PPT/
├── Screenshots/
├── Source_Code/
│   ├── bms_simulator.py
│   ├── fault_injection.py
│   ├── test_cases.py
│   ├── regression_tests.py
│   ├── risk_analysis.py
│   ├── validation_metrics.py
│   ├── ota_validation.py
│   ├── ota_test_cases.py
│   └── dashboard.py
│
├── Test_Results/
├── GitHub_Link.txt
├── Feedback.docx
├── README.md
├── create_pdf.py
└── create_ppt.py
```

## 6. How to Run the Project

### Prerequisites

- Python 3.10 or above
- VS Code
- Required Python libraries

### Install Dependencies

```bash
pip install numpy pandas plotly streamlit
```

### Run the Dashboard

Open the terminal in the project directory and execute:

```bash
streamlit run "Source_Code/dashboard.py"
```

The interactive dashboard will open in the browser.

### Run Automated Tests

```bash
python "Source_Code/test_cases.py"
python "Source_Code/regression_tests.py"
python "Source_Code/ota_test_cases.py"
```

## 7. Testing and Results

The project was evaluated using simulated battery sensor data and automated test cases.

| Parameter | Result |
|---|---:|
| Total simulated readings | 100 |
| Normal readings | 49 |
| Fault readings | 51 |
| Basic test cases passed | 4 |
| Regression test cases passed | 5 |
| OTA test cases passed | 5 |
| Total automated tests passed | 14 |

### OTA Validation Results

- Genuine firmware: Integrity verification passed.
- Modified firmware: Modification detected.
- Version compatibility: Passed.
- Update failure and rollback: Demonstrated through simulation.

### Risk Analysis

The highest identified risk was overheating, with an illustrative RPN score of 420.

## 8. Dashboard Features

- Battery sensor monitoring.
- Normal and fault reading summaries.
- Battery status distribution.
- Temperature and voltage analysis.
- Fault detection results.
- Risk-based test prioritisation.
- OTA firmware integrity validation.
- Automated OTA test results.

## 9. Limitations

- The project uses simulated battery sensor data.
- Fault detection is based on predefined threshold conditions.
- Risk scores are illustrative.
- OTA installation and rollback are simulated.
- Real vehicle hardware and Hardware-in-the-Loop testing are not included.
- SHA-256 checksum comparison demonstrates integrity checking but does not authenticate the firmware publisher.

## 10. Future Enhancements

- Integration with real battery sensors.
- Machine-learning-based fault prediction.
- Digital signature-based firmware authentication.
- Secure OTA installation and rollback.
- Hardware-in-the-Loop testing.
- Real-time vehicle communication integration.

## 11. Conclusion

This project demonstrates a simulated validation framework for Software-Defined Vehicles. It combines battery monitoring, fault detection, risk prioritisation, automated testing and OTA validation in an interactive dashboard.

The system provides a foundation for understanding software validation techniques used in modern vehicle systems.

---

**Project:** PS14 – Validating Trust in the Software-Defined Vehicle  
**Domain:** Automotive Software Validation  
**Implementation:** Python-based Simulation and Dashboard
