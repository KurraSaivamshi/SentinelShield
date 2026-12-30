
import base64
import codecs


class PayloadDecoder:

    def base64_decode(self, encoded_text):
        decoded = base64.b64decode(
            encoded_text,
            validate=True
        )

        return decoded.decode("utf-8")

    def xor_decode(self, encoded_hex, key):
        if not key:
            raise ValueError("XOR key cannot be empty.")

        data = bytes.fromhex(encoded_hex)
        key_bytes = key.encode("utf-8")

        result = bytes(
            value ^ key_bytes[index % len(key_bytes)]
            for index, value in enumerate(data)
        )

        return result.decode("utf-8")

    def rot13_decode(self, encoded_text):
        return codecs.decode(encoded_text, "rot_13")


if __name__ == "__main__":

    decoder = PayloadDecoder()

    print("=" * 50)
    print("CUSTOM PAYLOAD DECODER")
    print("=" * 50)

    print("\nBase64 Decoding:")
    print(
        decoder.base64_decode(
            "U0VDVVJJVFlfVEVTVF9NRVNTQUdF"
        )
    )

    print("\nXOR Decoding:")
    print(
        decoder.xor_decode(
            "101c0110000a0d1b1a06060a161a1f060a11041506",
            "CYBER"
        )
    )

    print("\nROT13 Decoding:")
    print(
        decoder.rot13_decode(
            "FRPHEVGL_GRFG_ZRFFNTR"
        )
    )

    print("\n" + "=" * 50)
