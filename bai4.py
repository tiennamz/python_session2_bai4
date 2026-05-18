'''
- input: 
    + age (int)
    + systoli_blood_pressure (int)
    + blood_sugar (int)
- output: 
    + thông báo
    
- Flat Logic: Rất ngắn gọn, ít dòng code,dễ nhìn, chỉ có 1 cấp thụt lề cơ bản, không bị rườm rà cấu trúc, chỉ đưa ra thông báo chung chung là "TỪ CHỐI"
- Nested If: Dài hơn, cần nhiều dòng lệnh if-else cụ thể, phức tạp hơn, code bị thụt lề nhiều cấp, thông báo lỗi chi tiết

'''
age = int(input("Nhập tuổi: "))
systoli_blood_pressure = int(input("Nhập huyết áp"))
blood_sugar = int(input("Nhập đường huyết: "))

if(age < 0 or systoli_blood_pressure < 0 or blood_sugar < 0):
    print("Dữ liệu nhập vào không hợp lệ")
elif age < 75 and 90<= systoli_blood_pressure <= 140 and blood_sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    if age > 75:
        print("Đã quá tuổi để phẫu thuật")
    elif systoli_blood_pressure < 90 or systoli_blood_pressure > 140:
        print("Huyết áp k đủ điều kiện")
    elif blood_sugar > 150:
        print("Đường huyết k đủ điều kiện")
        

