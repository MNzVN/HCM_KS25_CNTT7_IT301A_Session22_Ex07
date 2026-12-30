# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá | Không nhập | `Giá (nghìn đồng): ...`, `Có <n> sản phẩm` | Không có bẫy; list rỗng thì `Có 0 sản phẩm` |
| 2. Chọn giải pháp | `"1"` hoặc `"2"`, cho phép khoảng trắng | `Đang dùng giải pháp <1 hoặc 2>` | Sai/ rỗng: `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Đếm một mã | Chuỗi số nguyên 1..100000 | `Mã <v>: <c> cách ghép` | Sai: `Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 4. Đếm nhiều mã | Chuỗi các mã ngăn cách bằng `;` | Một dòng `Mã <v>: <c> cách ghép` cho mỗi mã | Rỗng: `Lỗi: Chưa nhập mã giảm giá nào`; mã thứ k sai: `Lỗi: Mã thứ k: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 5. Đo | Không nhập | Header và ba dòng `n=<n> | ...` | Không có |
| 6. Thoát | Không nhập | `Tạm biệt!` | Không có |

## 2. Luồng chương trình

1. Tạo list giá bằng `make_prices()`, đặt giải pháp đang dùng là giải pháp 2.
2. In menu chính.
3. Đọc lựa chọn từ bàn phím.
4. Theo lựa chọn: xem giá; chọn giải pháp; đếm một mã; đếm nhiều mã; đo; hoặc thoát.
5. Với dữ liệu sai, bắt `ValueError`, in `Lỗi: <thông báo>` rồi quay lại menu; không dừng chương trình.
6. Sau thao tác hợp lệ hoặc lỗi dữ liệu, in lại menu. Chọn 6 thì in `Tạm biệt!` và kết thúc.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1 — thử mọi cặp

Với mỗi vị trí `i`, duyệt `j` từ `i+1` đến cuối list. Nếu `prices[i] + prices[j] == voucher` thì cộng 1. Mỗi cặp chỉ xét một lần nên không ghép một sản phẩm với chính nó.

```text
count = 0
for i = 0 .. len(prices)-1:
    for j = i+1 .. len(prices)-1:
        if prices[i] + prices[j] == voucher:
            count = count + 1
return count
```

### Giải pháp 2 — bảng băm

Từ điển `seen` lưu `giá -> số lần đã xuất hiện` ở các vị trí trước vị trí đang xét. Khi xét `price`, cần tìm `needed = voucher - price`. Vì chỉ tra các giá trước đó, `seen[needed]` chính là số sản phẩm trước có thể ghép với `price` để tạo đúng voucher. Cộng số đó vào kết quả rồi ghi `price` vào từ điển. Đây là **tra trước, ghi sau**; ghi sau để không ghép sản phẩm với chính nó.

```text
seen = {}
count = 0
for price in prices:
    needed = voucher - price
    count = count + seen.get(needed, 0)
    seen[price] = seen.get(price, 0) + 1
return count
```

Trên dữ liệu mẫu với mã 200: khi xét 120 đầu tiên, cần 80 nhưng chưa có; ghi 120. Khi xét 80 đầu tiên, cần 120, cộng 1; ghi 80. Các 120 sau cộng thêm số 80 đã thấy; cuối cùng có 6 cặp 120-80 và thêm cặp 150-50 = 7.

## 4. Chạy tay giải pháp 2 với mã 240

| Giá đang xét | Giá cần tìm | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---|---|---|---|---|
| 120 | 120 | 0 | 0 | `{120:1}` |
| 80 | 160 | 0 | 0 | `{120:1,80:1}` |
| 200 | 40 | 0 | 0 | `{120:1,80:1,200:1}` |
| 120 | 120 | 1 | 1 | `{120:2,80:1,200:1}` |
| 150 | 90 | 0 | 1 | `{120:2,80:1,200:1,150:1}` |
| 50 | 190 | 0 | 1 | `{120:2,80:1,200:1,150:1,50:1}` |
| 80 | 160 | 0 | 1 | `{120:2,80:2,200:1,150:1,50:1}` |
| 120 | 120 | 2 | 3 | `{120:3,80:2,200:1,150:1,50:1}` |
| 170 | 70 | 0 | 3 | `{120:3,80:2,200:1,150:1,50:1,170:1}` |
| 100 | 140 | 0 | 3 | `{120:3,80:2,200:1,150:1,50:1,170:1,100:1}` |

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm; duyệt mọi cặp | Nhanh; một lượt |
| Bộ nhớ | O(1) thêm bộ nhớ | O(u) từ điển, u là số giá khác nhau |
| Dễ đọc | Rất dễ; hai vòng lặp rõ ràng | Dễ; cần hiểu tra trước/ghi sau |
| Dễ bảo trì | Dễ, logic trực tiếp | Dễ; từ điển và công thức cần kiểm thử kỹ |
| Phù hợp bối cảnh | Chỉ phù hợp list rất nhỏ | Phù hợp gian hàng lớn, nhiều giá trùng |

Phiên bản Python, máy đo: Python 3.13.18; Windows 11, máy hiện tại.

Số đo `benchmark` trên máy hiện tại:

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---:|---:|
| 500 | 5.3 | 0.07 |
| 1000 | 21.7 | 0.11 |
| 2000 | 87.6 | 0.21 |

Đo trên máy hiện tại có thể khác mẫu đề do CPU và tải hệ thống.

Big-O: giải pháp 1 O(n²) thời gian, O(1) thêm bộ nhớ; giải pháp 2 O(n) thời gian, O(u) bộ nhớ.

Khi n gấp đôi: giải pháp 1 thời gian tăng khoảng 4 lần (n²); giải pháp 2 tăng khoảng 2 lần (n). Trên số đo mẫu: 500→1000, giải pháp 1 21.7/5.3≈4.09; giải pháp 2 0.11/0.07≈1.57. 1000→2000: giải pháp 1 87.6/21.7≈4.04; giải pháp 2 0.21/0.11≈1.91.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định và cho phép đổi sang giải pháp 1. Giải pháp 2 có O(n) thời gian, duyệt một lượt, phù hợp gian hàng 200.000 sản phẩm và nhiều giá trùng. Giải pháp 1 giữ lại để đối chiếu kết quả và minh họa cách thử mọi cặp; nó đúng nhưng O(n²), không phù hợp dữ liệu lớn.
