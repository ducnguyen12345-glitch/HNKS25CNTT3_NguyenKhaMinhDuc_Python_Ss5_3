# Input
# room_count : số lượng phòng học (int)
# rows : số hàng ghế (int)
# seats : số ghế mỗi hàng (int)

# Output
# In sơ đồ phòng học bằng dấu *
# Hoặc thông báo lỗi:
# Số lượng phòng học không hợp lệ
# Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này
# Phòng quá lớn. Dừng nhập dữ liệu

# - Giải pháp
# Dùng for để duyệt từng phòng học.
# Dùng nested loop để in sơ đồ ghế:
# vòng ngoài → số hàng
# vòng trong → số ghế
# Dùng if kiểm tra dữ liệu:
# <= 0 → bỏ qua phòng
# > 10 → dừng chương trình bằng break

# hập số lượng phòng

# Nếu số lượng phòng <= 0:
#     In lỗi
#     Kết thúc

# Lặp qua từng phòng:
#     Nhập số hàng
#     Nhập số ghế

#     Nếu rows <= 0 hoặc seats <= 0:
#         In lỗi
#         continue

#     Nếu rows > 10 hoặc seats > 10:
#         In lỗi
#         break

#     In sơ đồ phòng bằng dấu *

classrooms = int(input('Nhập số phòng học cần kiểm tra: '))

if classrooms <= 0:
    print('Số lượng phòng học không hợp lệ')
else:
    for classroom in range(1, classrooms + 1):
        print(f'\nPhòng học {classroom}')

        rows = int(input('Nhập số hàng ghế: '))
        seats = int(input('Nhập số ghế trên mỗi hàng: '))

        if (rows <= 0) or (seats <= 0):
            print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
            continue

        if (rows > 10) or (seats > 10):
            print('Phòng quá lớn. Dừng nhập dữ liệu')
            break

        for row in range(rows):
            for seat in range(seats):
                print('*', end='')
            print()
