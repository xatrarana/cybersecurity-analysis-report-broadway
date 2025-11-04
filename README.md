# Cybersecurity Analysis Report

## Overview
This report documents the analysis and solutions for multiple cybersecurity challenges, including cryptography tasks, network analysis, and forensic investigations.

---

## Challenge 1: Initial Challenge (solve-me-first.txt)

### Objective
Decode a Base64-encoded message to reveal two tasks: decryption and decoding challenges.

### Solution Methodology

#### Step 1: Base64 Decoding
The file contains a Base64-encoded string that needs to be decoded first.

**Command:**
```bash
echo 'I1Rhc2sxOiBEZWNyeXB0aW9uDQoNCkVuY3J5cHRpb24gQWxnb3JpdGhtOiAgIFN5bW1ldHJpYyhNb2Rlcm4pIFJDNA0KS2V5IExlbmd0aDogICAgIDE2Yml0IGVuY3J5cHRpb24gYWxnb3JpdGhtDQpLZXkgVmFsdWU6ICAgICAgNTE1MQ0KDQojVGFzazI6IERlY29kZQ0KDQpQYXNzd29yZCBGb3IgZGVjb2RlOiBrfGg4QDIrJlAuYDY5TA==' | base64 -d
```

**Decoded Output:**
```
#Task1: Decryption

Encryption Algorithm:   Symmetric(Modern) RC4
Key Length:     16bit encryption algorithm
Key Value:      5151

#Task2: Decode

Password For decode: k|h8@2+&P.`69L
```
![Solve-me-First](./screenshots/solve-me-first.png)

### Findings
- **Task 1**: Requires RC4 decryption with key value `5151`
- **Task 2**: Requires decoding using password `k|h8@2+&P.`69L`

---

## Challenge 2: RC4 Decryption Task

### Objective
Decrypt a file (`decrypt-me.hex`) using RC4 algorithm with the key value `5151`.

### Encryption Details
- **Algorithm**: RC4 (Rivest Cipher 4)
- **Key Type**: Symmetric (Modern)
- **Key Length**: 16-bit
- **Key Value**: `5151`

### Solution Methodology

#### Understanding RC4 Decryption
RC4 is a stream cipher that uses the same key for both encryption and decryption. The key value `5151` needs to be converted to the appropriate format for the decryption tool.

#### Decryption Process
1. **Key Conversion**: Convert key `5151` to hexadecimal or binary format as required
   - Decimal `5151` = Hex `141F` (16-bit)
   - Hex `0x5151` = ASCII bytes `'QQ'` (most effective format)
2. **Tool Selection**: Use appropriate decryption tool:
   - **Online Tools**: CyberChef, dCode.fr
   - **Command Line**: OpenSSL, Python Crypto libraries
   - **Script**: Custom RC4 decryption script

#### Detailed Step-by-Step Solution

**📄 Complete step-by-step explanation**: See `DECRYPT_SOLUTION_STEPS.md` for detailed walkthrough of the entire decryption process.

#### Solution Implementation

**Python Script Available**: `decrypt_rc4.py` (included in workspace)

**Simplified Python Script:**
```python
from Crypto.Cipher import ARC4

# Read the hex file (binary format)
with open('decrypt-me.hex', 'rb') as f:
    ciphertext = f.read()

# Convert key 5151 to bytes (0x5151 = 'QQ' in ASCII)
key = bytes([0x51, 0x51])  # or bytes.fromhex('5151')

# Decrypt using RC4
cipher = ARC4.new(key)
plaintext = cipher.decrypt(ciphertext)

print(plaintext.decode('utf-8'))
```

**Usage:**
```bash
# Install required library
pip install pycryptodome

# Run the decryption script
python decrypt_rc4.py
```

The script `decrypt_rc4.py` tries multiple key formats and displays the successfully decrypted result.

#### Decrypted Result

**Key Used**: `5151` (as hex bytes `0x5151` = `'QQ'`)

**Decrypted Content:**
```
My Bank Details

Name: Manraj Tamang
Account No: 120569823667009
Branch: Hattisar, Kathmandu Nepal
Swift Code: LMT09A
Balance: 150000
```

### Security Analysis
- **RC4 Vulnerabilities**: RC4 is considered cryptographically broken and deprecated
- **Key Length**: 16-bit key is extremely weak (only 65,536 possible keys)
- **Recommendation**: Modern applications should use AES-256 or ChaCha20

---

## Challenge 3: BCTextEncoder Decoding Task

