print("===== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN =====")

# Nhập thông tin bệnh nhân
patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám chỉ định: ")

# Hiển thị phiếu khám bệnh điện tử
print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print("Tiếp nhận bệnh nhân thành công!\n")

print("Bệnh nhân:", patient_name, end=" - ")
print("Mã BA:", medical_code, end=" - ")
print("Chuyển tới:", department)

print("\n==================================")