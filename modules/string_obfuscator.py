
class StringObfuscator:

    def split_string(self, text, chunk_size=3):
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        chunks = [
            text[i:i + chunk_size]
            for i in range(0, len(text), chunk_size)
        ]

        return " + ".join(repr(chunk) for chunk in chunks)

    def escape_sequence(self, text):
        return "".join(
            f"\\x{byte:02x}"
            for byte in text.encode("utf-8")
        )

    def reverse_string(self, text):
        return text[::-1]

    def restore_reversed_string(self, text):
        return text[::-1]


if __name__ == "__main__":

    obfuscator = StringObfuscator()

    sample = "SECURITY_TEST_MESSAGE"

    print("=" * 50)
    print("STRING OBFUSCATION MODULE")
    print("=" * 50)

    print("\nOriginal Text:")
    print(sample)

    print("\nCharacter Splitting:")
    print(obfuscator.split_string(sample))

    print("\nEscape Sequence:")
    print(obfuscator.escape_sequence(sample))

    print("\nReversed String:")
    reversed_text = obfuscator.reverse_string(sample)
    print(reversed_text)

    print("\nRestored Original String:")
    print(obfuscator.restore_reversed_string(reversed_text))

    print("\n" + "=" * 50)
