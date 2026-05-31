# ==========================================
# HỆ THỐNG CHUẨN HÓA MÃ ĐĂNG KÝ KHÓA HỌC
# ==========================================

# Nhập số lượng phiếu đăng ký cần xử lý
registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

# Edge case 1: số lượng phiếu không hợp lệ
if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    # Duyệt qua từng phiếu đăng ký
    for registration_index in range(1, registration_count + 1):
        print(f"\nPhiếu đăng ký {registration_index}:")

        raw_registration = input("Nhập chuỗi đăng ký: ")

        # Tách chuỗi theo dấu |
        parts = raw_registration.split("|")

        # Edge case 2: không đủ 4 phần dữ liệu
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        # Chuẩn hóa từng phần dữ liệu
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        # Edge case 3: email không có @
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        # Edge case 4: mã học viên quá ngắn
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        # Tạo mã xác nhận
        confirmation_code = student_code + "_" + course_name.upper().replace(" ", "-")

        # In phiếu đăng ký đã chuẩn hóa
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirmation_code)