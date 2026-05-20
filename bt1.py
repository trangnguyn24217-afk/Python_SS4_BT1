'''
Chức năng 1: Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn (số nguyên).
Chức năng 2: Áp dụng các kiến thức đã học để tính số tiền giảm giá:
Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền.
Nếu hóa đơn dưới 500,000 VND: Không được giảm giá (Giảm 0%).
Chức năng 3: Tính toán số tiền thực tế khách phải trả (Tổng tiền ban đầu trừ đi số tiền giảm giá) và in kết quả ra màn hình.
'''
money = int(input("Mời bạn nhập số tiền ban đầu: "))
if money >= 500000:
    discount = money * 0.1
else:
    discount = 0
final_money = money - discount

print("Số tiền giảm giá:", discount)
print("Số tiền khách phải trả:", final_money)