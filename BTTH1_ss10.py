cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
print(f'''
=====================================================
           SHOPEE CART MANAGEMENT SYSTEM
=====================================================
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
=====================================================
Mời bạn chọn chức năng (1-5):''')
choice = int(input('Nhập lựa chọn: '))
while 1 <= choice <= 5:
    total_item = 0
    total_money = 0
    if choice == 1:
        print('-- CHI TIẾT GIỎ HÀNG --')
        print(f'{"STT":<8}|{"Mã SP":<8}|{"Tên sản phẩm":<25}|{"SL":<8}|{"Dơn Giá":<25}|{"Thành Tiền":<25}')
        for i, item in enumerate(cart_items, start = 1):
            print(f'{item[0]:<8} {item[1]:<25} {item[2]:<8} {item[3]:<25}')
            total_item += item[2]
            total_money += (item[3] * item[2])
        
        print(f'=> Tổng sản phẩm: {total_item}')
        print(f'=> TÔNG TIỀN THANH TÓAN {total_money}')

    if choice == 2:
        product_id = input('Nhập mã sản phẩm: ')
        product_name = input('Nhập tên sản phẩm: ')
        number_product = int(input('Nhập số lượng sản phẩm: '))
        price = int(input('Nhập đơn giá: '))
        for item in cart_items:
            if item[0] == product_id:
                item[2] +=int(number_product)
                print('Đã cộng dồn số lượng sản phẩm!')
                break
        else:
            if int(number_product) <= 0:
                print('Số lượng phải > 0!')
            elif int(price) < 0:
                print('Đơn giá không được âm!')
            else:
                cart_items.append([product_id, product_name, number_product, price])
                print('Thêm sản phẩm thành công!')

    if choice == 3:
        product_id = input('Nhập mã sản phẩm cần câp nhật: ')
        new_quantity = int(input('Nhập số lượng mới: '))
        count = 0
        for item in cart_items:
            if item[0] == product_id:
                if new_quantity <= 0:
                    print('Số lượng phải > 0!')
                else:
                    item[2] = new_quantity
                count += 1
        if count == 0:
                print('Mã sản phẩm không tồn tại trong giỏ hàng!')

    if choice == 4:
        product_id = input('Nhập mã sản phẩm cần xóa: ')
        count = 0

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                count += 1
                break
        if count == 0:
            print('Mã sản phẩm không tồn tại trong giỏ hàng!')
    if choice == 5:
        print('Thoat chuong trinh...')
        break