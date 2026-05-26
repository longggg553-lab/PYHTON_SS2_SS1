from datetime import datetime

print("=== HỆ THỐNG ĐÁNH GIÁ BỆNH NHÂN ===")


# 1. NHẬP THÔNG TIN


ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi_kham = float(input("Nhập chi phí khám: "))


# 2. KIỂM TRA DỮ LIỆU


nam_hien_tai = datetime.now().year

if ten == "":
    print("Lỗi: Tên bệnh nhân không được để trống!")
    exit()

elif nam_sinh < 1900 or nam_sinh > nam_hien_tai:
    print("Lỗi: Năm sinh không hợp lệ!")
    exit()

elif so_ngay_benh < 0:
    print("Lỗi: Số ngày bị bệnh không hợp lệ!")
    exit()

elif nhiet_do < 30 or nhiet_do > 45:
    print("Lỗi: Nhiệt độ không hợp lệ!")
    exit()

elif chi_phi_kham <= 0:
    print("Lỗi: Chi phí khám phải lớn hơn 0!")
    exit()


# 3. TÍNH TOÁN THÔNG TIN


tuoi = nam_hien_tai - nam_sinh

phu_phi = chi_phi_kham * 0.1

tong_chi_phi = chi_phi_kham + phu_phi


# 4. PHÂN LOẠI TÌNH TRẠNG


if nhiet_do > 38 and so_ngay_benh > 3:
    tinh_trang = "Nguy hiểm"

elif nhiet_do > 38:
    tinh_trang = "Sốt cao"

elif nhiet_do > 37.5:
    tinh_trang = "Sốt nhẹ"

else:
    tinh_trang = "Bình thường"


# 5. ĐÁNH GIÁ ƯU TIÊN


if tinh_trang == "Nguy hiểm":
    if tuoi > 60:
        uu_tien = "Cấp cứu"
    else:
        uu_tien = "Ưu tiên cao"
else:
    uu_tien = "Bình thường"


# 6. ĐÁNH GIÁ CHI PHÍ


muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"


# 7. HIỂN THỊ KẾT QUẢ


print("\n========== KẾT QUẢ ĐÁNH GIÁ ==========")

print(f"Tên bệnh nhân     : {ten}")
print(f"Tuổi              : {tuoi}")
print(f"Số ngày bị bệnh   : {so_ngay_benh}")
print(f"Nhiệt độ cơ thể   : {nhiet_do}°C")

print(f"\nChi phí khám      : {chi_phi_kham} VND")
print(f"Phụ phí (10%)     : {phu_phi} VND")
print(f"Tổng chi phí      : {tong_chi_phi} VND")

print(f"\nTình trạng sức khỏe : {tinh_trang}")
print(f"Mức độ ưu tiên      : {uu_tien}")
print(f"Mức chi phí         : {muc_chi_phi}")

print("======================================")