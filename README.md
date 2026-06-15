# 🔍 OSINT Username Hunter

A lightweight, multi-platform Open Source Intelligence (OSINT) tool written in Python designed to track and map a target's digital footprint across popular online platforms.

## ⚙️ How It Works
- The tool performs HTTP request auditing using custom User-Agent headers to avoid standard automated-bot filtering.
- It scans specific URL endpoints to analyze response status codes (e.g., HTTP `200 OK` flags an active account, while HTTP `404 Not Found` implies availability).
- It enables security analysts to quickly gather reconnaissance data during the initial phases of a penetration test or investigation.

## 🚀 Features
- **Passive Reconnaissance:** Gathers publicly available information without interacting with the target directly.
- **Dependency-Free:** Built entirely using Python's native standard network libraries (`urllib`).
- **Clean Output:** Color-coded terminal tracking for quick results assessment.

## 💻 Usage
Run the scanner using Python 3:
```bash
python hunter.py
```
