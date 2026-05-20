'''
1. Phân tích lỗi
    1.1. Dò luồng thực thi của chương trình (trace code) khi nhập số ngày công = 0
        khi nhập working_days = 0 
        kiểm tra điều kiện và in ra cảnh báo
        sau khi in ra cảnh báo sẽ tiếp tục chãy xuống câu lệnh dưới
        gửi email chúc mừng

    1.2. Giải thích tại sao hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã vào nhánh cảnh báo
        Do sau khi if chương trình không có lệnh điều hướng nên chương trình chạy tiếp các câu lệnh dưới

    1.3. Chỉ ra vấn đề liên quan đến cấu trúc điều kiện trong vòng lặp
        Vần đề liên quan đến cấu trúc điều kiện trong vòng lặp là sau khi in ra cảnh báo không dừng lại mà chạy tiếp các câu lệnh phía sau
'''
# 2. sửa code

print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT ---")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, " -- ")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BÁO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tien thưởng!")
        print("---------------------------------------------\n")

print("Đa hoan tat qua trình duyệt thưởng cho 3 nhân viên!")

