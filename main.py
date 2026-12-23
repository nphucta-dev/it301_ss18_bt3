"""Chương trình CLI quản lý lịch suất chiếu Galaxy Cinema."""

from suat_chieu import (
    dat_ve,
    dinh_dang_dong_suat,
    make_shows,
    sap_xep_suat_chieu,
    them_suat_chieu,
)


def in_menu_chinh():
    """Hiển thị menu chính."""
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def xu_ly_xem_suat(ds_suat):
    """Xử lý chức năng 1: Xem suất chiếu theo giờ hoặc theo ghế trống."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    lua_chon = input("Xếp theo (1-2): ").strip()

    if lua_chon == "1":
        ds_da_xep, so_luot = sap_xep_suat_chieu(ds_suat, "gio")
    elif lua_chon == "2":
        ds_da_xep, so_luot = sap_xep_suat_chieu(ds_suat, "ghe")
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return

    for suat in ds_da_xep:
        print(dinh_dang_dong_suat(suat))
    print(f"(xếp xong sau {so_luot} lượt)")


def xu_ly_them_suat(ds_suat):
    """Xử lý chức năng 2: Thêm suất chiếu mới."""
    ma_suat = input("Mã suất: ")
    ten_phim = input("Tên phim: ")
    gio_chieu = input("Giờ chiếu (HH:MM): ")
    so_ghe = input("Số ghế trống: ")

    thanh_cong, thong_bao = them_suat_chieu(
        ds_suat, ma_suat, ten_phim, gio_chieu, so_ghe
    )
    if thanh_cong:
        print(thong_bao)
    else:
        print(f"Lỗi: {thong_bao}")


def xu_ly_dat_ve(ds_suat):
    """Xử lý chức năng 3: Đặt vé cho một suất chiếu."""
    ma_suat = input("Mã suất: ")
    so_ve = input("Số vé (1-10): ")

    thanh_cong, thong_bao = dat_ve(ds_suat, ma_suat, so_ve)
    if thanh_cong:
        print(thong_bao)
    else:
        print(f"Lỗi: {thong_bao}")


def main():
    """Vòng lặp chính của chương trình."""
    ds_suat = make_shows()

    while True:
        in_menu_chinh()
        try:
            lua_chon = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if lua_chon == "1":
            xu_ly_xem_suat(ds_suat)
        elif lua_chon == "2":
            xu_ly_them_suat(ds_suat)
        elif lua_chon == "3":
            xu_ly_dat_ve(ds_suat)
        elif lua_chon == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4.")
        print()


if __name__ == "__main__":
    main()
