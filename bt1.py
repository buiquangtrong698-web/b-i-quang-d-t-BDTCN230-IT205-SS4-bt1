tongtien = int(input("nhap tong tien hoa don : "))

if tongtien >= 500000:
    giamgia = tongtien * 0.1
    tongtien -= giamgia
    print(f"số tiền được giảm giá là : {giamgia}")
else:
    print("không được giảm giá")

print(f"số tiền phải trả sau khi giảm giá là : {tongtien}")