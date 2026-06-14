from math import sqrt
import os
import datetime
shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]
os.makedirs("logs", exist_ok=True)
for shipment in shipments:
    lat_diff = shipment["to_lat"] - shipment["from_lat"]
    lon_diff = shipment["to_lon"] - shipment["from_lon"]

    distance_km = sqrt(lat_diff ** 2 + lon_diff ** 2) * 111
    depart_time = datetime.datetime.strptime(
        shipment["depart"],
        "%Y-%m-%d %H:%M:%S"
    )
    deadline = datetime.datetime.strptime(
        shipment["deadline"],
        "%Y-%m-%d %H:%M:%S"
    )
    hours_needed = distance_km / 60
    eta = depart_time + datetime.timedelta(hours=hours_needed)
    print(f"Xe {shipment['id']}")
    print(f"Khoảng cách: {distance_km:.2f} km")
    print(f"ETA: {eta}")
    if eta > deadline:
        print("Trạng thái: Trễ hạn")
    else:
        print("Trạng thái: Đúng hạn")

("""
form math import được coi là anti-pattern vì: import toàn bộ hàm, biến của moduel vào namespace hiện tại -> dễ gây xung đột tên với các biến hoặc hàm -> khó biết một hàm đến từ đâu thì đọc code -> làm code khó bảo trì và debug
gợi ý cách improt: import math hoặc import math import sqrt

Để biến một thư mục thông thường thành một Package, ta cần tạo tệp: __init__.py
Vai trò : đánh dấu thư mục là 1 package python

""")