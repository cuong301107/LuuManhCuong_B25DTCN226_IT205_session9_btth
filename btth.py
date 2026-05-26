branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #(Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False]                 #(True là Đạt chỉ tiêu, False là Không đạt)

total_revenues = sum(daily_revenues)

while True:
    choice=input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """)
    match choice:
        case "1":
            print("-------------- BÁO CÁO DOANH THU TỔNG HỢP --------------")
            print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<15} | {'Trạng Thái':<8}")
            print("--------------------------------------------------------")
            for i in range (len(branch_names)):
                print(f'{branch_names[i]:<25} | {daily_revenues[i]:<15} | {'Đạt' if target_achieved[i] == True else 'Không đạt'}')
            print("--------------------------------------------------------")
        case "2":
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            print("\n===== THỐNG KÊ DOANH THU =====")
            print(f"Chi nhánh doanh thu CAO NHẤT: {branch_names[max_index]} - {max_revenue} VNĐ")
            print(f"Chi nhánh doanh thu THẤP NHẤT: {branch_names[min_index]} - {min_revenue} VNĐ")
        case "3":
            failed_branches = []

            for i in range(len(branch_names)):
                if not target_achieved[i]:
                    failed_branches.append(branch_names[i])

            print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")
            print(failed_branches)
            print(f'Tổng doanh thu: {total_revenues} VNĐ')
        case "4":
            print('ghi nhận dữ liệu hoàn tất')
            break
        case _:
            print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')