cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    check_decision = input("========================================================\n"
                           "            SHOPEE CART MANAGEMENT SYSTEM               \n"
                           "========================================================\n"
                           "1. Xem chi tiết giỏ hàng & Tính tổng tiền   \n"
                           "2. Thêm sản phẩm mới / Cộng dồn số lượng     \n"
                           "3. Cập nhật số lượng của một sản phẩm        \n"
                           "4. Xóa sản phẩm khỏi giỏ hàng   \n"
                           "5. THoát chương trình   \n"
                           "========================================================\n"
                           "Mời bạn chọn chức năng (1-5): "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không tồn tại chỉ chọn từ 1 đến 5!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                total_paid = 0
                print("--- CHI TIẾT GIỎ HÀNG ---\n"
                      "STT | Mã SP | Tên sản phẩm           | SL | Đơn giá     | Thành tiền\n"
                      "---------------------------------------------------------------------------"
                      )
                for i in cart_items:
                    each_paid = 0
                    each_paid += i[3]*i[2]
                    total_paid += i[3] * i[2]
                    print(f"{cart_items.index(i)+1}   |  {i[0]}   | {i[1]}      | {i[2]} | {i[3]} | {each_paid}    ")
                print("---------------------------------------------------------------------------\n"
                      f"Tổng số lượng sản phẩm trong giỏ: {len(cart_items)}"
                      f"Tổng tiền thanh toán: {total_paid}"
                      )
            case 2:
                found = False
                add_to_cart = []
                new_id = input("Nhập vào mã sản phẩm: ").strip().upper()
                new_name = input("Nhập vào tên sản phẩm: ").strip()
                while True:
                    new_quantity = int(input("Nhập vào số lượng sản phẩm: "))
                    if new_quantity <=0:
                        print("Số lượng cần phải có ít nhất 1 sản phẩm")
                    else:
                        break
                while True:
                    new_price = int(input("Nhập vào đơn giá của sản phẩm: "))
                    if new_price < 0: 
                        print("Giá tiền cần phải lớn hơn hoặc bàng 0")
                    else:
                        break
                for i in cart_items:
                    if i[0] == new_id:
                        found =True
                        i[2]+=new_quantity
                        break
                print(f"Đã thêm sản phẩm có mã {new_id}")
                if not found:
                    cart_items.append([new_id,new_name,new_quantity,new_price])
            case 3:
                found = False
                change_id = input("Nhập vào mã sản phẩm cần sửa: ").strip().upper()
                change_quantity = int(input("Nhập vào số lượng cần thay đổi: "))
                for i in cart_items:
                    if i[0] == change_id:
                        found = True
                        i[2] = change_quantity
                        break
                    print(f"Đã sửa sản phẩm có mã {change_id}")
                if not found:
                    print(f"Không tìm thấy sản phẩm {change_id}")
            case 4:
                found = False
                del_id = input("Nhập vào mã sản phẩm muốn xóa: ").strip().upper()
                for i in cart_items:
                    if i[0] == del_id:
                        found = True
                        cart_items.pop(cart_items.index(i))
                        break
                    print(f"Đã xóa sản phẩm có mã {del_id}")
                if not found: 
                    print(f"Không tìm thấy sản phẩm có mã {del_id}")
            case 5:
                print("Thoát chươg trình")
                break
            case _:
                print("Lựa chọn không tồn tại chỉ chọn từ 1 đến 5!")

'''
Cách giái quyết các vấn đề bẫy dữ liệu đưa ra:
Bẫy 1 - Nhập số lượng hoặc đơn giá âm: 
    sử dụng vòng lặp while kết hợp với if-else để kiểm tra điều kiện,
    bắt buộc người dùng nhập đến khi nào dữ liệu thỏa mãn thì dừng, nếu nhập sai,
    thông báo cho người dùng biết
Bẫy 2 - Cập nhật/Xóa sản phẩm không tồn tại: 
    sử dụng vòng lặp for, biến cờ và if-else để kiểm tra liệu mã sản phẩm đưa vào liệu có tồn tại không?
    Nếu có thì cập nhật / xóa dữ liệu
    Nếu không thì thông báo không tìm thấy
Bẫy 3 - Menu Validation: Nhập lựa chọn không phải số từ 1-5 hoặc nhập chữ.
    sử dụng vòng lặp while kết hợp với if-else, isalspha để kiểm tra chữ cái. 
    với lựa chọn số từ 1-5 gán định dạng int cho biến lựa chọn và kiểm tra trong match-case.
    ở case _: thông báo sai 
'''