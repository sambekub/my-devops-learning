# สร้างรายการพนักงาน
staffs = [
    {"id": 1, "name": "Gemini", "role": "AI"},
    {"id": 2, "name": "You", "role": "DevOps"}
]

# วนลูปตรวจสอบ
for person in staffs:
    if person["role"] == "DevOps":
        print(f"ยินดีด้วยคุณ {person['name']}! คุณคือวิศวกรคนใหม่")