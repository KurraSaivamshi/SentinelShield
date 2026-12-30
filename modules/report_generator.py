
import json
import os
from datetime import datetime


class ReportGenerator:

    def __init__(self):
        self.report_directory = "reports"

        os.makedirs(
            self.report_directory,
            exist_ok=True
        )

    def generate_json_report(self, results):

        report = {
            "project": "Custom Payload Encoder & Obfuscation Framework",
            "generated_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "total_tests": len(results),
            "detected": sum(
                1 for item in results if item["detected"]
            ),
            "not_detected": sum(
                1 for item in results if not item["detected"]
            ),
            "results": results
        }

        file_path = os.path.join(
            self.report_directory,
            "detection_report.json"
        )

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("[SUCCESS] JSON report generated.")
        print("[INFO] Saved:", file_path)

    def generate_text_report(self, results):

        file_path = os.path.join(
            self.report_directory,
            "detection_report.txt"
        )

        detected = sum(
            1 for item in results if item["detected"]
        )

        not_detected = len(results) - detected

        with open(file_path, "w", encoding="utf-8") as file:

            file.write("=" * 55 + "\n")
            file.write("CUSTOM PAYLOAD ENCODER - TEST REPORT\n")
            file.write("=" * 55 + "\n\n")

            file.write(
                f"Generated: {datetime.now()}\n\n"
            )

            file.write(
                f"Total Tests: {len(results)}\n"
            )

            file.write(
                f"Detected: {detected}\n"
            )

            file.write(
                f"Not Detected: {not_detected}\n\n"
            )

            file.write("INDIVIDUAL TEST RESULTS\n")
            file.write("-" * 55 + "\n")

            for item in results:

                status = (
                    "DETECTED"
                    if item["detected"]
                    else "NOT DETECTED"
                )

                file.write(
                    f"\nMethod: {item['method']}\n"
                )

                file.write(
                    f"Status: {status}\n"
                )

                file.write(
                    f"Matches: {item['matches']}\n"
                )

            file.write("\n" + "=" * 55 + "\n")
            file.write("END OF REPORT\n")

        print("[SUCCESS] TXT report generated.")
        print("[INFO] Saved:", file_path)


if __name__ == "__main__":

    from modules.comparison import ComparisonEngine

    comparison = ComparisonEngine()
    generator = ReportGenerator()

    sample = "SECURITY_TEST_MESSAGE"

    results = comparison.compare_results(sample)

    print("=" * 55)
    print("REPORT GENERATION SYSTEM")
    print("=" * 55)

    generator.generate_json_report(results)
    generator.generate_text_report(results)

    print("\n[SUCCESS] All reports generated.")
