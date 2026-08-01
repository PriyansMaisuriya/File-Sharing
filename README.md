# QR Code File Sharing Server

## Overview

This Python project creates a simple HTTP file-sharing server and automatically generates a QR code for the server URL. Any device connected to the same local network can scan the QR code or enter the URL in a web browser to access the shared files.

---

## Features

* 📁 Share files over a local network
* 🌐 Creates a local HTTP server
* 📱 Generates a QR code for quick access
* 🔗 Automatically opens the QR code in your browser
* 💻 Simple and beginner-friendly Python project

---

## Technologies Used

* Python 3
* `http.server`
* `socket`
* `socketserver`
* `webbrowser`
* `os`
* `pyqrcode`
* `pypng`

---

## Project Structure

```text
QR-Code-File-Sharing/
│
├── file_share.py
├── README.md
└── myqr.svg          # Generated automatically
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Priyans Maisuriya/QR-Code-File-Sharing.git
```

Move into the project folder:

```bash
cd QR-Code-File-Sharing
```

Install the required libraries:

```bash
pip install pyqrcode pypng
```

---

## How to Run

Run the Python file:

```bash
python file_share.py
```

The program will:

1. Start an HTTP server on **Port 8010**.
2. Detect your local IP address.
3. Generate a QR code (`myqr.svg`).
4. Open the QR code in your default browser.
5. Display the server URL in the terminal.

Example:

```text
====================================
      File Sharing Server
====================================
Serving at Port : 8010
Open this URL   : http://192.168.1.100:8010
Or Scan the QR Code
====================================
```

---

## How to Access Shared Files

1. Connect another device (phone, tablet, or computer) to the **same Wi-Fi network**.
2. Scan the generated QR code **or** open the displayed URL in a web browser.
3. Browse and download the shared files.

Example URL:

```text
http://192.168.1.100:8010
```

---

## Requirements

* Python 3.x
* Windows (uses the `USERPROFILE` environment variable)
* Devices must be connected to the same local network.

---

## Future Improvements

* Select any folder instead of a fixed OneDrive folder.
* Password-protected file sharing.
* Custom server port selection.
* File upload support.
* Better user interface using Streamlit or Flask.

---

## Author

**Priyans Maisuriya**

---

## License

This project is open source and available under the MIT License.
