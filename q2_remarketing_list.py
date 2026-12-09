# 作業編號：HW11｜第二題：再行銷邀請名單：預算不夠時，還要繼續看嗎？
# 姓名：菅原倖夏｜學號：D1430123 input() 輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

# 測試一設定
BUDGET = 100 + S
MAX_SENDS = 3

candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

print("=== 測試一原始資料 ===")
print("學號:", student_id, "預算:", BUDGET, "人數上限:", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)

print("\n學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    if person["unsubscribed"]:
        status = "已退訂"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    if person["cost"] > remaining:
        status = "預算不足"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    status = "已發送"
    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("--- 測試一摘要 ---")
print("成功 ID 清單:", sent_ids)
print("總花費:", total_spent)
print("剩餘預算:", remaining)
print("實際檢查筆數:", checked)
print("未檢查筆數:", unchecked)

# 測試二設定（只調整 MAX_SENDS = 4，其餘重設並重算）
MAX_SENDS = 4
print("\n學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    if person["unsubscribed"]:
        status = "已退訂"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    if person["cost"] > remaining:
        status = "預算不足"
        print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))
        continue

    status = "已發送"
    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print("ID:", person["id"], "| 狀態:", status, "| 剩餘預算:", remaining, "| 累計成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("--- 測試二摘要 ---")
print("成功 ID 清單:", sent_ids)
print("總花費:", total_spent)
print("剩餘預算:", remaining)
print("實際檢查筆數:", checked)
print("未檢查筆數:", unchecked)
