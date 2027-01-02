# Suspicious Network Activity & Log Analyzer

A Python-based network log analyzer that generates simulated traffic data, performs exploratory data analysis (EDA), automatically detects **brute-force SSH attacks** and **port scans**, and visualizes attack patterns.

## Project Features
- **Synthetic Log Generation (`generate_logs.py`):** Simulates 275 network log entries containing normal traffic alongside a hidden brute-force attack and a port scan.
- **Exploratory Data Analysis (`explore_logs.py`):** Inspects dataset structure, missing values, request status distribution, top active IPs, and targeted ports using Pandas.
- **Automated Threat Detection (`detect_threats.py`):**
  - Flags **Brute-Force SSH Attacks** (10+ `FAILED` attempts on Port 22).
  - Flags **Port Scans** (10+ unique ports accessed by a single IP).
  - Exports flagged entries to `suspicious_report.csv`.
- **Data Visualization (`visualize_logs.py`):** Generates and saves charts using Matplotlib and Seaborn to highlight suspicious activity and exact attack timestamps.

## Tech Stack
- **Python 3**
- **Pandas** (Data manipulation & analysis)
- **Matplotlib & Seaborn** (Data visualization)
- **Git & GitHub** (Version control)

## Visualizations

### 1. Request Status: SUCCESS vs FAILED
![Success vs Failed Requests](chart_status.png)

### 2. Total Requests per Source IP
![Requests per Source IP](chart_ips.png)

### 3. Failed Requests Over Time (Attack Spikes)
![Failed Requests Over Time](chart_failed_requests.png)

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/vishnujjangid-alt/network-log-analyzer.git](https://github.com/vishnujjangid-alt/network-log-analyzer.git)
   cd network-log-analyzer