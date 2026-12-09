# HW11 Python 語法觀念：數位行銷隨堂實作
# 姓名：（請填你的姓名）
# 學號：D1483936

# ===== 共用設定：輸入完整學號 =====
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 第三題原始資料 =====
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)

# ===== 測試一 =====
print()
print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
for r in records:
    orders = None
    rate = None
    if r["raw_orders"] is None:
        status = "缺漏"
    else:
        try:
            orders = int(r["raw_orders"])
        except ValueError:
            status = "格式錯誤"
        else:
            if 0 <= orders <= r["visits"]:
                status = "有效"
                total_visits = total_visits + r["visits"]
                total_orders = total_orders + orders
                if r["visits"] > 0:
                    rate = orders / r["visits"]
            else:
                status = "範圍錯誤"
    counts[status] = counts[status] + 1
    if status == "有效":
        print(r["id"], status, "兌換", orders, "單筆轉換率", rate)
    else:
        print(r["id"], status)

if total_visits == 0:
    overall = None
else:
    overall = total_orders / total_visits
print("四類筆數：", counts, "合計", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"], "/", len(records))
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
print("加總轉換率：", overall)

# ===== 測試二 =====
records[5]["visits"] = 3
print()
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
for r in records:
    orders = None
    rate = None
    if r["raw_orders"] is None:
        status = "缺漏"
    else:
        try:
            orders = int(r["raw_orders"])
        except ValueError:
            status = "格式錯誤"
        else:
            if 0 <= orders <= r["visits"]:
                status = "有效"
                total_visits = total_visits + r["visits"]
                total_orders = total_orders + orders
                if r["visits"] > 0:
                    rate = orders / r["visits"]
            else:
                status = "範圍錯誤"
    counts[status] = counts[status] + 1
    if status == "有效":
        print(r["id"], status, "兌換", orders, "單筆轉換率", rate)
    else:
        print(r["id"], status)

if total_visits == 0:
    overall = None
else:
    overall = total_orders / total_visits
print("四類筆數：", counts, "合計", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"], "/", len(records))
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
print("加總轉換率：", overall)
