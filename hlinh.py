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
    
    # TỰ ĐỘNG ĐẾM SỐ THỨ TỰ FILE TIẾP THEO (1, 2, 3...)
    counter = 1
    while os.path.exists(f"baccarat_{counter}.txt"):
        counter += 1
    filename = f"baccarat_{counter}.txt"
    
    line = "=" * 60
    dash = "-" * 60
    
    p1 = [line, "THONG KE CAU BACCARAT (30 BAN)", f"Thoi gian lay: {now}", f"Cap nhat tu API: {last_update}", line, ""]
    p1.append(f"{'BAN':<8} {'CHUOI KET QUA (B=Banker, P=Player, T=Tie)'}")
    p1.append(dash)

    for item in tables:
        table_id = item.get('table', 'N/A')
        result_str = item.get('result', '')
        p1.append(f"Ban {table_id:<5} : {result_str}")

    p1.append("")
    p1.append(line)
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(p1))
    print(f"=> Thanh cong! Da tao file: {filename}")
else:
    print("Loi: Khong lay duoc du lieu tu API Baccarat.")