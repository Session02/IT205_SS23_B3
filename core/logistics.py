import math

def display_logistics(flight_list):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("Không có chuyến bay nào trong hệ thống.")
        return
        
    for index, flight in enumerate(flight_list, 1):
        water_blocks = math.ceil(flight["passengers"] / 10)
        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {water_blocks} thùng nước.")