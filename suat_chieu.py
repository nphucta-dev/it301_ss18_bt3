"""Module xử lý nghiệp vụ lịch suất chiếu Galaxy Cinema."""


def make_shows():
    """Trả về danh sách 5 suất chiếu mẫu ban đầu."""
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def chuan_hoa_ma(ma_suat):
    """Loại bỏ khoảng trắng thừa và chuyển mã suất về chữ in hoa."""
    return str(ma_suat).strip().upper()


def kiem_tra_gio_hop_le(gio_chieu):
    """Kiểm tra giờ chiếu có đúng định dạng HH:MM từ 08:00 đến 23:59 không."""
    if not isinstance(gio_chieu, str):
        return False
    gio_chieu = gio_chieu.strip()
    if len(gio_chieu) != 5 or gio_chieu[2] != ":":
        return False

    phan_gio = gio_chieu[:2]
    phan_phut = gio_chieu[3:]
    if not (phan_gio.isdigit() and phan_phut.isdigit()):
        return False

    gio = int(phan_gio)
    phut = int(phan_phut)
    return 8 <= gio <= 23 and 0 <= phut <= 59


def tim_suat_theo_ma(ds_suat, ma_suat):
    """Tìm và trả về suất chiếu theo mã (không phân biệt hoa thường), không thấy trả về None."""
    ma_chuan = chuan_hoa_ma(ma_suat)
    for suat in ds_suat:
        if suat[0].upper() == ma_chuan:
            return suat
    return None


def dung_truoc_theo_gio(suat_a, suat_b):
    """Trả về True nếu suất A đứng trước hoặc ngang suất B khi xếp theo giờ tăng dần."""
    if suat_a[2] != suat_b[2]:
        return suat_a[2] < suat_b[2]
    return suat_a[0] <= suat_b[0]


def dung_truoc_theo_ghe(suat_a, suat_b):
    """Trả về True nếu suất A đứng trước hoặc ngang suất B khi xếp theo ghế trống giảm dần."""
    if suat_a[3] != suat_b[3]:
        return suat_a[3] > suat_b[3]
    return suat_a[0] <= suat_b[0]


def sap_xep_suat_chieu(ds_suat, kieu_xep):
    """
    Sắp xếp bản sao danh sách suất chiếu bằng Bubble Sort có cờ dừng sớm.
    kieu_xep: "gio" (theo giờ tăng dần) hoặc "ghe" (theo ghế trống giảm dần).
    Trả về tuple: (danh_sach_da_xep, so_luot).
    """
    ket_qua = [suat[:] for suat in ds_suat]
    n = len(ket_qua)
    if n <= 1:
        return ket_qua, 0

    ham_so_sanh = dung_truoc_theo_gio if kieu_xep == "gio" else dung_truoc_theo_ghe
    so_luot = 0

    for i in range(n - 1):
        co_doi_cho = False
        so_luot += 1
        for j in range(n - 1 - i):
            if not ham_so_sanh(ket_qua[j], ket_qua[j + 1]):
                ket_qua[j], ket_qua[j + 1] = ket_qua[j + 1], ket_qua[j]
                co_doi_cho = True
        if not co_doi_cho:
            break

    return ket_qua, so_luot


def them_suat_chieu(ds_suat, ma_suat, ten_phim, gio_chieu, so_ghe_raw):
    """
    Kiểm tra dữ liệu và thêm suất chiếu mới vào ds_suat.
    Trả về tuple: (thanh_cong: bool, thong_bao: str).
    """
    ma_chuan = chuan_hoa_ma(ma_suat)
    if not ma_chuan or tim_suat_theo_ma(ds_suat, ma_chuan) is not None:
        return False, f"Mã suất trống hoặc đã có: {ma_chuan}"

    ten_chuan = str(ten_phim).strip()
    if not ten_chuan:
        return False, "Tên phim không được để trống"

    gio_chuan = str(gio_chieu).strip()
    if not kiem_tra_gio_hop_le(gio_chuan):
        return False, "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"

    try:
        if isinstance(so_ghe_raw, bool):
            raise ValueError
        so_ghe = int(str(so_ghe_raw).strip())
        if so_ghe < 0 or so_ghe > 200:
            raise ValueError
    except ValueError:
        return False, "Số ghế phải là số nguyên từ 0 đến 200"

    ds_suat.append([ma_chuan, ten_chuan, gio_chuan, so_ghe])
    return True, f"Đã thêm suất {ma_chuan}"


def dat_ve(ds_suat, ma_suat, so_ve_raw):
    """
    Kiểm tra dữ liệu và trừ số ghế khi đặt vé.
    Trả về tuple: (thanh_cong: bool, thong_bao: str).
    """
    ma_chuan = chuan_hoa_ma(ma_suat)
    suat = tim_suat_theo_ma(ds_suat, ma_chuan)
    if suat is None:
        return False, f"Không có suất {ma_chuan}"

    try:
        if isinstance(so_ve_raw, bool):
            raise ValueError
        so_ve = int(str(so_ve_raw).strip())
        if so_ve < 1 or so_ve > 10:
            raise ValueError
    except ValueError:
        return False, "Số vé phải từ 1 đến 10"

    if so_ve > suat[3]:
        return False, f"Suất {suat[0]} chỉ còn {suat[3]} ghế"

    suat[3] -= so_ve
    return True, f"Đặt {so_ve} vé suất {suat[0]} thành công (còn {suat[3]} ghế trống)"


def dinh_dang_dong_suat(suat):
    """Định dạng một suất chiếu thành chuỗi hiển thị chuẩn."""
    ma_suat, ten_phim, gio_chieu, so_ghe = suat
    trang_thai_ghe = "Hết vé" if so_ghe == 0 else f"{so_ghe} ghế trống"
    return f"{ma_suat} | {gio_chieu} | {ten_phim} | {trang_thai_ghe}"
