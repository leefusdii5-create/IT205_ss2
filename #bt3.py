print("=== HỆ THỐNG PHÂN LUỒNG KHÁM BỆNH ===")

patient_name = input("Nhập họ và tên bệnh nhân: ").strip()
patient_age = int(input("Nhập tuổi bệnh nhân: "))

if patient_name == "" or patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")
    print("Họ và tên:", patient_name)
    print("Tuổi:", patient_age)
    print("Kết quả phân luồng:", classification)
