import os

def initialize_log_directory():
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    directory_name = "aviation_logs"
    
    if not os.path.exists(directory_name):
        print(f"[SYSTEM] Thư mục '{directory_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(directory_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục '{directory_name}' đã tồn tại, bỏ qua bước khởi tạo.")