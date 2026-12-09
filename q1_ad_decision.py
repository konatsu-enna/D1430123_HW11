# 作業編號：HW11｜第一題：廣告素材真的值得加碼嗎？
# 姓名：菅原倖夏｜學號：D1430123 input() 輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

# 測試一設定
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02

ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,         "spend": 0,                         "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100 * N,   "clicks": 2 * N,       "spend": CPA_LIMIT,                 "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100 * N,   "clicks": 2 * N,       "spend": 2 * CPA_LIMIT,               "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100 * N,   "clicks": N * (1 + S % 2), "spend": CPA_LIMIT,             "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100 * N,   "clicks": 3 * N,       "spend": 2 * CPA_LIMIT + 2 * (S % 3 - 1), "orders": 2},
]

print("=== 測試一原始資料與門檻 ===")
print("學號:", student_id, "S:", S, "N:", N, "CTR門檻:", CTR_MIN, "CPA門檻:", CPA_LIMIT)
for ad in ads:
    print(ad)

print("\n學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    impressions = ad["impressions"]
    clicks = ad["clicks"]
    spend = ad["spend"]
    orders = ad["orders"]

    if impressions == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = clicks / impressions
        if orders > 0:
            cpa = spend / orders
        else:
            cpa = None

        # 訂單數檢查 + CPA 條件必須使用短路的 and
        if ctr >= CTR_MIN and (orders > 0 and spend / orders <= CPA_LIMIT):
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)

# 測試二設定（只調整 CTR_MIN，其餘重算）
CTR_MIN = 0.025
print("\n學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    impressions = ad["impressions"]
    clicks = ad["clicks"]
    spend = ad["spend"]
    orders = ad["orders"]

    if impressions == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = clicks / impressions
        if orders > 0:
            cpa = spend / orders
        else:
            cpa = None

        if ctr >= CTR_MIN and (orders > 0 and spend / orders <= CPA_LIMIT):
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
