count = 0
total_bill = 0
total_revenue_day = 0
invoice_number = 0
# large_invoice_rate = 0

while True:
    count += 1
    input_value = int(input(f'Khách hàng {count} - Nhập giá trị hóa đơn: '))

    # Tiếp tục cho chạy tiếp chương trình
    continue_program = input(f'Có muốn nhận tiếp không? (C/K): ').lower()

    # Tổng số hóa đơn
    total_bill += 1

    # Tổng doanh thu ngày
    total_revenue_day += input_value

    # Số hóa đơn lớn hơn 1000000
    if (input_value >= 1000000):
        invoice_number += 1

    # tỉ lệ hóa đơn đạt %
    if (invoice_number > 0 ):
        large_invoice_rate = (invoice_number / total_bill) * 100
    else:
        large_invoice_rate = 0

    if (continue_program == "k"):
        break;
    
    

print ("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print (f'Tổng số hóa đơn đã xử lý: {total_bill} hóa đơn')
print (f'Tổng doanh thu ngày hôm nay: {total_revenue_day} VNĐ')
print (f'Số hóa đơn lớn (>= 1000000 VNĐ): {invoice_number} hóa đơn')
print (f'Tỉ lệ hóa đơn lớn đạt: {large_invoice_rate:.2f}% trên tổng số đơn hàng')
print ("=================================================")
