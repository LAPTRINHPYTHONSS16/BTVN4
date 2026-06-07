import datetime

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for i, r in enumerate(records, 1):
        parts = r.split('-')
        print(f"{i}. [{parts[0]}] {parts[1]:<12} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
    print("--------------------------------------------------------------------------")

def find_patient_index(records, pid):
    for i, r in enumerate(records):
        if r.startswith(pid.upper() + "-"):
            return i
    return -1

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    ma = input("Nhập mã bệnh nhân: ").strip().upper()
    if find_patient_index(records, ma) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    
    ten = input("Nhập tên bệnh nhân: ").replace('-', ' ').title()
    nam = input("Nhập năm sinh: ")
    curr_year = datetime.date.today().year
    
    if not nam.isdigit() or not (1900 <= int(nam) <= curr_year):
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    
    benh = input("Nhập chẩn đoán: ").replace('-', ' ').capitalize()
    new_record = f"{ma}-{ten}-{nam}-{benh}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    ma = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    idx = find_patient_index(records, ma)
    
    if idx == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma}!")
        return
    
    parts = records[idx].split('-')
    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    new_benh = input("Nhập chẩn đoán mới: ").replace('-', ' ').capitalize()
    
    # Cập nhật: Tách - Thay - Ghép
    parts[3] = new_benh
    records[idx] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    tre_em, truong_thanh, cao_tuoi = 0, 0, 0
    curr_year = datetime.date.today().year
    
    for r in records:
        nam_sinh = int(r.split('-')[2])
        tuoi = curr_year - nam_sinh
        if tuoi < 16: tre_em += 1
        elif 16 <= tuoi <= 60: truong_thanh += 1
        else: cao_tuoi += 1
        
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

# --- CHƯƠNG TRÌNH CHÍNH ---
patient_records = ["BN001-Nguyen Van A-1985-Viem Phoi", "BN002-Tran Thi B-1990-Sot Xuat Huyet", "BN003-Le Van C-2015-Viem Phe Quan"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án\n2. Thêm hồ sơ bệnh nhân mới\n3. Cập nhật chẩn đoán theo Mã BN\n4. Báo cáo phân loại theo độ tuổi\n5. Thoát")
    choice = input("Chọn chức năng (1-5): ")
    
    if choice == '1': display_records(patient_records)
    elif choice == '2': add_patient(patient_records)
    elif choice == '3': update_diagnosis(patient_records)
    elif choice == '4': generate_age_report(patient_records)
    elif choice == '5':
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else: print("Lựa chọn không hợp lệ!")