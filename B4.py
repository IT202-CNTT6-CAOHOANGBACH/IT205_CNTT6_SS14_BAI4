"""
Phân tích & Thiết kế Giải pháp
    Hàm phụ trợ: calculate_average(student)
        Input: student (dictionary chứa điểm Toán, Lý, Hóa).
        Output: float (điểm trung bình).
        Luồng xử lý:
            Lấy điểm Toán, Lý, Hóa từ dictionary.
            Tính trung bình = (math + physics + chemistry) / 3.
            Trả về kết quả.
    display_grades(records)
        Input: records (list các dictionary).
        Output: In ra màn hình bảng điểm và học lực, không return.
        Luồng xử lý:
            Nếu danh sách rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
            Duyệt qua từng sinh viên:
            Gọi calculate_average(student) để lấy ĐTB.
            Phân loại học lực theo thang điểm.
            In ra thông tin chi tiết.

    update_student_score(records)
        Input: records (list).
        Output: Cập nhật điểm trong list, không return.
        Luồng xử lý:
            Nhập mã sinh viên, chuẩn hóa (strip + upper).
            Tìm sinh viên theo mã:
            Nếu không thấy → báo lỗi.
        Nếu thấy:
            Hỏi môn cần sửa (1-Toán, 2-Lý, 3-Hóa).
            Nhập điểm mới, kiểm tra hợp lệ (float, 0–10).
            Nếu sai → báo lỗi.
            Nếu đúng → cập nhật và thông báo thành công.

    generate_report(records)
        Input: records (list).
        Output: In báo cáo thống kê, không return.
        Luồng xử lý:
            Nếu danh sách rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
            Duyệt qua danh sách, tính ĐTB từng sinh viên.
            Đếm số lượng qua môn (ĐTB ≥ 5.0) và trượt (ĐTB < 5.0).
            Tính tỷ lệ phần trăm.
            In báo cáo.

    find_valedictorian(records)
        Input: records (list).
        Output: In thông tin thủ khoa, không return.
        Luồng xử lý:
            Nếu danh sách rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
            Duyệt qua danh sách, tính ĐTB từng sinh viên.
            Tìm sinh viên có ĐTB cao nhất.
            In thông tin vinh danh.
"""

# Triển khai code
def menu():
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def validate_score(score_input):
    if score_input.replace('.', '', 1).isdigit():
        score = float(score_input)
        return 0 <= score <= 10
    return False

# Hàm 1: Hiển thị bảng điểm
def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, start=1):
        avg = calculate_average(student)
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{i}. [{student['student_id']}] {student['name']:<15} | Toán: {student['math']:<4} | Lý: {student['physics']:<4} | Hóa: {student['chemistry']:<4} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

# Hàm 2: Cập nhật điểm
def update_student_score(records):
    while True:
        student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
        if len(student_id) == 0:
            print("Mã sinh viên không được bỏ trống")
        else:
            break

    flag = False
    for index, value in enumerate(records):
        if value.get("student_id") == student_id:
            choice = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
            subject_map = {"1": ("math", "Toán"), "2": ("physics", "Lý"), "3": ("chemistry", "Hóa")}
            if choice not in subject_map:
                print("Lựa chọn không hợp lệ!")
                return

            new_score_input = input("Nhập điểm mới: ").strip()
            if not validate_score(new_score_input):
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
                return

            new_score = float(new_score_input)
            subject_key, subject_name = subject_map[choice]   # Lấy cả key và tên tiếng Việt
            value[subject_key] = new_score
            print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{value['name']}' thành {new_score}.")
            flag = True
            break

    if not flag:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")

    

# Hàm 3: Báo cáo thống kê
def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total = len(records)
    passed = sum(1 for s in records if calculate_average(s) >= 5.0)
    failed = total - passed
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed/total*100:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed/total*100:.2f}%)")
    print("----------------------")

# Hàm 4: Tìm thủ khoa
def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = max(records, key=lambda s: calculate_average(s))
    avg = calculate_average(top_student)
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
    print(f" Điểm Trung Bình: {avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")


def main():
    student_records = [
        {
            "student_id": "SV001",
            "name": "Nguyễn Văn A",
            "math": 8.5,
            "physics": 7.0,
            "chemistry": 9.0
        },
        {
            "student_id": "SV002",
            "name": "Trần Thị B",
            "math": 4.0,
            "physics": 5.5,
            "chemistry": 5.0
        },
        {
            "student_id": "SV003",
            "name": "Lê Văn C",
            "math": 9.5,
            "physics": 9.0,
            "chemistry": 8.5
        }
    ]

    while True:
        menu()

        choice = input("Nhập lựa chọn của bạn (1-5): ")
        match choice:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                generate_report(student_records)
            case "4":
                find_valedictorian(student_records)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
       

main()