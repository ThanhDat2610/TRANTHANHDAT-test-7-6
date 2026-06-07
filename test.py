import json
import os


def load_data():
    if os.path.exists("data.json"):
        file = open("data.json", "r", encoding="utf-8")
        data = json.load(file)
        file.close()
        return data
    return []


def save_data(student_list):
    file = open("data.json", "w", encoding="utf-8")
    json.dump(student_list, file, ensure_ascii=False, indent=4)
    file.close()


def calculate_avg(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def classify(avg):
    if avg < 5:
        return "Yeu"
    elif avg < 7:
        return "Trung Binh"
    elif avg < 8:
        return "Kha"
    else:
        return "Gioi"


def find_student(student_list, student_id):
    for student in student_list:
        if student["id"] == student_id:
            return student
    return None


def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhap diem {subject}: "))

            if 0 <= score <= 10:
                return score
            else:
                print("Diem phai nam trong khoang 0-10!")

        except:
            print("Vui long nhap so!")


def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sach rong!")
        return

    print("\nDANH SACH SINH VIEN")
    print("-" * 90)

    print("{:<10}{:<25}{:<10}{:<10}{:<10}{:<10}{:<15}".format(
        "Ma SV",
        "Ten",
        "Toan",
        "Ly",
        "Hoa",
        "DTB",
        "Xep Loai"
    ))

    print("-" * 90)

    for student in student_list:
        print("{:<10}{:<25}{:<10}{:<10}{:<10}{:<10}{:<15}".format(
            student["id"],
            student["ten"],
            student["diem_toan"],
            student["diem_ly"],
            student["diem_hoa"],
            student["diem_tb"],
            student["xep_loai"]
        ))


def add_student(student_list):
    print("\nTHEM SINH VIEN")

    student_id = input("Nhap ma sinh vien: ").strip()

    if find_student(student_list, student_id):
        print("Ma sinh vien da ton tai!")
        return

    name = input("Nhap ten sinh vien: ").strip().title()

    toan = input_score("Toan")
    ly = input_score("Ly")
    hoa = input_score("Hoa")

    avg = calculate_avg(toan, ly, hoa)

    student = {
        "id": student_id,
        "ten": name,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": avg,
        "xep_loai": classify(avg)
    }

    student_list.append(student)

    save_data(student_list)

    print("Them sinh vien thanh cong!")


def update_student(student_list):
    print("\nCAP NHAT SINH VIEN")

    student_id = input("Nhap ma sinh vien can sua: ")

    student = find_student(student_list, student_id)

    if student is None:
        print("Khong tim thay sinh vien!")
        return

    student["diem_toan"] = input_score("Toan")
    student["diem_ly"] = input_score("Ly")
    student["diem_hoa"] = input_score("Hoa")

    avg = calculate_avg(
        student["diem_toan"],
        student["diem_ly"],
        student["diem_hoa"]
    )

    student["diem_tb"] = avg
    student["xep_loai"] = classify(avg)

    save_data(student_list)

    print("Cap nhat thanh cong!")


def delete_student(student_list):
    print("\nXOA SINH VIEN")

    student_id = input("Nhap ma sinh vien can xoa: ")

    student = find_student(student_list, student_id)

    if student is None:
        print("Khong tim thay sinh vien!")
        return

    confirm = input("Ban co chac muon xoa? (y/n): ")

    if confirm.lower() == "y":
        student_list.remove(student)
        save_data(student_list)
        print("Xoa thanh cong!")
    else:
        print("Da huy thao tac.")


def search_student(student_list):
    keyword = input("Nhap ten hoac ma sinh vien: ").lower()

    found = False

    for student in student_list:
        if keyword in student["id"].lower() or keyword in student["ten"].lower():

            if found == False:
                print("\nKET QUA TIM KIEM")
                print("-" * 90)

            found = True

            print(
                student["id"],
                "|",
                student["ten"],
                "|",
                student["diem_tb"]
            )

    if found == False:
        print("Khong tim thay sinh vien!")


def sort_students(student_list):
    print("1. Sap xep theo diem TB giam dan")
    print("2. Sap xep theo ten A-Z")

    choice = input("Nhap lua chon: ")

    if choice == "1":

        n = len(student_list)

        for i in range(n - 1):
            for j in range(n - i - 1):

                if student_list[j]["diem_tb"] < student_list[j + 1]["diem_tb"]:
                    temp = student_list[j]
                    student_list[j] = student_list[j + 1]
                    student_list[j + 1] = temp

        print("Sap xep thanh cong!")

    elif choice == "2":

        n = len(student_list)

        for i in range(n - 1):
            for j in range(n - i - 1):

                if student_list[j]["ten"] > student_list[j + 1]["ten"]:
                    temp = student_list[j]
                    student_list[j] = student_list[j + 1]
                    student_list[j + 1] = temp

        print("Sap xep thanh cong!")

    else:
        print("Lua chon khong hop le!")

    save_data(student_list)


def statistic(student_list):
    gioi = 0
    kha = 0
    tb = 0
    yeu = 0

    for student in student_list:

        if student["xep_loai"] == "Gioi":
            gioi += 1

        elif student["xep_loai"] == "Kha":
            kha += 1

        elif student["xep_loai"] == "Trung Binh":
            tb += 1

        else:
            yeu += 1

    print("\nTHONG KE HOC LUC")
    print("Gioi:", gioi)
    print("Kha:", kha)
    print("Trung Binh:", tb)
    print("Yeu:", yeu)


def highest_lowest(student_list):
    if len(student_list) == 0:
        print("Danh sach rong!")
        return

    max_student = student_list[0]
    min_student = student_list[0]

    for student in student_list:

        if student["diem_tb"] > max_student["diem_tb"]:
            max_student = student

        if student["diem_tb"] < min_student["diem_tb"]:
            min_student = student

    print("\nSINH VIEN DIEM CAO NHAT")
    print(max_student)

    print("\nSINH VIEN DIEM THAP NHAT")
    print(min_student)


def academic_classification(student_list):
    print("\nPHAN LOAI HOC LUC")

    for student in student_list:
        print(
            student["id"],
            "-",
            student["ten"],
            "-",
            student["xep_loai"]
        )


student_list = load_data()

while True:

    print("\n===== QUAN LY SINH VIEN =====")
    print("1. Hien thi danh sach sinh vien")
    print("2. Them moi sinh vien")
    print("3. Cap nhat sinh vien")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Sap xep danh sach")
    print("7. Thong ke diem TB")
    print("8. Sinh vien diem cao nhat/thap nhat")
    print("9. Phan loai hoc luc")
    print("10. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        display_students(student_list)

    elif choice == "2":
        add_student(student_list)

    elif choice == "3":
        update_student(student_list)

    elif choice == "4":
        delete_student(student_list)

    elif choice == "5":
        search_student(student_list)

    elif choice == "6":
        sort_students(student_list)

    elif choice == "7":
        statistic(student_list)

    elif choice == "8":
        highest_lowest(student_list)

    elif choice == "9":
        academic_classification(student_list)

    elif choice == "10":
        print("Cam on ban da su dung chuong trinh!")
        break

    else:
        print("Lua chon khong hop le!")