import re
import sqlite3
import subprocess
from datetime import datetime 

log_file = "/var/log/auth.log"
conn = sqlite3.connect("database.db")
cursor = conn.cursor()
ip_count = {}

line = subprocess.check_output(
    ["tail", "-n", "50", "/var/log/auth.log"]
 ).decode().splitlines()

for line in line:
    if "Failed password" in line:
        event_type = "SSH Failed Login"

        match = re.search(r'from (\S+)', line)

        if match:
              ip = match.group(1)
  
              if ip not in ip_count:
                  ip_count[ip] = 0

              ip_count[ip] += 1

              print(f"{ip} -> {ip_count[ip]} attempts")

              timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

              cursor.execute("""
              INSERT INTO failed_logins
              (timestamp, username, status, log_line, ip, event_type)
              VALUES (?, ?, ?, ?, ?, ?)
              """,
              (timestamp, "anup", "Failed", line.strip(), ip, event_type))
   
            
    if "FAILED SU" in line:
           event_type = "SU Root Failure"

           timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

           cursor.execute("""
           INSERT INTO failed_logins
           (timestamp, username, status, log_line, ip, event_type)
           VALUES (?, ?, ?, ?, ?, ?)
           """,
           (timestamp, "anup", "Failed", line.strip(), "LOCAL", event_type))
          



     

conn.commit()
conn.close()

print("Failed login events stored successfully")

