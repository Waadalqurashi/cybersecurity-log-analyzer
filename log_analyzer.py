# Cybersecurity Log Analyzer

from datetime import datetime

# File name
log_file = "sample_log.txt"

# Store failed attempts per IP
failed_attempts = {}

# Total failed logins
total_failed = 0

# Read log file
with open(log_file, "r") as file:
    for line in file:

        # Check failed login
        if "FAILED LOGIN" in line:
            total_failed += 1

            # Get IP address
            ip = line.split()[-1]

            # Count failed attempts
            if ip in failed_attempts:
                failed_attempts[ip] += 1
            else:
                failed_attempts[ip] = 1

# Create report
current_time = datetime.now()

report = ""
report += "=== SECURITY REPORT ===\n\n"
report += f"Generated On: {current_time}\n\n"
report += f"Total Failed Attempts: {total_failed}\n\n"

# Analyze IPs
for ip, count in failed_attempts.items():
    report += f"IP: {ip} | Failed Attempts: {count}\n"

    if count >= 3:
        report += f"Suspicious IP detected: {ip}\n"

# Print report to terminal
print(report)

# Save report to text file
with open("security_report.txt", "w", encoding="utf-8") as output:
    output.write(report)

print("Report saved successfully as security_report.txt")