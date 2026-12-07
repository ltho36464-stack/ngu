import urllib.request
import json
import datetime
import os

url = "https://bcrsexy.onrender.com/api/baccarat"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
res = urllib.request.urlopen(req)
json_data = json.loads(res.read().decode())

tables = json_data.get('data', [])
last_update = json_data.get('lastUpdate', '')

if tables:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # TỰ ĐỘNG ĐẾM SỐ THỨ TỰ FILE
    counter = 1
    while os.path.exists(f"baccarat_{counter}.txt"):
        counter += 1
    filename = f"baccarat_{counter}.txt"
    
    line = "=" * 50
    dash = "-" * 50
    
    # PHẦN 1: DANH SÁCH CẦU TỪNG BÀN
    p1 = [line, "DANH SACH CAU BACCARAT (30 BAN)", f"Thoi gian lay: {now}", f"Cap nhat tu API: {last_update}", line, ""]
    p1.append(f"{'BAN':<8} {'CHUOI KET QUA (B=Banker, P=Player, T=Tie)'}")
    p1.append(dash)

    # Biến đếm tổng số lượng B, P, T trên toàn bộ các bàn
    total_B = 0
    total_P = 0
    total_T = 0

    for item in tables:
        table_id = item.get('table', 'N/A')
        result_str = item.get('result', '')
        
        # Cộng dồn số lượng B, P, T của từng bàn vào tổng
        total_B += result_str.count('B')
        total_P += result_str.count('P')
        total_T += result_str.count('T')
        
        p1.append(f"Ban {table_id:<5} : {result_str}")

    # PHẦN 2: THỐNG KÊ TỔNG HỢP
    total_cards = total_B + total_P + total_T
    p2 = ["", line, "THONG KE TONG HOP", dash]
    
    if total_cards > 0:
        b_pct = round((total_B / total_cards) * 100, 2)
        p_pct = round((total_P / total_cards) * 100, 2)
        t_pct = round((total_T / total_cards) * 100, 2)
        
        p2.append(f"Tong so luong ket qua (30 ban): {total_cards}")
        p2.append(f"BANKER (B): {total_B} ({b_pct}%)")
        p2.append(f"PLAYER (P): {total_P} ({p_pct}%)")
        p2.append(f"TIE (T)   : {total_T} ({t_pct}%)")
    else:
        p2.append("Khong co du lieu de thong ke.")

    p2.append("")
    p2.append(line)
    
    # Gộp tất cả lại và lưu file
    report = "\n".join(p1) + "\n" + "\n".join(p2)
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"=> Thanh cong! Da tao file: {filename}")
else:
    print("Loi: Khong lay duoc du lieu tu API Baccarat.")