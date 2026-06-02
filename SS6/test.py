#CÂU 1: TÍNH TIỀN THANH TOÁN
don_gia  = float(input("Nhập đơn giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))

tong_tien = don_gia * so_luong

if tong_tien >= 1000000:
    tien_giam       = tong_tien * 0.1
    tien_thanh_toan = tong_tien - tien_giam
    print("Tổng tiền: " + str(tong_tien) + " VND")
    print("Giảm giá 10%: " + str(tien_giam) + " VND")
else:
    tien_thanh_toan = tong_tien
    print("Tổng tiền: " + str(tong_tien) + " VND")
    print("Không được áp dụng khuyến mãi.")

print("Số tiền thanh toán: " + str(tien_thanh_toan) + " VND")

print("\n" + "*"*36 + "\n")

#CÂU 2:
MAT_KHAU_DUNG  = "123456"   
SO_LAN_TOI_DA  = 3          

so_lan_sai = 0              

while so_lan_sai < SO_LAN_TOI_DA:
    mat_khau_nhap = input("Nhập mật khẩu: ")

    if mat_khau_nhap == MAT_KHAU_DUNG:
        print("Đăng nhập thành công!")
        break                          

    else:
        so_lan_sai += 1
        so_lan_con_lai = SO_LAN_TOI_DA - so_lan_sai

        if so_lan_con_lai > 0:
            print(f"Mật khẩu sai, vui lòng nhập lại! "
                  f"(Còn {so_lan_con_lai} lần thử)")
        else:
            print("Tài khoản đã bị khóa!")  


print("\n" + "="*36 + "\n")