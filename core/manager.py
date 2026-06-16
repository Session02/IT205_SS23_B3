import datetime

def check_duplicate_id(flight_id, flight_list):
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == clean_id:
            return True
    return False

def add_flight(flight_list):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    raw_id = input("Nhập mã chuyến bay: ")
    if check_duplicate_id(raw_id, flight_list):
        print("Lỗi: Mã chuyến bay đã tồn tại trong hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        
        datetime.datetime.strptime(depart_time_str.strip(), "%Y-%m-%d %H:%M:%S")
        
        duration_min = int(input("Nhập số phút bay: "))
        
        new_flight = {
            "flight_id": raw_id.strip().upper(),
            "passengers": passengers,
            "depart_time": depart_time_str.strip(),
            "duration_min": duration_min
        }
        
        flight_list.append(new_flight)
        print(f">> Thêm chuyến bay {new_flight['flight_id']} thành công!")
        
    except ValueError:
        print("Lỗi: Sai định dạng dữ liệu hoặc định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")