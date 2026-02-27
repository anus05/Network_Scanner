# 🛡️ Python Network Scanner (Mini Nmap)

## 📌 Project Overview

This project is a **Python-based Network Scanner** developed as part of
my cybersecurity learning journey.\
The tool scans network ports, detects open services, and performs basic
service identification similar to a mini version of **Nmap**.

The project was built step-by-step starting from a basic port scanner
and later upgraded with advanced features.

------------------------------------------------------------------------

## 🚀 Features

### ✅ Basic Network Scanner

-   TCP port scanning using Python sockets
-   Detects open ports
-   Timeout handling
-   Exception handling for stable execution

### ✅ Advanced Network Scanner

-   Fast multithreaded port scanning
-   Banner grabbing
-   Automatic service detection
-   Colored terminal output
-   Scan report generation

------------------------------------------------------------------------

## 🧠 Concepts Used

-   Socket Programming
-   TCP/IP Networking
-   Port Scanning Techniques
-   Multithreading
-   Exception Handling
-   Banner Grabbing
-   Cybersecurity Reconnaissance

------------------------------------------------------------------------

## ⚙️ How to Use

### ✅ 1. Requirements

Make sure Python is installed on your system.

Check Python version:

``` bash
python --version
```

If not installed, download from: https://www.python.org/downloads/

------------------------------------------------------------------------

### ✅ 2. Download the Project

Clone the repository or download ZIP:

``` bash
git clone https://github.com/your-username/python-network-scanner.git
```

or download and extract manually.

Move into project folder:

``` bash
cd python-network-scanner
```

------------------------------------------------------------------------

### ✅ 3. Run the Scanner

Execute the Python file:

``` bash
python scanner.py
```

------------------------------------------------------------------------

### ✅ 4. Enter Target Details

The program will ask for:

-   Target IP address or domain
-   Port range to scan

Example:

    Enter Target: scanme.nmap.org
    Start Port: 1
    End Port: 1000

------------------------------------------------------------------------

### ✅ 5. View Scan Results

The scanner will display:

-   Open ports
-   Running services
-   Banner information (if available)
-   Scan progress

Example output:

    [OPEN] Port 22 → SSH
    [OPEN] Port 80 → HTTP

------------------------------------------------------------------------

### ✅ 6. Generated Report

After completion, a scan report is automatically saved:

    scan_report.txt

This report contains: - Target information - Open ports - Detected
services - Timestamp

------------------------------------------------------------------------

## ⚠️ Disclaimer

This tool is developed **for educational and ethical cybersecurity
learning purposes only**.\
Do not scan networks or systems without proper authorization.

------------------------------------------------------------------------


