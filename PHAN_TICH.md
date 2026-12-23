# PHÂN TÍCH VÀ THIẾT KẾ — HỆ THỐNG LỊCH SUẤT CHIẾU GALAXY CINEMA

## 1. Input / Output và Xử lý các bẫy dữ liệu

Cấu trúc mỗi suất chiếu: `[ma, ten_phim, gio, ghe_trong]` (ví dụ: `["S1", "Mắt Biếc 2", "19:30", 42]`). Mã suất không phân biệt hoa thường (chuẩn hóa về chữ in hoa bằng `.strip().upper()`).

| Chức năng | Input | Output (Trường hợp thường) | Xử lý bẫy dữ liệu (Edge Cases) |
| :--- | :--- | :--- | :--- |
| **1. Xem suất chiếu** | Lựa chọn kiểu xếp (`1` hoặc `2`) | Danh sách suất đã xếp (0 ghế in `Hết vé`) + `(xếp xong sau <k> lượt)` | - Nhập khác `1`, `2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`<br>- **Bẫy 1 (Cùng khóa):** S1 và S5 cùng 42 ghế → S1 đứng trước S5.<br>- **Bẫy 2 (Dừng sớm):** Lịch đã xếp sẵn chạy 1 lượt; lệch 1 cặp kề nhau chạy 2 lượt.<br>- **Bẫy 5 (Không sửa gốc):** Sao chép danh sách trước khi xếp; không dùng `sort()`, `sorted()`. |
| **2. Thêm suất chiếu** | `ma`, `ten_phim`, `gio`, `ghe_trong` | Thêm vào cuối danh sách gốc, in `Đã thêm suất <MÃ>` | - Mã rỗng hoặc trùng (không phân biệt hoa thường): `Lỗi: Mã suất trống hoặc đã có: <mã>`<br>- Tên phim rỗng: `Lỗi: Tên phim không được để trống`<br>- **Bẫy 3 (Giờ sai):** `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ → `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>- Ghế không phải số nguyên hoặc ngoài `[0, 200]`: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| **3. Đặt vé** | `ma`, `so_ve` | Trừ `so_ve` vào ghế trống của suất tương ứng, thông báo đặt thành công | - **Bẫy 4:** Không tìm thấy mã → `Lỗi: Không có suất <mã>`<br>- `so_ve` không phải số nguyên hoặc ngoài `[1, 10]` → `Lỗi: Số vé phải từ 1 đến 10`<br>- `so_ve > ghe_trong` (kể cả suất 0 ghế) → `Lỗi: Suất <mã> chỉ còn <k> ghế`<br>- Mọi trường hợp lỗi đều **không** làm thay đổi số ghế. |
| **4. Thoát** | Chọn `4` | Kết thúc vòng lặp chương trình | Chọn ngoài `1-4`: báo lỗi và hiển thị lại menu chính, không dừng chương trình. |

### Luồng chương trình chính (Mã giả)
```text
Khởi tạo ds_suat = make_shows()
LẶP VÔ HẠN:
    In menu chính (1. Xem suất chiếu, 2. Thêm suất chiếu, 3. Đặt vé, 4. Thoát)
    Đọc lua_chon
    NẾU lua_chon == "1":
        In menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống)
        Đọc kieu_xep
        NẾU kieu_xep == "1" HOẶC kieu_xep == "2":
            ds_da_xep, so_luot = sap_xep_suat_chieu(ds_suat, kieu_xep)
            In từng suất trong ds_da_xep (0 ghế in "Hết vé")
            In "(xếp xong sau <so_luot> lượt)"
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
    NẾU lua_chon == "2":
        Nhập mã, tên phim, giờ chiếu, số ghế trống
        Gọi them_suat_chieu(...)
        Nếu thành công -> in thông báo; ngược lại -> in "Lỗi: <thông báo>"
    NẾU lua_chon == "3":
        Nhập mã suất, số vé
        Gọi dat_ve(...)
        Nếu thành công -> in thông báo; ngược lại -> in "Lỗi: <thông báo>"
    NẾU lua_chon == "4":
        THOÁT VÒNG LẶP
    NGƯỢC LẠI:
        In thông báo lựa chọn không hợp lệ
```

---

## 2. Hàm so sánh và Giải thuật Bubble Sort có cờ dừng sớm

### Hàm "suất `a` đứng trước suất `b`"
- **Theo giờ chiếu (giờ tăng dần; cùng giờ thì theo mã tăng dần):**
  - Nếu `a[2] != b[2]`: trả về `a[2] < b[2]` (chuỗi định dạng `HH:MM` đủ 2 chữ số cho giờ và phút nên so sánh từ điển tương đương so sánh thời gian).
  - Ngược lại: trả về `a[0] <= b[0]`.
