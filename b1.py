

# Trong tuple product_info ban đầu có 4 phần tử
# Phần tử SP001 đang nằm ở index 0
# Dòng product_code = product_info[1] lấy sai mã sản phẩm vì index của mã sản phẩm là bằng 0
# Phần tử áo polo nam đang nằm ở index thứ 1
# Vì product_name = product_info muốn lấy tên sản phẩm là áo polo nam thì mình phải là ở index bằng 1. Thì là product_name = product_info[1]
# Vì python không có .length mà chỉ có .len(giá trí) 
# Muốn đếm phần tử trong tuple cần dùng hàm len
# Vì ở trong tuple nên không thể update được , nếu muốn update thì tạo tuple mới
# tuple không cho phép sửa trực tiếp phần
# muốn cập nhật giá bán 299000 thành 279000 thì phải tạo một tuple mới ghi đè giá trị lên

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info = ("SP001", "Áo polo nam", "Size L", 279000)


print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)







