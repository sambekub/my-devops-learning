import datetime # ใช้จัดการเรื่องเวลา

servers = [
    {"name": "Web-01", "ip": "192.168.1.1", "status": "online"},
    {"name": "DB-01", "ip": "192.168.1.2", "status": "offline"},
    {"name": "API-01", "ip": "192.168.1.3", "status": "online"},
]

# สร้าง List ไว้เก็บเครื่องที่พัง
down_servers = []

for server in servers:
    if server["status"] == "offline":
        down_servers.append(server["name"])

# ส่วนของ AI Logic (จำลอง)
if down_servers:
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # นี่คือร่างข้อความที่เราจะส่งไปให้ AI หรือ Slack
    report = f"🚨 ALERT: ระบบตรวจพบ Server ล่มที่เวลา {current_time}\n"
    report += f"เครื่องที่มีปัญหาคือ: {', '.join(down_servers)}\n"
    report += "คำแนะนำจาก AI: โปรดตรวจสอบ Network Connectivity และ Database Logs ทันที"
    
    print(report)
else:
    print("✅ ระบบปกติดีทุุกอย่าง")