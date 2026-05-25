raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT ".strip()
print("""===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình""")
while True:
    choice=int(input('Nhập vào lựa chọn của bạn'))
    match choice:
        case 1:
            print(raw_data)
        case 2:
            for nhan_vien in raw_data.split("|"):
                     ID    = nhan_vien.split(';')[0].strip().upper()
                     name  = nhan_vien.split(';')[1].strip().title()
                     phone = nhan_vien.split(';')[2].strip()
                     phong = nhan_vien.split(';')[3].strip().upper()

            if phone.isdigit():
                             phone_chuan = "******" + phone[6:]
            else:
                             phone_chuan = "INVALID"

            print(f"ID: {ID} | Tên: {name} | SĐT: {phone_chuan} | Phòng: {phong}")
        case 3:
            search=input('Nhập id cần tìm').strip().upper()
            find=False
            for nhan_vien in raw_data.split("|"):
                     ID    = nhan_vien.split(';')[0].strip().upper()
                     name  = nhan_vien.split(';')[1].strip().title()
                     phone = nhan_vien.split(';')[2].strip()
                     phong = nhan_vien.split(';')[3].strip().upper()
                     if(search==ID):
                             find = True
                             if phone.isdigit():
                                 phone_chuan = "******" + phone[6:]
                             else:
                                 phone_chuan = "INVALID"
                                 print(f"ID: {ID} | Tên: {name} | SĐT: {phone_chuan} | Phòng: {phong}")
                                 break

            if not find:
                print("Không tìm thấy nhân viên")
        case 4:
            break
        case _:
            print('Không hợp lệ')