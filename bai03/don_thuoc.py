"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    # Chuẩn hóa mã đơn (bỏ khoảng trắng, viết hoa) rồi kiểm tra định dạng PC + 4 chữ số
    ma_don = str(code).strip().upper()
    if len(ma_don) != 6 or not ma_don.startswith("PC") or not ma_don[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền có phải số nguyên dương không
    try:
        so_tien = int(str(amount_text).strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")

    if so_tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    don_moi = [ma_don, "MOI", so_tien]
    orders.append(don_moi)
    return don_moi


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    ma_don = str(code).strip().upper()
    so_don_huy = 0

    for don in orders:
        if don[0] == ma_don and don[1] == "MOI":
            don[1] = "HUY"
            so_don_huy += 1

    if so_don_huy == 0:
        raise ValueError(f"Không có đơn {ma_don} đang chờ")

    return so_don_huy


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    ghi = 0
    so_lan_gan = 0

    # Duyệt một lượt, gặp đơn MOI thì hoán đổi lên vị trí ghi
    for doc in range(len(orders)):
        if orders[doc][1] == "MOI":
            if doc != ghi:
                orders[ghi], orders[doc] = orders[doc], orders[ghi]
                so_lan_gan += 2
            ghi += 1

    return ghi, so_lan_gan


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    tong_ban_dau = len(orders)
    so_don_moi, _ = compact(orders)
    # Cắt phần đuôi chứa các đơn HUY một lần duy nhất
    del orders[so_don_moi:]
    return tong_ban_dau - so_don_moi


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if len(orders) <= 1:
        return 0

    ghi = 1
    # So sánh mã đơn hiện tại với đơn vừa giữ lại gần nhất
    for doc in range(1, len(orders)):
        if orders[doc][0] != orders[ghi - 1][0]:
            if doc != ghi:
                orders[ghi] = orders[doc]
            ghi += 1

    so_da_bo = len(orders) - ghi
    del orders[ghi:]
    return so_da_bo


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    trai = 0
    phai = len(orders) - 1

    while trai < phai:
        orders[trai], orders[phai] = orders[phai], orders[trai]
        trai += 1
        phai -= 1
