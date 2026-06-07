# ================= DATA =================
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def menu():
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN =====")
    print("1. Hiển thị danh sách")
    print("2. Thêm bệnh nhân")
    print("3. Cập nhật chẩn đoán")
    print("4. Tìm kiếm theo bệnh")
    print("5. Thoát")
    return input("Chọn chức năng (1-5): ")


def validate_gender(gender_input):
    return gender_input.strip().lower() in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()
    for i, p in enumerate(patient_list):
        if p[0] == patient_id:
            return i
    return -1


def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân.")
        return

    print("\n----- DANH SÁCH BỆNH NHÂN -----")
    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")


def add_patient(patient_list):
    print("\n----- THÊM BỆNH NHÂN -----")
    while True :
        patient_id = input("Nhập mã BN: ").strip().upper()
        if not patient_id:
            print("Mã không được để trống!")
            continue
        if find_patient_index(patient_list, patient_id) != -1:
            print("Mã đã tồn tại!")
            continue
        break

    while True :
        name = input("Nhập tên: ").strip().title()
        if not name:
            print("Tên không được để trống!")
            continue
        break

    while True:
        gender_input = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gender_input):
            gender = gender_input.strip().capitalize()
            break
        print("Giới tính không hợp lệ!")

    while True:
        disease = input("Nhập bệnh: ").strip().capitalize()
        if not disease:
            print("Chẩn đoán không được để trống!")
            continue
        break

    patient_list.append([patient_id, name, gender, disease])
    print("Thêm thành công!")


def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT -----")

    patient_id = input("Nhập mã BN: ").strip()
    if not patient_id:
        print("Mã không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print("Không tìm thấy!")
        return

    print("Tên:", patient_list[index][1])
    print("Bệnh hiện tại:", patient_list[index][3])

    new_disease = input("Nhập bệnh mới: ").strip().capitalize()
    if not new_disease:
        print("Không được để trống!")
        return

    patient_list[index][3] = new_disease
    print("Cập nhật thành công!")


def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM -----")

    keyword = input("Nhập từ khóa: ").strip()
    if not keyword:
        print("Từ khóa không được để trống!")
        return

    keyword = keyword.lower()
    count = 0

    for i, p in enumerate(patient_list, 1):
        if keyword in p[3].lower():
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")
            count += 1

    if count == 0:
        print("Không tìm thấy.")

    print(f"Tổng: {count} bệnh nhân")


while True:
    choice = menu()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    match int(choice):
        case 1:
            display_patients(patients)

        case 2:
            add_patient(patients)

        case 3:
            update_diagnosis(patients)

        case 4:
            search_by_disease(patients)

        case 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")