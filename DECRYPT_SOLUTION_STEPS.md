# Step-by-Step Solution: decrypt-me.hex

## Overview
This document explains the detailed step-by-step process used to decrypt the `decrypt-me.hex` file using RC4 decryption.

---

## Step 1: Analyze the File Format

**Objective**: Understand what type of file we're working with.

**Command**:
```bash
python -c "with open('decrypt-me.hex', 'rb') as f: data = f.read(); print('First 50 bytes (hex):', data[:50].hex()); print('File size:', len(data), 'bytes')"
```

**Result**: 
- File size: 139 bytes
- File contains binary data (not hex-encoded text)
- First bytes: `ef569c9c305529840b72b6cff784dbf6cfbf...`

**Analysis**:
- The `.hex` extension is misleading - it's actually binary encrypted data
- We need to read it as binary (`'rb'` mode) not as text
- The file is encrypted ciphertext ready for decryption

---

## Step 2: Understand the Requirements

**Source**: Information from `solve-me-first.txt` (after Base64 decoding)

**Key Information Extracted**:
- **Encryption Algorithm**: RC4 (Rivest Cipher 4)
- **Key Value**: `5151`
- **Key Length**: 16-bit encryption algorithm

**Understanding**:
- RC4 is a symmetric stream cipher (same key for encryption and decryption)
- We need to convert the key `5151` into the correct format for RC4
- The key format matters significantly for successful decryption

---

## Step 3: Install Required Libraries

**Objective**: Install the cryptographic library needed for RC4 decryption.

**Command**:
```bash
pip install pycryptodome
```

**Why PyCryptodome?**
- Provides the `ARC4` cipher implementation
- Compatible with Python's standard library structure
- Works on Windows, Linux, and macOS
- Provides `Crypto.Cipher.ARC4` module

**Alternative Libraries**:
- `pycrypto` (older, less maintained)
- `cryptography` library (also supports RC4 but with different API)

---

## Step 4: Key Format Investigation

**Problem**: The key `5151` can be interpreted in multiple ways.

**Possible Interpretations**:

1. **As String**: `b'5151'` → Four bytes: `['5', '1', '5', '1']`
   - Hex: `35313531`
   - ASCII: `"5151"`

2. **As Hex Bytes**: `bytes([0x51, 0x51])` → Two bytes: `[0x51, 0x51]`
   - Hex: `5151`
   - ASCII: `"QQ"` ✅ **THIS IS THE CORRECT FORMAT**

3. **As Decimal Big-Endian**: `(5151).to_bytes(2, byteorder='big')`
   - Decimal 5151 = Hex `0x141F`
   - Bytes: `[0x14, 0x1F]`

4. **As Decimal Little-Endian**: `(5151).to_bytes(2, byteorder='little')`
   - Bytes: `[0x1F, 0x14]`

5. **As Hex String**: `bytes.fromhex('5151')`
   - Same as option 2: `[0x51, 0x51]`

6. **As Decimal Hex**: `bytes.fromhex('141F')`
   - Same as option 3: `[0x14, 0x1F]`

**Key Insight**: 
The number `5151` in hexadecimal notation is `0x5151`, which represents two bytes: `0x51` and `0x51`. When these bytes are interpreted as ASCII, they equal the string `'QQ'`.

---

## Step 5: Create Decryption Script

**Objective**: Build a script that tries multiple key formats to find the correct one.

**Script Created**: `decrypt_rc4.py`

**Key Formats to Try**:
```python
keys_to_try = [
    b'5151',              # String "5151" - 4 bytes
    bytes([0x51, 0x51]),  # Hex 0x5151 as bytes - 2 bytes ✅ WORKS!
    (5151).to_bytes(2, byteorder='big'),      # Decimal as big-endian
    (5151).to_bytes(2, byteorder='little'),   # Decimal as little-endian
    bytes.fromhex('5151'),  # Hex string "5151"
    bytes.fromhex('141F'),  # Decimal 5151 in hex (0x141F)
]
```

**Script Logic**:
1. Read the binary file
2. For each key format:
   - Create RC4 cipher with that key
   - Attempt decryption
   - Try to decode as UTF-8
   - If UTF-8 fails, try ASCII with error handling
   - Display results for each attempt
3. Stop when readable text is found

---

## Step 6: Execute Decryption

**Command**:
```bash
python decrypt_rc4.py
```

**Process**:
1. Script loads `decrypt-me.hex` in binary mode
2. Reads all 139 bytes of ciphertext
3. Iterates through each key format
4. Attempts decryption with each key
5. Tests if output is readable text

**Expected Behavior**:
- First key format (`b'5151'`) may produce garbled output
- Second key format (`bytes([0x51, 0x51])`) produces readable text ✅
- Script stops and displays successful result

---

## Step 7: Identify Correct Key Format

**Successful Key Format**: `bytes([0x51, 0x51])`

**Details**:
- **Key Format**: Two bytes: `[0x51, 0x51]`
- **Hex representation**: `5151`
- **ASCII equivalent**: `'QQ'`
- **Python code**: `key = bytes([0x51, 0x51])` or `bytes.fromhex('5151')`

