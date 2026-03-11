# QR Code Generation from Links

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Library](https://img.shields.io/badge/Library-qrcode-green.svg)
![License](https://img.shields.io/badge/License-Open%20Source-orange.svg)

A simple Python project that **generates QR codes from a list of URLs**.
The script reads links from a **source file**, converts each link into a **QR code**, and saves the generated images into a **destination folder** automatically.


# Project Overview

This project automates the process of generating QR codes for multiple URLs.

Instead of generating QR codes manually, this script:

* Reads URLs **line by line**
* Generates QR codes automatically
* Saves them as **PNG images**
* Stores them in a specified folder


# Project Structure

```
QR_CODE_GENERATION
│
├── Main.py      # Python script to generate QR codes
├── links.txt           # Input file containing URLs
├── QR_Codes/            # Output folder containing QR images
```

# Requirements

* Python **3.7 or higher**

Install required package:

```
pip install qrcode[pil]
```

---

# How It Works

1. The script reads links from **links.txt**
2. Each link is converted into a **QR code**
3. QR codes are saved inside the **qrcodes folder**

---

# Example Input

Create a file called **links.txt**

```
https://google.com
https://github.com
https://leetcode.com
https://openai.com
```

---

# Running the Script

Run the Python script using:

```
python Main.py
```

---

# Example Python Code

```python
import qrcode
import os

source_file = "links.txt"
dest_folder = "qrcodes"

os.makedirs(dest_folder, exist_ok=True)

with open(source_file, "r") as file:
    for index, line in enumerate(file):
        link = line.strip()

        if link:
            qr = qrcode.make(link)

            filename = f"qr_{index+1}.png"
            filepath = os.path.join(dest_folder, filename)

            qr.save(filepath)
            print(f"Saved: {filepath}")

print("All QR codes generated successfully!")
```

---

# Output

After execution, the **qrcodes folder** will contain generated QR codes.

Example:

```
qrcodes/
qr_1.png
qr_2.png
qr_3.png
qr_4.png
```

Each file contains the QR code of the respective URL.

---

# Use Cases

* Website sharing
* Event registrations
* Marketing campaigns
* Product packaging
* Educational projects

---

# Future Improvements

* Custom QR code colors
* Logo inside QR code
* GUI interface
* Batch processing support

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Make improvements
4. Submit a Pull Request

---

# Author

**Sai Kumar Laxman Pujari**

GitHub
https://github.com/saikumarlp

---

# License

This project is **open-source and free to use**.
