# 作業編號：HW11｜第三題：折扣碼轉換報表：零、缺漏、錯誤可以混在一起嗎？
# 姓名：菅原倖夏｜學號：D1430123 input() 輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

# 測試一原始資料
records = [
    {"id": f"{student_id}-R1", "visits": 40 + S, "raw_orders": str(4 + S % 3)},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30 + S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10 + S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10 + S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10 + S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10 + S, "raw_orders": str(2 + S % 2)},
]

print("=== 測試一原始資料 ===")
for record in records:
    print(record)

print("\n學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rec_id = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec_id, "| 狀態:", status)
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec_id, "| 狀態:", status)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec_id, "| 狀態:", status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits > 0:
                    rate = orders / visits
                else:
                    rate = None
                print(rec_id, "| 狀態:", status, "| 兌換次數:", orders, "| 單筆轉換率:", rate)

if total_visits > 0:
    agg_rate = total_orders / total_visits
else:
    agg_rate = None

print("--- 測試一統計 ---")
print("四類筆數:", counts)
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("有效資料的加總轉換率:", agg_rate)

# 測試二設定：把 records[5]["visits"] 改成 3，其餘重設並重算
records[5]["visits"] = 3
print("\n學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rec_id = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec_id, "| 狀態:", status)
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec_id, "| 狀態:", status)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec_id, "| 狀態:", status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits > 0:
                    rate = orders / visits
                else:
                    rate = None
                print(rec_id, "| 狀態:", status, "| 兌換次數:", orders, "| 單筆轉換率:", rate)

if total_visits > 0:
    agg_rate = total_orders / total_visits
else:
    agg_rate = None

print("--- 測試二統計 ---")
print("四類筆數:", counts)
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("有效資料的加總轉換率:", agg_rate)
