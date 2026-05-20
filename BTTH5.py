import sys
Choose = ''
count_guest = 0
count_big_order = 0
total_budget = 0
big_order_percent = 0
while Choose.upper() != 'K':
    count_guest += 1
    order = int(input(f'Khách hàng {count_guest}- Nhập giá trị hóa đơn: '))
    total_budget += order   
    if order >= 1000000:
        count_big_order += 1
        big_order_percent = (count_big_order/count_guest)*100
    Choose = input('Có muốn nhập tiếp không? (C/K): ')
    
print('Báo cáo Doanh thu cuối ngày')
print('Tổng số hóa đơn đã xử lý: ',count_guest)
print('Tổng doanh thu trong ngày: ',total_budget)
print('Số hóa đơn lớn(>= 1000000): ',count_big_order)
print('Tỷ lệ hóa đơn lớn đạt: ',big_order_percent,'%','Trên tổng số hóa đơn')