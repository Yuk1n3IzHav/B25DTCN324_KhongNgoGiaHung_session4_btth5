bill_number = 1
turn = 1
total_revenue = 0
count = 0

while turn <= bill_number:
    bill = int(input(f'Khách hàng {turn} - Nhập giá trị hoá đơn: '))
    continue_add = input('Có muốn nhập tiếp không? (C/K): ').upper()
    total_revenue += bill
    if bill >= 1000000:
        count += 1
    if continue_add == 'C':
        bill_number += 1
    else:
        break
    turn += 1

bill_rate = (count / turn) * 100

print('--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---')
print(f'Tổng số hoá đơn đã xử lý: {bill_number} hoá đơn')
print(f'Tổng doanh thu ngày hôm nay: {total_revenue} VNĐ')
print(f'Số hoá đơn lớn (≥ 1000000 VNĐ): {count} hoá đơn')
print(f'Tỷ lệ số hoá đơn lớn đạt: {bill_rate:.1f}% trên tổng số đơn hàng')