import psutil
import csv
import time
import threading
from datetime import datetime

# ===============================
# CONFIG
# ===============================
METRICS_FILE = "system_metrics.csv"
ALERTS_FILE = "alerts.csv"
USERS_FILE = "users.csv"
LOGS_FILE = "logs.csv"

# ===============================
# LOGGER
# ===============================
def log_event(message):
    with open(ALERTS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), message])

# ===============================
# SYSTEM MONITOR
# ===============================
def collect_metrics():
    data = {
        "time": datetime.now(),
        "cpu": psutil.cpu_percent(),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }

    file_exists = False
    try:
        open(METRICS_FILE, "r")
        file_exists = True
    except:
        pass

    with open(METRICS_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)

    return data

# ===============================
# AI ANOMALY DETECTION (Simple)
# ===============================
def detect_anomaly():
    try:
        import pandas as pd
        df = pd.read_csv(METRICS_FILE)

        if len(df) < 5:
            return None

        avg_cpu = df["cpu"].mean()
        last_cpu = df["cpu"].iloc[-1]

        if last_cpu > avg_cpu * 1.5:
            return "High CPU anomaly detected"

    except:
        return None

# ===============================
# IDS (Simple)
# ===============================
ip_counter = {}
THRESHOLD = 20

def simulate_network_packet(ip):
    ip_counter[ip] = ip_counter.get(ip, 0) + 1

    if ip_counter[ip] > THRESHOLD:
        msg = f"Suspicious IP detected: {ip}"
        print(msg)
        log_event(msg)

# ===============================
# LOG ANALYZER
# ===============================
def analyze_logs():
    try:
        with open(LOGS_FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) > 1:
                    text = row[1].lower()
                    if "error" in text or "failed" in text:
                        print("Critical Log:", row)
    except:
        pass

# ===============================
# USER MANAGEMENT
# ===============================
def add_user(username, role):
    with open(USERS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, role])

def list_users():
    try:
        with open(USERS_FILE, "r") as f:
            for row in csv.reader(f):
                print(row)
    except:
        pass

# ===============================
# BACKUP SYSTEM
# ===============================
import shutil

def backup_file(file):
    try:
        name = f"{file}_{int(time.time())}.bak"
        shutil.copy(file, name)
        print("Backup created:", name)
    except:
        print("Backup failed")

# ===============================
# MAIN MONITOR LOOP
# ===============================
def monitor_loop():
    while True:
        data = collect_metrics()
        print("Metrics:", data)

        anomaly = detect_anomaly()
        if anomaly:
            print("ALERT:", anomaly)
            log_event(anomaly)

        analyze_logs()

        # simulate attack
        simulate_network_packet("192.168.1.100")

        time.sleep(5)

# ===============================
# RUN SYSTEM
# ===============================
if __name__ == "__main__":
    print("AI SysAdmin System Started...")
    monitor_thread = threading.Thread(target=monitor_loop)
    monitor_thread.start()