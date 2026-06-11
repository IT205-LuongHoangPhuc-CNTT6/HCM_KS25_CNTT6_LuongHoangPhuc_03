def menu():
    print("*"*80)
    print("===== QUẢN LÝ THÔNG TIN KHÁCH HÀNG =====\n"+
          "1. Hiển thị danh sách khách hàng\n"+
          "2. Đăng ký khách hàng mới\n"+
          "3. Cập Nhập thông tin giao dịch\n"+
          "4. Xóa dữ liệu khách hàng\n"+
          "5. Tìm kiếm khách hàng\n"+
          "6. Thống ke phân hạng thành viên\n"+
          "7. Phân hạng khách hàng tự động\n"+
          "8. Thoát chương trình\n")

def validate_check(prompt: str, type_input: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống!!!")
            continue
        
        if user_input == int(user_input):
            try:
                if value <= 0:
                    print("Không được nhập số âm!!!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu nhập không phù hợp! Vui lòng nhập lại!")
                continue
        if user_input == int(user_input):
            try:
                if value <= 0:
                    print("Không được nhập số âm!!!")
                    continue
                return value    
            except ValueError:
                print("Dữ liệu nhập không phù hợp! Vui lòng nhập lại!")
                continue

def display_customer(customer_list):
    print("===== Danh sách Khách hàng =====")
    print(f"{'Mã khách hàng':<20} | {'Họ Tên':<20} | {'SDT':<20} | {'Tổng chi tiêu':<15} | {'Số Lần mua':<10} | {'Tỷ lệ chiết khấu':<10} | {'Hàng thành viên':<10}")
    print("*"*80)

    for cus in customer_list:
        print(f"{cus.get('id'):<20} | {cus.get('name'):<20} | {cus.get('phone'):<20} | {cus.get('total_target'):<15} | {cus.get('number_purchases'):<10} | {cus.get('discount'):<10} | {cus.get('rank'):<10}")
print()

def add_customer(customer_list):
    print("===== THÊM KHÁCH HÀNG MỚI =====")
    while True:
        id_cus = validate_check("Nhập vào mã khách hàng mới: ")
        for cus in customer_list:
            if id_cus.lower() == cus.get("id").lower():
                print("Mã khách hàng này đã tồn tại!")
                break
        else:
            name_cus = validate_check("Nhập vào tên khách hàng: ")
            phone_cus = validate_check("Nhập vào số điện thoại cảu khách hàng: ")
            total_cus = validate_check("Nhập tổng chi tiêu của khách hàng: ", "money")
            amount_cus = validate_check("Nhập số lượng mua của khách: ", "buy")

            new_cus = [
                {
                    "id":id_cus,
                    "name":name_cus,
                    "phone":phone_cus,
                    "total_target":total_cus,
                    "number_purchases":amount_cus
                }
            ]
            customer_list.append(new_cus)
            print(f"Đã thêm thành công khách hàng Mã {id_cus}")
            break


def main():
    customer_list = [
        {"id":"KH001", "name":"Tran Minh Cuong","phone":"0987654321", "total_target": 12500000, "number_purchases": 5, "discount": 0.05, "rank": "Vàng"},
    ]
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                display_customer(customer_list)
            case "2":
                add_customer(customer_list)
            case "3":
                print()
            case "4":
                print()
            case "5":
                print()
            case "6":
                print()
            case "7":
                print()
            case "8":
                print("Thoát chương trình!!!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại!")
main()
