# Custom Payload Encoder & Obfuscation Framework

## 1. Project Overview

The Custom Payload Encoder & Obfuscation Framework is a Python-based cybersecurity educational project designed to demonstrate text encoding, decoding, string transformation, basic pattern detection, and comparison of different text representations.

The framework provides a menu-driven interface that allows users to experiment with harmless text samples and understand how different transformations affect simple signature-based detection.

## 2. Project Objectives

- Implement Base64 encoding and decoding.
- Implement XOR encoding and decoding.
- Implement ROT13 encoding and decoding.
- Demonstrate string obfuscation techniques.
- Build a basic static pattern detection simulator.
- Compare detection results across different text representations.
- Generate JSON and text-based reports.

## 3. Technologies Used

- Programming Language: Python 3
- IDE: Visual Studio Code
- Operating System: Windows
- Data Format: JSON
- Version Control: Git and GitHub

## 4. Project Structure

```text
custom_payload_encoder_obfuscation_framework/
│
├── main.py
├── README.md
│
├── modules/
│   ├── encoder.py
│   ├── decoder.py
│   ├── string_obfuscator.py
│   ├── detection_engine.py
│   ├── comparison.py
│   └── report_generator.py
│
├── config/
│   └── config.json
│
├── logs/
├── reports/
├── samples/
│   └── sample_payloads.txt
│
└── screenshots/
```

## 5. Main Features

### Encoding
- Base64 encoding
- XOR encoding
- ROT13 encoding

### Decoding
- Base64 decoding
- XOR decoding
- ROT13 decoding

### String Transformation
- Character splitting
- Escape sequence conversion
- String reversal

### Detection Simulator
- Checks harmless text against predefined test signatures.
- Displays matched patterns.
- Reports the number of matches.

### Comparison Engine
- Compares original text with selected transformed representations.
- Displays basic signature-matching results.

### Report Generation
- Generates JSON reports.
- Generates readable TXT reports.
- Stores reports in the reports directory.

## 6. How to Run

1. Install Python 3.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run:

```powershell
python main.py
```

5. Select an operation from the displayed menu.

## 7. Sample Test Data

The project uses harmless text samples such as:

```text
SECURITY_TEST_MESSAGE
SECURITY_ALERT_TEST
SYSTEM_MONITORING_TEST
```

## 8. Learning Outcomes

This project demonstrates:

- Basic encoding and decoding concepts.
- Reversible text transformations.
- Simple signature-based pattern matching.
- Modular Python programming.
- JSON and text report generation.
- Basic cybersecurity testing concepts.

## 9. Disclaimer

This project is intended strictly for educational and authorized cybersecurity testing using harmless text samples.

Base64, XOR, and ROT13 are encoding or transformation techniques, not encryption methods suitable for protecting sensitive information.

The detection engine uses basic predefined string matching. Its results do not represent real antivirus or endpoint detection capabilities.

## 10. Author

**Saivamshi Kurra**

Cybersecurity Project – 2026
