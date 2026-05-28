# Chương trình cũ sai vì đang duyệt theo thứ tự:
# for thang in range(...):
#     for chi_nhanh in range(...):
# VD: 3 lần lặp tháng 1 -> 3 lần tháng 2 -> 3 lần tháng 3
# Cần phải lặp theo thứ tự: tháng1_cn1, tháng1_cn2, tháng1_cn3 -> tháng 2
# Vì vậy:
# Vòng lặp ngoài: duyệt theo chi nhánh
# Vòng lặp trong: duyệt theo tháng
# Đề xuất giải pháp
# Dùng vòng lặp ngoài để duyệt theo chi nhánh
# Dùng vòng lặp trong để duyệt theo tháng
# Dùng biến result để lưu trữ kết quả dưới dạng chuỗi
# Nếu doanh thu <= 0 thì in thông báo và bỏ qua

branch_count = int(input("Nhập số lượng chi nhánh: "))
months_count = 3

result = ""
if (branch_count <= 0):
    print("So luong chi nhanh khong hop le")
else:
    for i in range (1, branch_count + 1):
        for j in range (1, months_count + 1):
            revenue = int(input(f"Nhập doanh thu Chi nhánh {i}, tháng {j}: "))
            if (revenue <= 0):
                print("Doanh thu khong hop le")
                continue
            result += f"Chi nhánh {i}, tháng {j}: {revenue} VND\n"
print("\n------- Ket Qua--------- \n")
print(result)

