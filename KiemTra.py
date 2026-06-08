students = [
    {
        "id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0,
        "avg": 8.17,
        "rank": "Giỏi"
    }
]

def is_valid_score(score):
    if score.count(".") <= 1:
        return score.replace(".", "").isdigit()
    return False

def input_score(subject):
    while True:
        score = input(f"Nhập điểm môn {subject}: ").strip()
        if is_valid_score(score):
            score = float(score)
            if 0 <= score <= 10:
                return score
        print("Điểm phải từ 0 đến 10!")

def calculate_avg(math, physics, chemistry):
    return round((math + physics + chemistry) / 3, 2)

def classify(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 7:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["id"] == student_id:
            return student
    return None

def show_students(student_list):
    if not student_list:
        print("\nDanh sách sinh viên trống!")
        return
    print("=" * 84)
    print("| {:<8}| {:<25}| {:<6}| {:<6}| {:<6}| {:<6}| {:<12}|".format(
        "Mã SV","Họ tên","Toán","Lý","Hóa","ĐTB","Xếp loại"
    ))
    print("-" * 84)
    for student in student_list:
        print("| {:<8}| {:<25}| {:<6}| {:<6}| {:<6}| {:<6}| {:<12}|".format(
            student["id"],
            student["name"],
            student["math"],
            student["physics"],
            student["chemistry"],
            student["avg"],
            student["rank"]
        ))
    print("=" * 84)


def add_student(student_list):
    while True:
        student_id = input("Nhập mã sinh viên: ").strip().upper()
        if student_id == "":
            print("Mã sinh viên không được trống!")
            continue
        if find_student_by_id(student_list, student_id):
            print("Mã sinh viên đã tồn tại!")
            continue
        break
    while True:
        name = input("Nhập họ tên sinh viên mới: ").strip().title()
        if name == "":
            print("Tên không được trống!")
            continue
        break
    math = input_score("Toán")
    physics = input_score("Lý")
    chemistry = input_score("Hóa")

    avg = calculate_avg(math, physics, chemistry)
    rank = classify(avg)

    student_list.append({
        "id": student_id,
        "name": name,
        "math": math,
        "physics": physics,
        "chemistry": chemistry,
        "avg": avg,
        "rank": rank
    })
    print("Thêm sinh viên thành công!")

def update_student(student_list):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    student = find_student_by_id(student_list, student_id)
    if not student:
        print("Không tìm thấy sinh viên này!")
        return

    student["math"] = input_score("Toán")
    student["physics"] = input_score("Lý")
    student["chemistry"] = input_score("Hóa")

    student["avg"] = calculate_avg(
        student["math"],
        student["physics"],
        student["chemistry"]
    )
    student["rank"] = classify(student["avg"])
    print("Cập nhật thành công!")

def delete_student(student_list):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    student = find_student_by_id(student_list, student_id)
    if not student:
        print("Không tìm thấy sinh viên này!")
        return
    confirm = input("Bạn có chắc muốn xóa? (Y/N): ").upper()
    if confirm == "Y":
        student_list.remove(student)
        print("Đã xóa sinh viên!")
    else:
        print("Đã hủy thao tác xóa sinh viên!")


def statistics(student_list):
    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0
    for student in student_list:
        if student["rank"] == "Giỏi":
            gioi += 1
        elif student["rank"] == "Khá":
            kha += 1
        elif student["rank"] == "Trung bình":
            trung_binh += 1
        else:
            yeu += 1
    print("\n===== THỐNG KÊ HỌC LỰC =====")
    print("Giỏi      :", gioi)
    print("Khá       :", kha)
    print("Trung bình:", trung_binh)
    print("Yếu       :", yeu)


def recalculate_rank(student_list):
    for student in student_list:
        student["avg"] = calculate_avg(
            student["math"],
            student["physics"],
            student["chemistry"]
        )
        student["rank"] = classify(student["avg"])
    print("Đã phân loại lại toàn bộ sinh viên!")

def menu():
    while True:
        print()
        choice = input("""
===== QUẢN LÝ SINH VIÊN =====
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê học lực
7. Phân loại lại
8. Thoát
=============================
Chọn chức năng (1-8): """)
        match choice:
            case "1":
                show_students(students)
            case "2":
                add_student(students)
            case "3":
                update_student(students)
            case "4":
                delete_student(students)
            case "6":
                statistics(students)
            case "7":
                recalculate_rank(students)
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

menu()