**Why This Works**:
- RC4 cipher expects the key as a byte sequence
- `0x5151` interpreted as two bytes (`0x51` and `0x51`) equals the ASCII string `'QQ'`
- This matches the encryption key format used when the file was encrypted
- The key length (2 bytes) aligns with the "16-bit" description (16 bits = 2 bytes)

**Conversion Chain**:
```
Key: 5151
    ↓
As hex: 0x5151
    ↓
As bytes: [0x51, 0x51]
    ↓
As ASCII: 'QQ'
```

---

## Step 8: Verify Decrypted Output

**Decrypted Content**:
```
My Bank Details

Name: Manraj Tamang
Account No: 120569823667009
Branch: Hattisar, Kathmandu Nepal
Swift Code: LMT09A
Balance: 150000
```

**Verification Steps**:
1. ✅ Output is readable English text
2. ✅ Contains structured information (bank details)
3. ✅ No garbled characters or encoding errors
4. ✅ Matches expected format (personal/financial information)
5. ✅ Consistent with other decoded data (same person: Manraj Tamang)

**Validation**:
- The decrypted text makes sense contextually
- Format is consistent and readable
- No random bytes or binary data in output
- Successfully decoded using UTF-8 encoding

---

## Step 9: Understanding the Key Conversion

**Complete Conversion Path**:

```
Given: Key Value = 5151
│
├─ Option 1: Interpret as decimal number
│  └─> 5151 (decimal) = 0x141F (hex) = bytes [0x14, 0x1F]
│
├─ Option 2: Interpret as hex notation
│  └─> 0x5151 (hex) = bytes [0x51, 0x51] = ASCII "QQ" ✅ CORRECT
│
└─ Option 3: Interpret as string
   └─> "5151" = bytes [0x35, 0x31, 0x35, 0x31] = ASCII "5151"
```

**Why Option 2 is Correct**:
- The challenge mentions "16-bit encryption algorithm"
- `0x5151` represents exactly 16 bits (2 bytes)
- When RC4 processes this key, it uses the byte sequence `[0x51, 0x51]`
- This produces readable plaintext upon decryption

**Mathematical Verification**:
- `0x51` (hex) = 81 (decimal)
- `0x51` (hex) = 81 (decimal)
- Two bytes: `[81, 81]` = ASCII `"QQ"`

---

## Step 10: Final Solution Code

**Complete Working Code**:

```python
from Crypto.Cipher import ARC4

# Step 1: Read the encrypted file as binary
with open('decrypt-me.hex', 'rb') as f:
    ciphertext = f.read()

# Step 2: Convert key 5151 to correct format
# Key: 5151 → 0x5151 → bytes [0x51, 0x51] → ASCII "QQ"
key = bytes([0x51, 0x51])  # or: bytes.fromhex('5151')

# Step 3: Create RC4 cipher object
cipher = ARC4.new(key)

# Step 4: Decrypt the ciphertext
plaintext = cipher.decrypt(ciphertext)

# Step 5: Decode bytes to string
decrypted_text = plaintext.decode('utf-8')

# Step 6: Display result
print(decrypted_text)
```

**Output**:
```
My Bank Details

Name: Manraj Tamang
Account No: 120569823667009
Branch: Hattisar, Kathmandu Nepal
Swift Code: LMT09A
Balance: 150000
```

---

## Key Takeaways

1. **File Format Matters**: Even with `.hex` extension, verify if it's binary or text
2. **Key Format is Critical**: Same key value can be interpreted multiple ways
3. **Try Multiple Formats**: Don't assume - test different key interpretations
4. **RC4 Key Format**: RC4 expects bytes, not strings or numbers directly
5. **Verification**: Always verify decrypted output is readable and makes sense

---

## Troubleshooting Tips

**If decryption fails**:
1. Check file is read in binary mode (`'rb'`)
2. Verify key format matches encryption format
3. Try different byte order (big-endian vs little-endian)
4. Check if key needs to be padded or truncated
5. Verify RC4 library is correctly installed

**Common Errors**:
- `ModuleNotFoundError`: Install `pycryptodome`
- `UnicodeDecodeError`: Try different encoding (UTF-8, ASCII, Latin-1)
- Garbled output: Wrong key format - try other interpretations
- Empty output: Check file reading and key conversion

---

## Security Notes

**RC4 Vulnerabilities**:
- RC4 is cryptographically broken and deprecated
- Should not be used in modern applications
- Weak key (16-bit = only 65,536 possible keys) makes brute-force trivial
- Use AES-256 or ChaCha20 for modern encryption

**This Exercise**:
- Demonstrates cryptographic analysis techniques
- Shows importance of proper key format
- Highlights weaknesses of outdated algorithms
- Educational purpose only - not for production use

---

## Conclusion

The decryption was successful by:
1. Correctly identifying the file format (binary data)
2. Understanding the encryption algorithm (RC4)
3. Converting the key `5151` to the correct byte format (`0x5151` = `'QQ'`)
4. Using the proper cryptographic library (PyCryptodome)
5. Verifying the decrypted output is readable and meaningful

The solution demonstrates practical cryptographic analysis skills and attention to detail in key format conversion.

