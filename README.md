# DataShield Image Steganography 🔐🖼️

A Python-based GUI application for secure image steganography using **LSB (Least Significant Bit) Encoding** and **AES-256 Encryption**.
This project allows users to hide secret text messages inside images and retrieve them securely.

---

## 🚀 Features

* Hide secret messages inside images
* Extract hidden messages from encoded images
* Optional AES-256 encryption before embedding
* User-friendly GUI using Tkinter
* Supports PNG/JPG/JPEG images
* Secure key and IV generation
* Error handling and image preview support

---

## 🛠️ Technologies Used

* Python
* Tkinter
* PIL (Pillow)
* PyCryptodome
* Base64 Encoding
* AES Cryptography
* LSB Steganography

---

## 📂 Project Structure

```text
DataShield-Image-Steganography/
│
├── main.py
├── README.md
├── requirements.txt
└── sample_images/
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/DataShield-Image-Steganography.git
cd DataShield-Image-Steganography
```

---

### 2️⃣ Install Required Libraries

```bash
pip install pillow pycryptodome
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 🔐 How Encryption Works

* The application generates:

  * **256-bit AES Key**
  * **128-bit Initialization Vector (IV)**

* Message is encrypted using:

  * AES-CBC Mode

* Encrypted data is hidden inside the image using:

  * LSB (Least Significant Bit) technique

---

## 📌 Encoding Process

1. Select an image
2. Enter secret message
3. Choose encryption option
4. Save encoded image

---

## 📌 Decoding Process

1. Select encoded image
2. Extract hidden message
3. Enter AES Key and IV (if encrypted)
4. View decrypted message

---

## 🧠 Working Principle

### LSB Steganography

The least significant bits of image pixels are modified to store secret binary data without visibly affecting image quality.

### AES Encryption

Before hiding, messages can be encrypted using AES-256 to ensure data confidentiality.

---

## 📷 Supported Formats

* PNG
* JPG
* JPEG

---

## 🔒 Security Features

* AES-256 Encryption
* Random Key Generation
* Base64 Encoding
* Hidden Data Protection

---

## 📈 Future Improvements

* Audio and video steganography support
* Password-based authentication
* Drag-and-drop image upload
* Advanced encryption algorithms
* Dark mode UI

---

## 👨‍💻 Author

Developed as part of the **DataShield Project**.

---

## 📜 License

This project is for educational and learning purposes.
