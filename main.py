
from modules.encoder import PayloadEncoder
from modules.decoder import PayloadDecoder
from modules.string_obfuscator import StringObfuscator
from modules.detection_engine import DetectionEngine
from modules.comparison import ComparisonEngine
from modules.report_generator import ReportGenerator


def display_menu():

    print("\n" + "=" * 55)
    print(" CUSTOM PAYLOAD ENCODER & OBFUSCATION FRAMEWORK")
    print("=" * 55)

    print("1. Base64 Encoding")
    print("2. XOR Encoding")
    print("3. ROT13 Encoding")
    print("4. Base64 Decoding")
    print("5. XOR Decoding")
    print("6. ROT13 Decoding")
    print("7. String Obfuscation")
    print("8. Static Detection Test")
    print("9. Compare Transformations")
    print("10. Generate Reports")
    print("11. Exit")

    print("=" * 55)


def main():

    encoder = PayloadEncoder()
    decoder = PayloadDecoder()
    obfuscator = StringObfuscator()
    detector = DetectionEngine()
    comparison = ComparisonEngine()
    reporter = ReportGenerator()

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-11): ").strip()

        if choice == "1":

            text = input("Enter harmless test text: ")
            print("\nBase64 Output:")
            print(encoder.base64_encode(text))

        elif choice == "2":

            text = input("Enter harmless test text: ")
            key = input("Enter XOR key: ")

            try:
                print("\nXOR Output:")
                print(encoder.xor_encode(text, key))
            except ValueError as error:
                print("[ERROR]", error)

        elif choice == "3":

            text = input("Enter harmless test text: ")

            print("\nROT13 Output:")
            print(encoder.rot13_encode(text))

        elif choice == "4":

            text = input("Enter Base64 text: ")

            try:
                print("\nDecoded Output:")
                print(decoder.base64_decode(text))
            except (ValueError, UnicodeDecodeError):
                print("[ERROR] Invalid Base64 input.")

        elif choice == "5":

            text = input("Enter hexadecimal XOR text: ")
            key = input("Enter original XOR key: ")

            try:
                print("\nDecoded Output:")
                print(decoder.xor_decode(text, key))
            except (ValueError, UnicodeDecodeError):
                print("[ERROR] Invalid XOR input or key.")

        elif choice == "6":

            text = input("Enter ROT13 text: ")

            print("\nDecoded Output:")
            print(decoder.rot13_decode(text))

        elif choice == "7":

            text = input("Enter harmless test text: ")

            print("\n1. Character Splitting")
            print("2. Escape Sequence")
            print("3. Reverse String")

            method = input("Select method (1-3): ")

            if method == "1":
                print(obfuscator.split_string(text))
            elif method == "2":
                print(obfuscator.escape_sequence(text))
            elif method == "3":
                print(obfuscator.reverse_string(text))
            else:
                print("[ERROR] Invalid selection.")

        elif choice == "8":

            text = input("Enter harmless test text: ")

            result = detector.scan_text(text)

            if result["detected"]:
                print("\n[ALERT] Test signature detected!")
            else:
                print("\n[INFO] No test signature detected.")

            print("Matched patterns:", result["matched_patterns"])
            print("Total matches:", result["total_matches"])

        elif choice == "9":

            text = input("Enter harmless test text: ")

            results = comparison.compare_results(text)

            print("\nCOMPARISON RESULTS")
            print("-" * 55)

            for result in results:

                status = (
                    "DETECTED"
                    if result["detected"]
                    else "NOT DETECTED"
                )

                print(
                    f"{result['method']}: {status}"
                )

        elif choice == "10":

            text = input("Enter harmless test text: ")

            results = comparison.compare_results(text)

            reporter.generate_json_report(results)
            reporter.generate_text_report(results)

            print("\n[SUCCESS] Reports generated.")

        elif choice == "11":

            print("\nExiting application.")
            print("Thank you for using the framework!")
            break

        else:

            print("\n[ERROR] Invalid choice. Select 1-11.")


if __name__ == "__main__":
    main()
