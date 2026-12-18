# Generate a sample server log file ( server.log) with at
# least 20 lines containing timestamps, severity levels ( INFO,
# WARNING, ERROR), and messages. Using with
# statements and different file modes, parse the file to count
# total lines, words, characters, and each severity level; extract
# the top 5 most frequent words; write a formatted report to
# report.txt; and append an execution timestamp log to
# audit.txt.



from datetime import datetime
from collections import Counter

# 1. Generate server.log
logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:01:00 INFO User logged in",
    "2026-12-19 09:02:00 WARNING High memory usage",
    "2026-12-19 09:03:00 ERROR Database connection failed",
    "2026-12-19 09:04:00 INFO Request processed",
    "2026-12-19 09:05:00 INFO Server running normally",
    "2026-12-19 09:06:00 WARNING CPU usage high",
    "2026-12-19 09:07:00 ERROR File not found",
    "2026-12-19 09:08:00 INFO User logged out",
    "2026-12-19 09:09:00 INFO Request processed",
    "2026-12-19 09:10:00 WARNING Low disk space",
    "2026-12-19 09:11:00 ERROR Network failed",
    "2026-12-19 09:12:00 INFO Backup completed",
    "2026-12-19 09:13:00 INFO Server running normally",
    "2026-12-19 09:14:00 WARNING Slow response",
    "2026-12-19 09:15:00 ERROR Login failed",
    "2026-12-19 09:16:00 INFO Request processed",
    "2026-12-19 09:17:00 INFO User logged in",
    "2026-12-19 09:18:00 WARNING Memory almost full",
    "2026-12-19 09:19:00 ERROR Server timeout"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

# 2. Read and analyze file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()
chars = len(data)

info = data.count("INFO")
warning = data.count("WARNING")
error = data.count("ERROR")

# 3. Top 5 frequent words
clean_words = []

for word in words:
    word = word.lower().strip(".,:!?")
    if word not in ["2026-12-19", "info", "warning", "error"]:
        clean_words.append(word)

top_words = Counter(clean_words).most_common(5)

# 4. Create report.txt
report = f"""
========== SERVER LOG REPORT ==========

Total Lines      : {len(lines)}
Total Words      : {len(words)}
Total Characters : {chars}

INFO Count       : {info}
WARNING Count    : {warning}
ERROR Count      : {error}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word} : {count}\n"

report += "\nReport Generated Successfully!"

with open("report.txt", "w") as f:
    f.write(report)

# 5. Append audit log
with open("audit.txt", "a") as f:
    f.write("Execution Time: " + str(datetime.now()) + "\n")

print("Server log created!")
print(report)
print("Report saved in report.txt")
print("Audit saved in audit.txt")
