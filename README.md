# 🔐 Network Intrusion Detection System (NIDS)

## 📌 Project Overview

This project was developed as part of the CodeAlpha Cyber Security Internship Program.

The Network Intrusion Detection System (NIDS) monitors network traffic in real time, detects suspicious activities, generates alerts, and logs potential threats. The system is implemented using Python and Scapy for packet analysis and intrusion detection.

---

## 🎯 Objective

The primary objective of this project is to:

- Monitor network traffic continuously.
- Detect suspicious or malicious activities.
- Generate security alerts.
- Log intrusion attempts.
- Visualize detected attacks using graphs.

---

## 🛠️ Technologies Used

- Python 3
- Scapy
- Pandas
- Matplotlib
- VS Code
- Windows OS

---

## ✨ Features

### 1. Real-Time Network Monitoring

Captures and analyzes live network packets.

### 2. ICMP Detection

Detects ICMP packets such as ping requests.

### 3. Port Scan Detection

Identifies possible port scanning activities by monitoring repeated TCP connections.

### 4. Alert Logging

Stores detected threats in a log file for future analysis.

### 5. Attack Visualization

Displays attack statistics using graphical representations.

---

## 📂 Project Structure

```text
CodeAlpha_NetworkIDS/
│
├── ids.py
├── graph.py
├── alerts.log
├── README.md
│
├── screenshots/
│   ├── ids_running.png
│   ├── attack_detected.png
│   ├── alerts_log.png
│   ├── graph_output.png
│   └── source_code.png
│
└── report.pdf
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/lgvidhyashree01-tech/CodeAlpha_NetworkIDS.git
cd CodeAlpha_NetworkIDS
```

### Install Dependencies

```bash
pip install scapy pandas matplotlib
```

---

## ▶️ Running the IDS

Start the Intrusion Detection System:

```bash
python ids.py
```

Expected Output:

```text
Network IDS Started...
```

---

## 🧪 Testing the System

Open another terminal and generate network traffic:

```bash
ping google.com
```

or

```bash
ping 8.8.8.8
```

The IDS should detect ICMP packets and generate alerts.

Example:

```text
[ALERT] Ping Detected from 192.168.1.5
```

---

## 📋 Log File Example

Detected activities are stored in:

```text
alerts.log
```

Example:

```text
2026-06-21 10:30:20 ICMP Alert: 192.168.1.5
```

---

## 📊 Visualization

Run:

```bash
python graph.py
```

This generates a graph showing detected attack statistics.

---

## 🔒 Security Rules Implemented

### ICMP Detection Rule

```python
if packet.haslayer(ICMP):
```

Detects ping requests and ICMP traffic.

### Port Scan Detection Rule

```python
if scan_counter[src_ip] > 20:
```

Detects repeated TCP connection attempts that may indicate a port scan.

---

## 💻 Running in VS Code

### Step 1: Open Project Folder

```bash
code CodeAlpha_NetworkIDS
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install scapy pandas matplotlib
```

### Step 5: Run IDS

```bash
python ids.py
```

### Step 6: Generate Attack Statistics Graph

```bash
python graph.py
```

---

## 📸 Screenshots

Include the following screenshots in your repository:

- IDS Running
- Ping Detection Alert
- Alert Log File
- Graph Output
- Source Code

---

## 📈 Learning Outcomes

Through this project, I learned:

- Packet Sniffing
- Network Traffic Analysis
- Intrusion Detection Concepts
- Alert Management
- Cybersecurity Monitoring
- Python-Based Security Tools

---

## 🚀 Future Enhancements

- Email Alert Notifications
- Web Dashboard
- Machine Learning-Based Threat Detection
- Advanced Attack Detection Rules
- Real-Time Analytics

---

## 👨‍💻 Author

**Vidhyashree L G**

---

## 🏢 Internship

**CodeAlpha – Cyber Security Internship**

---

## 📅 Year

**2026**

---

## 📜 License

This project is developed for educational and internship purposes only.
