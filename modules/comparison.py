
from modules.encoder import PayloadEncoder
from modules.string_obfuscator import StringObfuscator
from modules.detection_engine import DetectionEngine


class ComparisonEngine:

    def __init__(self):
        self.encoder = PayloadEncoder()
        self.obfuscator = StringObfuscator()
        self.detector = DetectionEngine()

    def compare_results(self, original_text):

        transformed_texts = {
            "Original Text": original_text,
            "Base64 Representation":
                self.encoder.base64_encode(original_text),
            "ROT13 Representation":
                self.encoder.rot13_encode(original_text),
            "Reversed Representation":
                self.obfuscator.reverse_string(original_text),
            "Escape Representation":
                self.obfuscator.escape_sequence(original_text)
        }

        results = []

        for method, text in transformed_texts.items():

            detection = self.detector.scan_text(text)

            results.append({
                "method": method,
                "detected": detection["detected"],
                "matches": detection["total_matches"]
            })

        return results


if __name__ == "__main__":

    comparison = ComparisonEngine()

    sample = "SECURITY_TEST_MESSAGE"

    print("=" * 60)
    print("PAYLOAD COMPARISON ENGINE")
    print("=" * 60)

    results = comparison.compare_results(sample)

    for result in results:

        status = (
            "DETECTED"
            if result["detected"]
            else "NOT DETECTED"
        )

        print(f"\nMethod: {result['method']}")
        print(f"Detection Status: {status}")
        print(f"Matched Patterns: {result['matches']}")

    print("\n" + "=" * 60)
    print("COMPARISON COMPLETED")
    print("=" * 60)
