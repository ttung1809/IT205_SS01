import random

print("--- HỆ THỐNG QUẢN LÝ BỆNH NHÂN ---")

# ==============================
# KHỐI NHẬP DỮ LIỆU
# ==============================

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year = int(input("Nhập năm sinh: "))
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
medical_fee = float(input("Nhập chi phí khám: "))

# ==============================
# KHỐI TẠO MÃ BỆNH NHÂN
# ==============================

random_number = random.randint(100, 999)
patient_id = "BN" + str(birth_year) + str(random_number)

# ==============================
# KHỐI HIỂN THỊ THẺ BỆNH NHÂN
# ==============================

print()
print("--- THẺ BỆNH NHÂN ---")
print("Mã BN      :", patient_id)
print()
print("Tên        :", patient_name, "(" + type(patient_name).__name__ + ")")
print("Giới tính  :", gender, "(" + type(gender).__name__ + ")")
print("Năm sinh   :", birth_year, "(" + type(birth_year).__name__ + ")")
print("Điện thoại :", phone_number, "(" + type(phone_number).__name__ + ")")
print("Email      :", email, "(" + type(email).__name__ + ")")
print("Triệu chứng:", symptom, "(" + type(symptom).__name__ + ")")
print("Chi phí    :", medical_fee, "VND", "(" + type(medical_fee).__name__ + ")")