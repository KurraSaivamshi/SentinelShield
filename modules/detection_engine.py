
class DetectionEngine:

    def __init__(self):
        self.test_signatures = [
            "SECURITY_TEST_MESSAGE",
            "SECURITY_ALERT_TEST",
            "SYSTEM_MONITORING_TEST"
        ]

    def scan_text(self, text):

        detected_patterns = []

        for signature in self.test_signatures:

            if signature.lower() in text.lower():
                detected_patterns.append(signature)

        return {
            "detected": len(detected_patterns) > 0,
            "matched_patterns": detected_patterns,
            "total_matches": len(detected_patterns)
        }


if __name__ == "__main__":

    detector = DetectionEngine()

    original_text = "SECURITY_TEST_MESSAGE"

    print("=" * 50)
    print("STATIC DETECTION SIMULATOR")
    print("=" * 50)

    print("\nOriginal Text:")
    print(original_text)

    result = detector.scan_text(original_text)

    print("\nDetection Result:")

    if result["detected"]:
        print("[ALERT] Test signature detected!")
    else:
        print("[INFO] No test signature detected.")

    print("\nMatched Patterns:")

    for pattern in result["matched_patterns"]:
        print("-", pattern)

    print("\nTotal Matches:", result["total_matches"])

    print("\n" + "=" * 50)
