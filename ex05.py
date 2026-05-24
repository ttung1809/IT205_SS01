# ==============================
# KHỐI KHỞI TẠO
# ==============================

print("==============================================")
print("   KIOSK TỰ PHỤC VỤ - BỆNH VIỆN SỨC KHỎE VÀNG")
print("==============================================")
print("Xin chào quý khách!")
print("Vui lòng nhập thông tin theo hướng dẫn bên dưới.")
print("Lưu ý: Với số thập phân, vui lòng dùng dấu chấm. Ví dụ: 37.5")
print()

# ==============================
# KHỐI THU THẬP DỮ LIỆU
# ==============================

patient_name = input("Vui lòng nhập họ tên đầy đủ của bệnh nhân. Ví dụ: Nguyễn Văn An: ")
patient_id = input("Vui lòng nhập mã bệnh nhân. Ví dụ: BN999: ")
department_name = input("Vui lòng nhập khoa/phòng khám cần khám. Ví dụ: Khoa Nội: ")

body_temperature_input = input("Vui lòng nhập nhiệt độ cơ thể dạng số thập phân. Ví dụ: 37.5: ")
heart_rate_input = input("Vui lòng nhập nhịp tim dạng số nguyên. Ví dụ: 85: ")
body_weight_input = input("Vui lòng nhập cân nặng dạng số thập phân. Ví dụ: 65.5: ")

# ==============================
# KHỐI XỬ LÝ ÉP KIỂU
# ==============================

body_temperature = float(body_temperature_input)
heart_rate = int(heart_rate_input)
body_weight = float(body_weight_input)

# ==============================
# KHỐI HIỂN THỊ PHIẾU KHÁM BỆNH
# ==============================

print()
print("==============================================")
print("           PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("==============================================")
print("Họ và tên bệnh nhân :", patient_name)
print("Mã bệnh nhân        :", patient_id)
print("Khoa/Phòng khám     :", department_name)
print("----------------------------------------------")
print("Nhiệt độ cơ thể     :", body_temperature, "°C")
print("Nhịp tim            :", heart_rate, "lần/phút")
print("Cân nặng            :", body_weight, "kg")
print("----------------------------------------------")
print("Trạng thái          : Tiếp nhận thành công")
print("Cảm ơn quý khách đã sử dụng Kiosk tự phục vụ.")
print("==============================================")

# ==============================
# KHỐI HIỂN THỊ LOG HỆ THỐNG
# ==============================

print()
print("==============================================")
print("        LOG HỆ THỐNG - KIỂM TRA DỮ LIỆU")
print("==============================================")
print("patient_name       =", patient_name, "| type:", type(patient_name))
print("patient_id         =", patient_id, "| type:", type(patient_id))
print("department_name    =", department_name, "| type:", type(department_name))
print("body_temperature   =", body_temperature, "| type:", type(body_temperature))
print("heart_rate         =", heart_rate, "| type:", type(heart_rate))
print("body_weight        =", body_weight, "| type:", type(body_weight))
print("==============================================")