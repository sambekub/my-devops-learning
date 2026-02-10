# 1. รายชื่อ Server
servers = [
    {"name": "Web-01", "ip": "192.168.1.1", "status": "online"},
    {"name": "DB-01", "ip": "192.168.1.2", "status": "offline"},
    {"name": "API-01", "ip": "192.168.1.3", "status": "online"},
]

print("--- เริ่มตรวจสอบระบบ ---")

# 2. เขียน Loop ตรวจสอบตรงนี้
for server in servers:
    # ลองใช้ if ตรวจสอบ status ดูครับ
    pass # ลบ pass ออกแล้วเขียนโค้ดของคุณ