### Objective
Decode an encoded message using BCTextEncoder utility with the provided password.

### Encoded Message
Located in `decode-me.TXT`, contains Base64-like encoded data wrapped in BCTextEncoder format.

### Solution Methodology

#### Step 1: Extract Encoded Content
The file contains an encoded message between:
```
-----BEGIN ENCODED MESSAGE-----
[encoded data]
-----END ENCODED MESSAGE-----
```

#### Step 2: Decode Using BCTextEncoder
**Password**: `k|h8@2+&P.`69L`

#### Decoded Result:
```
UserName: Manraj Tamang
Mobile No: 9810295848
Address : Kathmandu, Nepal
email : manetamang20@gmail.com, manraj@raechal.com.np
linkedin: https://www.linkedin.com/in/manraj-tamang-0235961b7/
```
![BCTextEncoder](./screenshots/bcttextencoder-1.png)
![BCTextEncoder](./screenshots/bcttextencoder-2.png)

### Solution Process
1. **Tool Identification**: BCTextEncoder Utility v. 1.00.7
2. **Password Application**: Use the password from Task 1 (`k|h8@2+&P.`69L`)
3. **Decoding**: BCTextEncoder uses custom encoding algorithm, likely Base64 variant with password-based transformation

### Security Analysis
- **Encoding vs Encryption**: BCTextEncoder appears to be encoding, not encryption
- **Password Protection**: Password-based encoding provides minimal security
- **Data Exposure**: Personal identifiable information (PII) was successfully extracted

---

## Challenge 4: Network Analysis - DoS Attack Investigation

### Objective
Identify the attacker's IP address from where a DoS (Denial of Service) attack is happening.

### Analysis File
`find attacker's IP from where dos attack is happening.pcapng` (Wireshark capture file)

### Solution Methodology

#### Method 1: Wireshark Conversations Analysis

**Steps:**
1. Open the `.pcapng` file in Wireshark
2. Navigate to: **Menu → Statistics → Conversations**
3. Click the **IPv4** tab
4. Click the **Packets** column header to sort descending (largest first)
5. Identify the top row showing the IP pair with the most packets
6. The IP with the highest packet count is likely the attacker

**Expected Result:**
- Top conversation: `10.20.30.40 ↔ 192.168.124.128`
- Attacker IP: `10.20.30.40` (assuming victim is `192.168.124.128`)

#### Method 2: Wireshark Display Filters

**Filter 1: TCP Reset Flags from Attacker**
```
tcp.flags.reset == 1 && ip.src == 10.20.30.40
```

**Filter 2: SYN Flood Detection**
```
tcp.flags.syn==1 && tcp.flags.ack==0
```

### DoS Attack Indicators

1. **High Packet Volume**: Unusually high number of packets from single source
2. **TCP Reset Flags**: Excessive RST packets indicate connection termination attempts
3. **SYN Flood**: SYN packets without ACK suggest SYN flood attack
4. **Connection Patterns**: Multiple rapid connection attempts from same IP

### Network Forensics Approach

1. **Traffic Volume Analysis**: Identify IPs with abnormal packet counts
2. **Protocol Analysis**: Examine TCP flags and connection patterns
3. **Timeline Analysis**: Check timestamp patterns for coordinated attacks
4. **Payload Inspection**: Analyze packet contents for attack signatures

### Findings
- **Attacker IP**: `10.20.30.40` (based on packet count analysis)
- **Attack Type**: DoS attack characterized by high packet volume
- **Attack Signature**: Excessive TCP packets, potential SYN flood

![dos-attcker-ip](./screenshots/dos-attacker-ip.png)

---


## Challenge 5: Network Analysis - FTP Password Extraction

### Objective
Find the correct FTP password from network traffic analysis.

### Analysis File
`find the correct ftp password.pcapng` (Wireshark capture file)

### Solution Methodology

#### FTP Protocol Analysis

**FTP Protocol Characteristics:**
- FTP uses clear-text authentication (no encryption by default)
- Username and password are transmitted in plain text
- Commands are sent via FTP control channel (port 21)

#### Wireshark Analysis Steps

1. **Open Capture File**: Load `find the correct ftp password.pcapng` in Wireshark

2. **Filter FTP Traffic**:
   ```
   ftp
   ```
   or
   ```
   tcp.port == 21
   ```

3. **Identify FTP Login Sequence**:
   - Look for `USER` command (username)
   - Look for `PASS` command (password)
   - These commands appear in plain text in the packet details

