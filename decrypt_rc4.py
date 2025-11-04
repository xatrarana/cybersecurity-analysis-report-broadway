from Crypto.Cipher import ARC4
import sys

# Read the hex file
with open('decrypt-me.hex', 'rb') as f:
    ciphertext = f.read()

# Try different key formats
keys_to_try = [
    b'5151',              # String "5151"
    bytes([0x51, 0x51]),  # Hex 0x5151 as bytes (this is the correct one)
    (5151).to_bytes(2, byteorder='big'),  # Decimal 5151 as 16-bit big-endian
    (5151).to_bytes(2, byteorder='little'),  # Decimal 5151 as 16-bit little-endian
    bytes.fromhex('5151'),  # Hex string "5151"
    bytes.fromhex('141F'),  # Decimal 5151 in hex (0x141F)
]

print("Attempting RC4 decryption with key value 5151...")
print("=" * 60)

for i, key in enumerate(keys_to_try, 1):
    try:
        cipher = ARC4.new(key)
        plaintext = cipher.decrypt(ciphertext)
        
        # Try to decode as UTF-8
        try:
            decoded = plaintext.decode('utf-8')
            print(f"\n✅ Key Format {i}: {key} (hex: {key.hex()}) - SUCCESS!")
            print("Decrypted Text:")
            print("-" * 60)
            print(decoded)
            print("-" * 60)
            break
        except UnicodeDecodeError:
            # Try ASCII
            try:
                decoded = plaintext.decode('ascii', errors='ignore')
                if decoded.strip():
                    print(f"\n⚠️ Key Format {i}: {key} (hex: {key.hex()})")
                    print("Decrypted Text (ASCII):")
                    print("-" * 60)
                    print(decoded)
                    print("-" * 60)
            except:
                pass
    except Exception as e:
        print(f"❌ Key Format {i} failed: {e}")

print("\n" + "=" * 60)
print("Note: The correct key format is bytes([0x51, 0x51]) which equals 'QQ' in ASCII")

