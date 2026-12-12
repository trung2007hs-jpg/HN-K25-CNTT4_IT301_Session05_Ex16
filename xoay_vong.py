"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    # Mô phỏng từng lượt trên bản sao; thời gian O(n * r), bộ nhớ phụ O(n).
    rotated = drivers.copy()
    driver_count = len(rotated)
    if driver_count == 0:
        return rotated
    steps = k % driver_count
    # Mỗi lượt chuyển tài xế đầu hàng xuống cuối; r là steps, tối đa n - 1.
    for _ in range(steps):
        first_driver = rotated.pop(0)
        rotated.append(first_driver)
    return rotated


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    # Cắt list tại vị trí xoay rồi ghép lại; thời gian và bộ nhớ phụ đều O(n).
    driver_count = len(drivers)
    if driver_count == 0:
        return []
    # Chuẩn hóa số bước để k âm và k lớn hơn hàng đều cho kết quả tương đương.
    split_index = k % driver_count
    return drivers[split_index:] + drivers[:split_index]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    # Dùng cách xoay tuyến tính để đáp ứng dữ liệu lớn và giữ nguyên list đầu vào.
    rotated = rotate_v2(drivers, k)
    if not rotated:
        return "Chưa có tài xế nào trong hàng."
    # Chỉ hiển thị người ưu tiên và tối đa hai tài xế tiếp theo.
    next_drivers = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, tiếp theo: {next_drivers}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])