- **Theo ghế trống (ghế giảm dần; cùng ghế thì theo mã tăng dần):**
  - Nếu `a[3] != b[3]`: trả về `a[3] > b[3]`.
  - Ngược lại: trả về `a[0] <= b[0]`.

### Giải thuật Bubble Sort có cờ dừng sớm từng bước
1. Tạo bản sao `ket_qua` từ danh sách gốc (`[suat[:] for suat in ds_suat]`) để giữ nguyên thứ tự gốc.
2. Đặt `n = len(ket_qua)`, `so_luot = 0`. Nếu `n <= 1`, trả về `(ket_qua, 0)`.
3. Lặp `i` từ `0` đến `n - 2`:
   - Đặt cờ `co_doi_cho = False`, tăng `so_luot += 1`.
   - Lặp `j` từ `0` đến `n - 2 - i`:
     - Nếu `ket_qua[j]` **không** đứng trước `ket_qua[j + 1]` theo hàm so sánh:
       - Hoán đổi `ket_qua[j]` và `ket_qua[j + 1]`.
       - Đặt `co_doi_cho = True`.
   - Nếu `co_doi_cho == False`: dừng vòng lặp sớm (`break`).
4. Trả về `(ket_qua, so_luot)`.

### Lưu đồ thuật toán
```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Sao chép ds_suat sang ket_qua<br>n = len(ket_qua), so_luot = 0, i = 0"]
    B --> C{"i < n - 1?"}
    C -- Sai --> Z(["Trả về ket_qua, so_luot"])
    C -- Đúng --> D["co_doi_cho = False<br>so_luot += 1, j = 0"]
    D --> E{"j < n - 1 - i?"}
    E -- Đúng --> F{"ket_qua[j] đứng trước<br>ket_qua[j+1]?"}
    F -- Sai --> G["Hoán đổi ket_qua[j], ket_qua[j+1]<br>co_doi_cho = True"]
    F -- Đúng --> H["j += 1"]
    G --> H
    H --> E
    E -- Sai --> I{"co_doi_cho == False?"}
    I -- Đúng --> Z
    I -- Sai --> J["i += 1"]
    J --> C
```

---

## 3. Chạy tay xếp theo giờ trên 5 suất mẫu

Danh sách ban đầu:
`[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`

- **Lượt 1 (`i = 0`, duyệt `j` từ `0` đến `3`):**
  - `j = 0`: S1(19:30) vs S2(09:15) → Đổi chỗ → `[S2, S1, S3, S4, S5]`
  - `j = 1`: S1(19:30) vs S3(14:00) → Đổi chỗ → `[S2, S3, S1, S4, S5]`
  - `j = 2`: S1(19:30) vs S4(10:45) → Đổi chỗ → `[S2, S3, S4, S1, S5]`
  - `j = 3`: S1(19:30) vs S5(21:50) → Giữ nguyên
  - **Sau lượt 1:** `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]` | `co_doi_cho = True`

- **Lượt 2 (`i = 1`, duyệt `j` từ `0` đến `2`):**
  - `j = 0`: S2(09:15) vs S3(14:00) → Giữ nguyên
  - `j = 1`: S3(14:00) vs S4(10:45) → Đổi chỗ → `[S2, S4, S3, S1, S5]`
  - `j = 2`: S3(14:00) vs S1(19:30) → Giữ nguyên
  - **Sau lượt 2:** `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `co_doi_cho = True`

- **Lượt 3 (`i = 2`, duyệt `j` từ `0` đến `1`):**
  - `j = 0`: S2(09:15) vs S4(10:45) → Giữ nguyên
  - `j = 1`: S4(10:45) vs S3(14:00) → Giữ nguyên
  - **Sau lượt 3:** `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `co_doi_cho = False` → **Dừng sớm!**

**Tổng số lượt:** 3 lượt.

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy?**
Ở cuối lượt 2, danh sách thực tế đã có đúng thứ tự, nhưng vì trong lượt 2 vẫn phát sinh phép hoán đổi (`S3` và `S4`) nên cờ `co_doi_cho` mang giá trị `True`. Thuật toán chưa có căn cứ để khẳng định các phần tử ở đầu danh sách đã sắp xếp hoàn chỉnh hay chưa. Do đó, thuật toán bắt buộc phải chạy thêm lượt 3 để quét lại các cặp kề nhau còn lại; chỉ khi hoàn tất cả lượt mà không có bất kỳ phép đổi chỗ nào (`co_doi_cho == False`), thuật toán mới xác nhận danh sách đã được sắp xếp xong và dừng sớm.
