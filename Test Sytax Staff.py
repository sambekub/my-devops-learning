staffs = [
    {"id": 1, "name": "Gemini", "role": "AI"},
    {"id": 2, "name": "Sambe", "role": "DevOps"}
]

# วนลูป
for person in staffs:
    if person["role"] == "DevOps":
        print(f"ยินดีด้วยคุณ {person['name']}! คุณคือวิศวกรคนใหม่")