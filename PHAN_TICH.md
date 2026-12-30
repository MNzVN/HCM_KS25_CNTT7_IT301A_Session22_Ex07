# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem giá sản phẩm** | Chọn `"1"` (`str`). | In danh sách `prices` và tổng số sản phẩm (`Có 10 sản phẩm`). | — |
| **2. Chọn giải pháp** | Chọn `"2"`, nhập `"1"` hoặc `"2"` (`str`). | `Đang dùng giải pháp <1/2>`. | `Lỗi: Giải pháp phải là 1 hoặc 2`. |
| **3. Đếm cho một mã** | Chọn `"3"`, nhập giá trị mã (`str`). | `Mã <v>: có <k> cách ghép (giải pháp <g>)`. | `Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000`. |
| **4. Đếm cho nhiều mã** | Chọn `"4"`, nhập chuỗi dạng `"200; 240"` (`str`). | Từng dòng `Mã <v>: <k> cách ghép`. | `Lỗi: Vui lòng nhập ít nhất một mã giảm giá`, `Lỗi: Mã thứ <k>: Mã giảm giá phải là số nguyên từ 1 đến 100000`. |
| **5. Đo so sánh** | Chọn `"5"` (`str`). | Bảng 3 cột `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 500, 1000, 2000`. | — |
| **6. Thoát & Menu sai** | Chọn `"6"` hoặc ngoài `1..6`. | `Tạm biệt!` và thoát. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`. |

## 2. Luồng chương trình

1. Khởi tạo `prices = make_prices()`, mặc định `solution_id = "2"`, `count_fn = choose("2")`.
2. Vòng lặp `while True`: in menu, đọc `choice`, rẽ nhánh bằng `match choice:`:
   - `case "1":` in danh sách giá và số lượng.
   - `case "2":` in menu phụ, gọi `choose(sub)` trong `try...except ValueError`.
   - `case "3":` kiểm tra mã bằng `check_voucher`, gọi `count_fn(prices, voucher)`.
   - `case "4":` gọi `count_many(count_fn, prices, multi_text)`.
   - `case "5":` gọi `benchmark()` và in bảng so sánh.
   - `case "6":` in `Tạm biệt!` và `break`.
   - `case _:` in thông báo lỗi lựa chọn.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`count_pairs_v1` — Hai vòng lặp):**
  - Thử mọi cặp chỉ số `i < j`. Nếu `prices[i] + prices[j] == voucher` thì tăng biến đếm.
  ```text
  total = 0
  với i từ 0 đến n - 1:
      với j từ i + 1 đến n - 1:
          nếu prices[i] + prices[j] == voucher:
              total += 1
  trả total
  ```
- **Giải pháp 2 (`count_pairs_v2` — Từ điển đếm tần suất):**
  - Duyệt qua từng `price` đúng 1 lượt. Tại mỗi bước, tính `need = voucher - price`.
  - Số lần `need` đã xuất hiện **trước đó** trong `seen` chính là số cặp `(i, j)` mới hợp lệ ghép với phần tử hiện tại.
  - Sau khi cộng vào `total`, mới cập nhật `seen[price] += 1` (tránh ghép phần tử với chính nó và đảm bảo chỉ đếm `i < j`).
  ```text
  seen = {}; total = 0
  với mỗi price trong prices:
      need = voucher - price
      nếu need có trong seen:
          total += seen[need]
      seen[price] = seen.get(price, 0) + 1
  trả total
  ```

## 4. Chạy tay giải pháp 2 với mã `240`

Dữ liệu mẫu: `prices = [120, 80, 200, 120, 150, 50, 80, 120, 170, 100]`

| Giá đang xét | Giá cần tìm (`240 - giá`) | Cộng thêm | Tổng số cách | Từ điển `seen` sau bước |
|---|---|---|---|---|
| `120` | `120` | `0` | `0` | `{120: 1}` |
| `80` | `160` | `0` | `0` | `{120: 1, 80: 1}` |
| `200` | `40` | `0` | `0` | `{120: 1, 80: 1, 200: 1}` |
| `120` | `120` | `1` | `1` | `{120: 2, 80: 1, 200: 1}` |
| `150` | `90` | `0` | `1` | `{120: 2, 80: 1, 200: 1, 150: 1}` |
| `50` | `190` | `0` | `1` | `{120: 2, 80: 1, 200: 1, 150: 1, 50: 1}` |
| `80` | `160` | `0` | `1` | `{120: 2, 80: 2, 200: 1, 150: 1, 50: 1}` |
| `120` | `120` | `2` | `3` | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1}` |
| `170` | `70` | `0` | `3` | `{..., 170: 1}` |
| `100` | `140` | `0` | `3` | `{..., 170: 1, 100: 1}` |

Kết quả: **`3`** cách ghép (ba cặp sản phẩm đều có giá `120 + 120 = 240`).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`count_pairs_v1`) | Giải pháp 2 (`count_pairs_v2`) |
|---|---|---|
| **Thời gian (Big-O)** | $O(n^2)$ | **$O(n)$** (trung bình) |
| **Bộ nhớ phụ** | **$O(1)$** | $O(n)$ (lưu `dict seen`) |
| **Độ dễ đọc** | Rất dễ hiểu | Ngắn gọn, cần hiểu rõ thứ tự cộng trước cập nhật |
| **Khả năng mở rộng (`n` lớn)** | Chậm dần theo bình phương | Rất nhanh |
| **Phù hợp gian hàng Sendo** | Chỉ phù hợp gian hàng nhỏ | **Phù hợp cho gian hàng lớn** |

Phiên bản Python, máy đo: Windows (`python --version`). *(Chạy chức năng 5 để điền số đo ms thực tế).*

## 6. Lựa chọn

Chọn **Giải pháp 2 (`count_pairs_v2`)** làm mặc định vì đạt thời gian tuyến tính **$O(n)$**, xử lý chính xác trường hợp nhiều sản phẩm cùng giá (kể cả `voucher / 2`) mà vẫn tránh trùng lặp hoặc ghép một sản phẩm với chính nó.