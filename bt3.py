# - input: 
#     Số lượng phòng học cần kiểm tra (int)
#     Số hàng ghế của từng phòng (int)
#     Số ghế trên mỗi hàng (int)
# - output: sơ đồ phòng

# - b1 lấy data từ người dùng, dùng vòng lặp để người dùng nhập đến khi nào > 0 thì thôi
# - sau đó dùng vòng lặp lồng để in ra sơ đoof

num_of_class = int(input("Số lượng phòng học cần kiểm tra: "))

if num_of_class <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()

for i in range(1, num_of_class + 1):
    print(f"Lớp học số {i}")
    row = int(input("Số hàng ghế của từng phòng: "))
    col = int(input("Số ghế trên mỗi hàng: "))
    
    if row <=0 or col <=0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
    elif row > 10 or col > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break
    
    for i in range(row):
        for j in range(col):
            print("*", end = "")
        print()