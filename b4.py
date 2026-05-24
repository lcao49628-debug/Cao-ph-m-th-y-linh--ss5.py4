total_branches = int(input("Nhập số lượng chi nhánh: "))

for branch in range(total_branches):

    print(f"\nChi nhánh {branch + 1}:")

    for classroom in range(2):

        while True:

            students = int(
                input(
                    f"Nhập số học viên đi học của lớp {classroom + 1}: "
                )
            )

            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if students >= 20:
            print(
                f"Chi nhánh {branch + 1} - Lớp {classroom + 1}: "
                f"Lớp học ổn định"
            )
        else:
            print(
                f"Chi nhánh {branch + 1} - Lớp {classroom + 1}: "
                f"Lớp cần được nhắc nhở theo dõi"
            )