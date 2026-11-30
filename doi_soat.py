"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """
    Kiểm tra hai danh sách đơn hàng có khớp hoàn toàn hay không.

    Ý tưởng: So sánh độ dài trước; sau đó chuẩn hóa toàn bộ mã sang hai danh sách mới
    để không sửa dữ liệu gốc và đối chiếu số lần xuất hiện của từng mã ở cả hai bên.
    Độ phức tạp thời gian: O(n^2) (với n là số lượng đơn hàng mỗi bên).
    Độ phức tạp bộ nhớ phụ: O(n) (lưu trữ hai danh sách bản sao đã chuẩn hóa).
    """
    if len(ours) != len(carrier):
        return False
    
    norm_ours = []
    norm_carrier = []

    for code in ours:
        norm_ours.append(normalize_code(code))
    for code in carrier:
        norm_carrier.append(normalize_code(code))

    for code in norm_ours:
        if norm_ours.count(code) != norm_carrier.count(code):
            return False

    return True

def same_orders_v2(ours, carrier):
    """
    Kiểm tra hai danh sách đơn hàng có khớp hoàn toàn hay không bằng phương pháp sắp xếp.

    Ý tưởng: Kiểm tra độ dài trước; sau đó tạo hai danh sách mới chứa các mã đã chuẩn hóa
    (giữ nguyên dữ liệu gốc), sắp xếp tăng dần cả hai rồi đối chiếu từng phần tử tương ứng.
    Độ phức tạp thời gian: O(n log n) (với n là số lượng đơn hàng mỗi bên).
    Độ phức tạp bộ nhớ phụ: O(n) (lưu trữ hai danh sách bản sao đã chuẩn hóa và sắp xếp).
    """
    if len(ours) != len(carrier):
            return False

    norm_ours = []
    norm_carrier = []

    for code in ours:
        norm_ours.append(normalize_code(code))
    for code in carrier:
        norm_carrier.append(normalize_code(code))

    norm_ours.sort()   
    norm_carrier.sort()

    for i in range(len(norm_ours)):
        if norm_ours[i] != norm_carrier[i]:
            return False

    return True         

def reconcile_message(ours, carrier):
    """
    Trả về chuỗi thông báo kết quả đối soát giữa Shopee và đơn vị vận chuyển.

    Ý tưởng: Kiểm tra trước trường hợp hai danh sách rỗng hoặc lệch độ dài để thoát sớm;
    sau đó gọi giải pháp tối ưu same_orders_v2 để đối chiếu nội dung và xuất thông báo.
    Độ phức tạp thời gian: O(n log n) (kế thừa từ hàm same_orders_v2).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if len(ours) == 0 and len(carrier) == 0:
        return "Chưa có đơn để đối soát."
    elif len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."
    elif same_orders_v2(ours, carrier):
        return f"Khớp {len(ours)} đơn."
    else:
        return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)