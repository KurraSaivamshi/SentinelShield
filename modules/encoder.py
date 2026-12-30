
import base64
import codecs


class PayloadEncoder:

    def base64_encode(self, text):
        encoded = base64.b64encode(
            text.encode("utf-8")
        ).decode("utf-8")

        return encoded

    def xor_encode(self, text, key):
        if not key:
            raise ValueError("XOR key cannot be empty.")

        data = text.encode("utf-8")
        key_bytes = key.encode("utf-8")

        result = bytes(
            value ^ key_bytes[index % len(key_bytes)]
            for index, value in enumerate(data)
        )

        return result.hex()

    def rot13_encode(self, text):
        return codecs.encode(text, "rot_13")


# Individual testing
if __name__ == "__main__":

    encoder = PayloadEncoder()

    sample = "SECURITY_TEST_MESSAGE"

    print("=" * 50)
    print("CUSTOM PAYLOAD ENCODER")
    print("=" * 50)

    print("\nOriginal Text:")
    print(sample)

    print("\nBase64 Encoding:")
    print(encoder.base64_encode(sample))

    print("\nXOR Encoding:")
    print(encoder.xor_encode(sample, "CYBER"))

    print("\nROT13 Encoding:")
    print(encoder.rot13_encode(sample))

    print("\n" + "=" * 50)