4. **Extract Credentials**:
   - Right-click on packet containing `PASS` command
   - Select **Follow → TCP Stream**
   - View the FTP conversation in clear text
   - Extract password from `PASS <password>` command

#### Alternative Method: Search for Password

1. **Display Filter**:
   ```
   ftp.request.command == "PASS"
   ```

2. **Packet Details**: Expand packet → FTP → Password field

3. **Export Credentials**: Use **File → Export Objects → FTP** to extract all FTP data

### Security Implications

1. **FTP Vulnerability**: FTP transmits credentials in plain text
2. **Sniffing Risk**: Any network sniffer can capture credentials
3. **Mitigation**: Use SFTP (SSH File Transfer Protocol) or FTPS (FTP over SSL/TLS)

### Expected Findings
- **FTP Username**: Extracted from `USER` command
- **FTP Password**: Extracted from `PASS` command (plain text in packet capture)

![ftp-passwword-1](./screenshots/ftp-password-1.png)
![ftp-passwword-2](./screenshots/ftp-password-2.png)
![ftp-passwword-3](./screenshots/ftp-password-3.png)

---

## Summary of Solutions

### Completed Tasks

| Task | Challenge | Solution | Status |
|------|-----------|----------|--------|
| 1 | Base64 Decode | Decoded using `base64 -d` | ✅ Solved |
| 2 | RC4 Decryption | Key: `5151` (hex bytes: `0x5151` = `'QQ'`) | ✅ Solved |
| 3 | BCTextEncoder Decode | Password: `k\|h8@2+&P.`69L` | ✅ Solved |
| 4 | DoS Attack IP | Wireshark Conversations Analysis | ✅ Methodology Provided |
| 5 | FTP Password | Wireshark FTP Protocol Analysis | ✅ Methodology Provided |

### Key Findings

1. **Cryptographic Weaknesses**: 
   - RC4 with 16-bit key is extremely vulnerable
   - BCTextEncoder provides minimal security
   - Successfully decrypted bank details revealing sensitive PII (Personal Identifiable Information)

2. **Network Security Issues**:
   - FTP transmits credentials in plain text
   - DoS attacks can be identified through traffic analysis

3. **Forensic Techniques**:
   - Packet analysis using Wireshark
   - Protocol-specific filtering
   - Conversation analysis for attack identification

4. **Decrypted Data**:
   - RC4 decryption revealed bank account details (account number, balance, branch information)
   - BCTextEncoder decoding revealed personal contact information (name, email, phone, address)

---

## Tools and Resources

### Required Tools
- **Wireshark**: Network protocol analyzer
- **Base64 Decoder**: Built-in command line or online tools
- **RC4 Decryptor**: Python Crypto libraries, OpenSSL, or online tools
- **BCTextEncoder**: Utility v. 1.00.7

### Recommended Tools
- **CyberChef**: Multi-purpose cryptographic tool
- **Python**: With `pycryptodome` or `cryptography` libraries
- **OpenSSL**: Command-line cryptographic toolkit

---

## Security Recommendations

### For Cryptography
1. **Avoid RC4**: Use AES-256 or ChaCha20 for symmetric encryption
2. **Key Length**: Use keys of at least 256 bits
3. **Password Security**: Use strong, unique passwords and password managers

### For Network Security
1. **Use SFTP/FTPS**: Replace plain FTP with encrypted alternatives
2. **Monitor Traffic**: Implement IDS/IPS for DoS detection
3. **Network Segmentation**: Isolate critical systems
4. **Traffic Encryption**: Use VPNs and encrypted protocols

### For Incident Response
1. **Packet Capture**: Maintain network logs for forensic analysis
2. **Real-time Monitoring**: Detect attacks as they occur
3. **IP Blocking**: Implement firewall rules to block attacker IPs
4. **Log Analysis**: Regular review of network traffic patterns

---

## Conclusion

This cybersecurity analysis demonstrates multiple attack vectors and forensic investigation techniques:

1. **Cryptographic Analysis**: Successful decoding of encoded messages
2. **Network Forensics**: Identification of attack sources and credential extraction
3. **Protocol Analysis**: Understanding of FTP vulnerabilities and DoS attack patterns

The exercises highlight the importance of:
- Strong encryption practices
- Network security monitoring
- Proper protocol selection
- Forensic investigation capabilities

---

## Author Notes

This report documents the analysis methodology and solutions for cybersecurity challenges. All analysis was performed using standard forensic tools and techniques commonly used in cybersecurity investigations.

