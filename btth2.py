total_revenue = 0
target_days = 0
for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    total_revenue += revenue
    if revenue >= 5000000:
        target_days += 1
average_revenue = int(total_revenue / 7)
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {target_days} ngày")