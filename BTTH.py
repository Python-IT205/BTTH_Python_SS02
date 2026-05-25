name = input("Nhập tên bệnh nhân: ")
year = int(input("Nhập năm sinh: "))
number_of_sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể: "))
price = float(input("Nhập số tiền: "))

if(name == ""):
    print("Tên không được để trống")
elif(year < 1900) and (year > 2026):
    print("Năm sinh không hợp lệ")
elif(number_of_sick_days < 0):
    print("Số ngày bị bệnh phải lớn hơn 0")
elif(temperature < 30) and (temperature > 45):
    print("Không hợp lệ")
elif(price < 0):
    print("Chi phí > 0")
else:
    print(f"Tên bệnh nhân: {name}")
    print(f"Năm sinh     : {year}")
    print(f"Số ngày bệnh :{number_of_sick_days}")
    print(f"Nhiệt độ cơ thể: {temperature}")
    print(f"Chi phí      :{price}")
