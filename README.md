# ATLASX

AtlasX is a CLI-based OSINT framework that transforms Indian PIN codes into actionable geospatial intelligence. It resolves postal codes into coordinates and scans nearby regions for telecom towers and police stations within a defined radius.

The tool calculates real-world distances and generates direct Google Maps links for quick visualization.

---

## 🚀 Features

- PIN code to coordinate resolution
- Telecom tower detection (tower, mast, communication nodes)
- Police station detection
- Distance calculation (Haversine formula)
- Clean tabular CLI output
- Colorized professional interface
- Radius-based infrastructure scanning
- Multi-server fallback handling

---

## 📦 Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/gourav001-s/AtlasX.git
cd AtlasX
```
### 2️⃣ Install Dependencies
```
pip install requests tabulate
```
### 3️⃣ Run AtlasX
```
python3 AtlasX.py -p <pincode> -r <radius>
```
### Arguments:

-p, --pin → Target PIN Code (Required)

-r, --radius → Search radius in KM (Default: 5)

### 🖥 Example Output
### 1️⃣ Tool Banner & PIN Resolution

<img width="681" height="286" alt="Screenshot 2026-02-14 084356" src="https://github.com/user-attachments/assets/dd92aa52-29b1-432f-94ee-a91705976e87" />


### 2️⃣ Telecom Towers Detected

<img width="714" height="508" alt="Screenshot 2026-02-14 084419" src="https://github.com/user-attachments/assets/d045ebec-9be0-49d7-884d-e7b7e06e6ffb" />


### 3️⃣ Police Stations Detected

<img width="703" height="134" alt="Screenshot 2026-02-14 084429" src="https://github.com/user-attachments/assets/38e13a5a-93ae-4cc1-bd4e-484080552d12" />

### ⚠️ Disclaimer
AtlasX is intended for ethical OSINT research and geospatial analysis using publicly available data. Use responsibly and within legal boundaries.

### 👤 Author
RavX
Advanced OSINT Framework
