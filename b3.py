#phân tích 
#input
#dữ liệu đầu vào dùng str
#lựa chọn trên menu
#output in ra menu 
#chức năng 1 là in ra chuỗi ban đầu
#chức năng 2 là in ra báo cáo đã chuẩn hóa dữ liệu
#chức năng 3 in ra nhân viên trong phòng nhân sự nếu có

#đề xuất giải pháp và luồng hoạt động
#để tách chuỗi giữa các nhân viên với nhau dùng split("|") vì các nhân viên được ngăn cách với nhau bới |
#để tách các thông tin của nhân viên cách nhau bởi dấu(;) thì dùng split(";")
#chuẩn hóa dữ liệu. dùng strip()để xóa khoảng trắng khi cắt chuỗi, số điện thoại thì dùng replace, dùng isdigit để kiểm tra sdt hợp lệ
# tìm kiếm nhân viên theo Id nếu thấy thì hiển thị còn k thấy thì thông báo không tìm thấy nhân viên

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

op = 0
while op != 4:
    print("=====HỆ THỐNG QUẢN LÍ NHÂN SỰ=====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. thoát chương trình")

    op = int(input("Nhập lựa chọn: "))

    match op:

        case 1:
            print(raw_data)

        case 2:
            employee = raw_data.split("|")
            for employee in employee:
                information = employee.split(";")
                employee_id = information[0].upper().strip()
                full_name = information[1].strip().title()
                phone_number = information[2].strip().replace("-", "")
                if phone_number.isdigit():
                    phone_number = "******" + phone_number[-4:]
                else:
                    phone_number = "Invalid Format"
                department = information[3].strip().upper()

                print(f"employee_id:{employee_id} full_name:{full_name} phone_number:{phone_number} department:{department}")

        case 3:

            search_id = input("Nhập id cần tìm kiếm: ").strip().upper()

            employee_list = raw_data.split("|")

            for employee in employee_list:
                information = employee.split(";")
                employee_id = information[0].strip().upper()
                full_name = information[1].strip().title()
                phone_number = information[2].strip().replace("-", "")
                if phone_number.isdigit():
                    phone_number = "******" + phone_number[-4:]
                else:
                    phone_number = "Invalid Format"
                department = information[3].strip().upper()
                if search_id == employee_id:
                    print(f"{employee_id}")
                    print(f"{full_name}")
                    print(f"{phone_number}")
                    print(f"{department}")

                    break

            else:
                print("Không tìm thấy nhân viên")

        case 4:
            print("thoát chương trình")

        case _:
            print("vui lòng nhập lại lựa chọn")