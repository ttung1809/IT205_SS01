print("=== HỆ THỐNG TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU ===")

patient_id = input("Nhập mã bệnh nhân: ")

temperature_input = input("Nhập nhiệt độ cơ thể: ")
heart_rate_input = input("Nhập nhịp tim: ")

temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

print()
print("==============================================")
print("        THÔNG TIN SINH HIỆU BỆNH NHÂN")
print("==============================================")
print("Mã bệnh nhân       :", patient_id)
print("Nhiệt độ cơ thể    :", temperature)
print("Kiểu dữ liệu       :", type(temperature))
print("Nhịp tim           :", heart_rate)
print("Kiểu dữ liệu       :", type(heart_rate))
print("Trạng thái         : Dữ liệu đã được chuẩn hóa")
print("==============================================")