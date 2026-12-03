# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| `clean_chars` | Chuỗi ký tự | Danh sách ký tự in hoa, duy nhất, tăng dần | Chuỗi rỗng hoặc toàn khoảng trắng → `[]`; `" b a 1 a "` → `["1", "A", "B"]` |
| `count_codes` | Chuỗi ký tự, độ dài nguyên | Số mã không có hai ký tự cạnh nhau giống nhau | Độ dài 0 → `1` (chuỗi rỗng); `"7"` dài 3 → `0` |
| `generate_codes` | Chuỗi ký tự, độ dài nguyên | Danh sách mã theo thứ tự từ điển | Độ dài 0 → `[""]`; `"7"` dài 3 → `[]` |
| `codes_message` | Chuỗi ký tự, độ dài nguyên | Thông báo theo số mã và giới hạn `100000` | Độ dài ≤ 0 hoặc không có ký tự → cấu hình không hợp lệ; không có mã → thông báo tương ứng; quá giới hạn → báo số lượng, không sinh danh sách |

`clean_chars` bỏ mọi khoảng trắng, chuyển thành chữ hoa, loại ký tự trùng và sắp xếp. Các hàm đếm/sinh dùng danh sách đã làm sạch.

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm đệ quy | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `_count_from_size(n, L)` | `L = 0` có 1 mã; `L = 1` có `n` mã | Với `L > 1`: `C(n,L) = (n-1) × C(n,L-1)` | Mỗi lần gọi giảm `L` đi 1 | Tối đa `L + 1` lời gọi, tính cả cơ sở |
| `_generate_from_chars(chars, L)` | `L = 0` trả `[""]` | Lấy mã dài `L-1`, nối từng ký tự khác ký tự cuối | Mỗi lần gọi giảm `L` đi 1 | Tối đa `L + 1` lời gọi, tính cả cơ sở |

Hai hàm công khai `count_codes` và `generate_codes` thêm một frame gọi hàm phụ, nên tổng call stack tối đa là `L + 2` frame (với độ dài không âm).

`clean_chars` không cần đệ quy vì chỉ chuẩn hóa và sắp xếp một chuỗi. `codes_message` cũng không cần đệ quy: đây là hàm điều phối, gọi đếm trước rồi mới quyết định có sinh mã hay không.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

Gọi `n` là số ký tự khác nhau sau khi làm sạch, `C(n,L)` là số mã dài `L`:

- `C(n,0) = 1`; `C(n,1) = n`.
- Với `L > 1`, mỗi mã dài `L-1` có `n-1` lựa chọn để nối tiếp, nên `C(n,L) = (n-1) × C(n,L-1)`.

Với `"AB12"` đã làm sạch thành `["1", "2", "A", "B"]`, `n = 4`:

- Độ dài 1: `4` mã.
- Độ dài 2: `4 × 3 = 12` mã: `12, 1A, 1B, 21, 2A, 2B, A1, A2, AB, B1, B2, BA`.
- Độ dài 3: `12 × 3 = 36` mã.

## 4. Quá trình `generate_codes("AB1", 2)`; vì sao thứ tự tăng dần

`"AB1"` được làm sạch thành `["1", "A", "B"]`. Lời gọi độ dài 1 trả `["1", "A", "B"]`. Nối một ký tự khác ký tự cuối:

- `1` → `1A, 1B`
- `A` → `A1, AB`
- `B` → `B1, BA`

Kết quả: `["1A", "1B", "A1", "AB", "B1", "BA"]`. Các tiền tố được duyệt theo thứ tự từ điển; với cùng tiền tố, ký tự nối cũng theo thứ tự tăng dần. Vì thế danh sách kết quả đã tăng dần.

## 5. Độ phức tạp

Gọi `n` là số ký tự khác nhau, `L` là độ dài, `M = n × (n-1)^(L-1)` là số mã hợp lệ khi `L ≥ 1` và `n ≥ 1`. Phân tích dưới đây tính thêm bước làm sạch `O(n log n)`; phép toán số nguyên được xem là `O(1)`.

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `count_codes` | `O(n log n + L)` | `O(n + L)` gồm danh sách ký tự và call stack |
| `generate_codes` | `O(n log n + L × M)` với `n ≥ 2` | `O(n + L × M)` gồm kết quả, các danh sách trung gian và call stack |

Khi chỉ có một ký tự, việc sinh/đếm vẫn đi qua tối đa `L` mức đệ quy; với độ dài lớn, giới hạn call stack của Python cũng cần được lưu ý.

**Vì sao đếm trước khi sinh:** `count_codes` chỉ tính một số bằng đệ quy theo độ dài. `codes_message` so sánh số đó với giới hạn `100000`; nếu vượt giới hạn thì trả thông báo ngay, tránh cấp phát danh sách hàng trăm tỷ mã.

## Nghiên cứu mở rộng

`itertools.product` tạo iterator lần lượt trả về các bộ phần tử theo thứ tự lồng vòng lặp (từ trái sang phải); `repeat=L` tương đương lấy tích Descartes của cùng tập ký tự `L` lần. Iterator không tạo sẵn toàn bộ danh sách kết quả, dù các iterable đầu vào được lưu thành các pool. Cách product rồi lọc vẫn phải xét đủ `n^L` bộ, kể cả bộ có hai ký tự cạnh nhau giống nhau. Sinh đệ quy chỉ mở rộng tiền tố bằng ký tự hợp lệ.

Chạy `python nghien_cuu.py` để lặp lại phép đo. Script dùng `timeit.repeat` ba lần và ghi thời gian nhỏ nhất; thời gian thay đổi tùy máy.

| Độ dài | Số mã | Giống nhau? | `generate_codes` (giây) | product + lọc (giây) | Số bộ product xét |
|---:|---:|:---:|---:|---:|---:|
| 3 | 810 | Có | 0.000076 | 0.000500 | 1.000 |
| 4 | 7.290 | Có | 0.000658 | 0.005470 | 10.000 |
| 5 | 65.610 | Có | 0.007117 | 0.057719 | 100.000 |

Kết quả đo trên Python 3.14.6, Windows 11 10.0.26300, AMD64. Với độ dài 3/4/5, sinh đệ quy tạo lần lượt 810/7.290/65.610 mã hợp lệ; product phải xét 1.000/10.000/100.000 bộ.

**Chọn cho hệ thống:** dùng `generate_codes` sau khi `count_codes` xác nhận không vượt giới hạn. Cách này chỉ mở rộng các tiền tố hợp lệ nên tránh xét nhiều bộ chắc chắn bị loại; product phù hợp để đối chiếu/thử nghiệm hơn.

**Nguồn đã đọc:**

1. Python documentation, [`itertools.product`](https://docs.python.org/3/library/itertools.html#itertools.product).
2. Python documentation, [`timeit`](https://docs.python.org/3/library/timeit.html).
