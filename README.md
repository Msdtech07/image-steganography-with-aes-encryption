Here's the full README content — ready to copy:

---

```markdown
# 🛡️ DataShield — Image Steganography Tool

A Python-based desktop application that lets you **hide secret messages inside images** using LSB (Least Significant Bit) steganography, with optional **AES-256 encryption** for added security.

---

## 📸 Overview

DataShield is a GUI application built with Tkinter that allows users to:
- **Encode** a text message invisibly into a PNG/JPG image
- **Decode** a hidden message from a steganographic image
- **Encrypt** the message with AES-256 (CBC mode) before hiding it, so even if someone knows steganography was used, they cannot read the message without the key

---

## ✨ Features

- 🖼️ **Image Steganography** — Embeds text into images by modifying the least significant bits of pixel values, invisible to the naked eye
- 🔐 **AES-256 Encryption** — Optionally encrypt messages before hiding them using AES in CBC mode with a randomly generated 256-bit key and 128-bit IV
- 🗝️ **Key Management** — Generates and displays Base64-encoded keys for the user to save and use during decryption
- 📁 **File Support** — Works with `.png`, `.jpg`, and `.jpeg` image formats (output always saved as PNG to preserve pixel data)
- 🖥️ **Simple GUI** — Clean Tkinter interface with encode/decode workflows

---

## 🗂️ Project Structure

```
ImgStegno_GUI_prototype.py   # Main application file (single-file project)
```

### Key Classes

| Class | Description |
|---|---|
| `AESEncryption` | Handles AES-256 CBC encryption/decryption, key generation, and Base64 encoding |
| `IMG_Stegno` | Main application class — manages the GUI frames, encoding/decoding logic, and pixel manipulation |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/datashield-steganography.git
   cd datashield-steganography
   ```

2. **Install dependencies**
   ```bash
   pip install pillow pycryptodome
   ```

3. **Run the application**
   ```bash
   python ImgStegno_GUI_prototype.py
   ```

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `tkinter` | GUI framework (included with Python) |
| `Pillow` | Image loading, manipulation, and saving |
| `pycryptodome` | AES-256 encryption and decryption |

---

## 🔧 How It Works

### Encoding (Hiding a Message)

1. Select a cover image (PNG/JPG)
2. Type your secret message in the text box
3. Optionally choose AES-256 encryption — the app generates a key and IV for you (**save these!**)
4. Click **Encode** and save the output PNG

The message is embedded by modifying the **least significant bit** of each pixel's RGB channel. Every 3 pixels store 1 character. The final pixel's LSB acts as a stop flag for the decoder.

### Decoding (Extracting a Message)

1. Select the steganographic image
2. The app reads LSBs from the pixel data to reconstruct the binary string and recover the characters
3. If the message starts with `ENCRYPTED:`, you will be prompted to enter the key and IV to decrypt it

### Encryption Flow

```
Plaintext → AES-256 CBC Encrypt → Base64 Encode → Prepend "ENCRYPTED:" → LSB Embed into image
```

```
LSB Extract → Strip "ENCRYPTED:" prefix → Base64 Decode → AES-256 CBC Decrypt → Plaintext
```

---

## ⚠️ Important Notes

- **Always save your encryption key and IV** — there is no way to recover an encrypted message without them
- Output images must be saved as **PNG** to avoid lossy compression, which would corrupt the hidden data
- Message length is limited by the image's pixel count — approximately `(width × height) / 3` characters maximum
- The tool modifies pixel values by ±1, making changes imperceptible visually

---

## 🛠️ Potential Improvements

- [ ] Password-based key derivation (PBKDF2) instead of random key generation
- [ ] Support for larger payloads via compression before encoding
- [ ] Capacity indicator showing how many characters the selected image can hold
- [ ] Dark mode UI
- [ ] Drag-and-drop image selection

---

## 📄 License

This project is developed as part of the **DataShield** academic project. See `LICENSE` for details.

---

## 🙌 Acknowledgements

- [PyCryptodome](https://pycryptodome.readthedocs.io/) for cryptographic primitives
- [Pillow](https://python-pillow.org/) for image processing
- LSB steganography technique as described in standard digital watermarking literature
```
