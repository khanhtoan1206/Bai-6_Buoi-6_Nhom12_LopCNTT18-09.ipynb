import math

# Ma trận chi phí giữa các thành phố
# graph[i][j] là chi phí từ thành phố i đến thành phố j
# Sử dụng 'math.inf' cho các đường không có hoặc đường từ thành phố đến chính nó
GRAPH_TSP = [
    [math.inf, 29, 20, 21, 16],
    [29, math.inf, 15, 17, 28],
    [20, 15, math.inf, 28, 23],
    [21, 17, 28, math.inf, 25],
    [16, 28, 23, 25, math.inf]
]
SO_THANH_PHO = len(GRAPH_TSP)

# Biến toàn cục để lưu trữ chi phí tốt nhất và đường đi tương ứng
CHI_PHI_TOI_THIEU_HIEN_TAI = math.inf
DUONG_DI_TOT_NHAT_HIEN_TAI = []

# Biến đếm số lần gọi hàm
SO_LAN_GOI_HAM = 0


def giai_tsp_bnbl_don_gian(current_city, current_path, current_cost):
    """
    Hàm giải bài toán Người du lịch bằng ý tưởng Nhánh cận đơn giản.
    current_city: Thành phố hiện tại đang đứng.
    current_path: Danh sách các thành phố đã đi qua trong lộ trình hiện tại.
    current_cost: Tổng chi phí của lộ trình hiện tại.
    """
    global CHI_PHI_TOI_THIEU_HIEN_TAI, DUONG_DI_TOT_NHAT_HIEN_TAI, SO_LAN_GOI_HAM

    # Đếm số lần gọi
    SO_LAN_GOI_HAM += 1

    # --- Cắt tỉa ---
    if current_cost >= CHI_PHI_TOI_THIEU_HIEN_TAI:
        return

    # --- Điều kiện dừng ---
    if len(current_path) == SO_THANH_PHO:
        cost_to_return = GRAPH_TSP[current_city][current_path[0]]
        if cost_to_return != math.inf and (current_cost + cost_to_return) < CHI_PHI_TOI_THIEU_HIEN_TAI:
            CHI_PHI_TOI_THIEU_HIEN_TAI = current_cost + cost_to_return
            DUONG_DI_TOT_NHAT_HIEN_TAI = current_path + [current_path[0]]
        return

    # --- Nhánh ---
    for next_city in range(SO_THANH_PHO):
        if next_city != current_city and \
           next_city not in current_path and \
           GRAPH_TSP[current_city][next_city] != math.inf:

            giai_tsp_bnbl_don_gian(
                next_city,
                current_path + [next_city],
                current_cost + GRAPH_TSP[current_city][next_city]
            )


if __name__ == "__main__":
    print("\n--- Giải Bài toán Người du lịch bằng Nhánh cận (đơn giản) ---")
    # Bắt đầu từ thành phố 0
    giai_tsp_bnbl_don_gian(0, [0], 0)

    print(f"Ma trận chi phí: ")
    for row in GRAPH_TSP:
        print(row)

    print(f"Tổng chi phí đường đi ngắn nhất: {CHI_PHI_TOI_THIEU_HIEN_TAI}")
    print(f"Đường đi tối ưu: {DUONG_DI_TOT_NHAT_HIEN_TAI}")
    print(f"Số lần hàm được gọi: {SO_LAN_GOI_HAM}")
