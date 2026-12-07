# PHÂN TÍCH VÀ THIẾT KẾ
## Pharmacity Order Cleanup CLI

## 1. Dữ liệu và cấu trúc

Mỗi đơn là một list gồm ba phần tử:

- `order[0]`: mã đơn, dạng `PC` và bốn chữ số.
- `order[1]`: trạng thái `MOI` hoặc `HUY`.
- `order[2]`: số tiền nguyên dương.

Danh sách `orders` lưu đơn theo thứ tự nhận. Các hàm nghiệp vụ nhận danh sách làm tham số, không gọi `input()` hoặc `print()`.

## 2. Input / Output và trường hợp biên

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem danh sách | `orders` | In từng đơn và tổng số đơn; danh sách rỗng in `Chưa có đơn nào.` |
| Nhận đơn | Mã đơn, số tiền | Thêm `[mã, "MOI", tiền]`; mã sai báo `Mã đơn phải có dạng PC và 4 chữ số`; tiền sai báo `Số tiền phải là số nguyên dương`. |
| Hủy đơn | Mã đơn | Chuyển tất cả đơn cùng mã đang `MOI` thành `HUY`; trả số đơn đã hủy. Nếu không có đơn chờ báo `Không có đơn <MÃ> đang chờ`. |
| Bỏ đơn hủy | `orders` | Xóa mọi đơn `HUY` tại chỗ, trả số đơn đã bỏ; danh sách rỗng hoặc không có đơn hủy đều hợp lệ. |
| Gộp đơn trùng | `orders` | Chỉ gộp các mã trùng đứng liền nhau, giữ đơn đầu nhóm; trả số đơn đã bỏ. Danh sách rỗng hợp lệ. |
| Đảo thứ tự | `orders` | Đảo tại chỗ bằng hai chỉ số; danh sách rỗng hoặc một đơn không thay đổi. |

### Kiểm tra dữ liệu

1. Mã nhận đơn được bỏ khoảng trắng hai đầu, chuyển thành chữ hoa, sau đó phải có đúng sáu ký tự: `PC` và bốn chữ số.
2. Số tiền chuyển được sang số nguyên và phải lớn hơn 0. Chuỗi rỗng, chữ, số thập phân hoặc số không hợp lệ đều báo đúng thông báo.
3. Hủy đơn không tìm thấy mã đang chờ, kể cả đơn đã mang trạng thái `HUY`, sẽ báo lỗi thay vì làm chương trình dừng.
4. Lựa chọn menu phụ không phải 1, 2, 3 in `Lựa chọn không hợp lệ.`; lựa chọn menu chính không phải 1 đến 5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Luồng chương trình

1. Gọi `make_orders()` để tạo danh sách 9 đơn mẫu.
2. In menu chính và đọc lựa chọn.
3. Với lựa chọn 1, gọi hàm hiển thị danh sách.
4. Với lựa chọn 2, nhận mã và số tiền, gọi `add_order`; bắt `ValueError` và in tiền tố `Lỗi: `.
5. Với lựa chọn 3, nhận mã, gọi `cancel_order`; bắt lỗi tương tự.
6. Với lựa chọn 4, hiển thị menu phụ và gọi một trong ba hàm dọn.
7. Với lựa chọn 5, in lời chào tạm biệt và kết thúc vòng lặp.

## 4. Chạy tay thuật toán compact trên 9 đơn mẫu

Ký hiệu ngắn: `1001M` là đơn PC1001 trạng thái MOI; `1002H` là đơn PC1002 trạng thái HUY. Chỉ số list bắt đầu từ 0.

Danh sách ban đầu:

`[1001M, 1002H, 1003M, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M]`

Thuật toán duyệt `read_index` từ trái sang phải. `write_index` là vị trí tiếp theo dành cho đơn MOI. Khi gặp MOI sau một hay nhiều đơn HUY, dịch đoạn HUY sang phải rồi đặt đơn MOI vào `write_index`. Nhờ vậy, thứ tự các đơn MOI được giữ nguyên và các đơn HUY dần về cuối.

| Bước | Chỉ số đọc | Chỉ số ghi | Thao tác | Danh sách sau bước |
|---:|---:|---:|---|---|
| 0 | - | 0 | Khởi tạo | 1001M, 1002H, 1003M, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M |
| 1 | 0 | 0 | 1001M đã đúng vị trí | 1001M, 1002H, 1003M, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M |
| 2 | 1 | 1 | 1002H, bỏ qua | 1001M, 1002H, 1003M, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M |
| 3 | 2 | 1 | Đẩy 1002H sang phải, đưa 1003M về vị trí 1 | 1001M, 1003M, 1002H, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M |
| 4 | 3 | 2 | Đẩy 1002H sang phải, đưa 1003M về vị trí 2 | 1001M, 1003M, 1003M, 1002H, 1004H, 1005M, 1005M, 1005M, 1006M |
| 5 | 4 | 3 | 1004H, bỏ qua | 1001M, 1003M, 1003M, 1002H, 1004H, 1005M, 1005M, 1005M, 1006M |
| 6 | 5 | 3 | Đẩy hai đơn HUY sang phải, đưa 1005M về vị trí 3 | 1001M, 1003M, 1003M, 1005M, 1002H, 1004H, 1005M, 1005M, 1006M |
| 7 | 6 | 4 | Đẩy hai đơn HUY sang phải, đưa 1005M về vị trí 4 | 1001M, 1003M, 1003M, 1005M, 1005M, 1002H, 1004H, 1005M, 1006M |
| 8 | 7 | 5 | Đẩy hai đơn HUY sang phải, đưa 1005M về vị trí 5 | 1001M, 1003M, 1003M, 1005M, 1005M, 1005M, 1002H, 1004H, 1006M |
| 9 | 8 | 6 | Đẩy hai đơn HUY sang phải, đưa 1006M về vị trí 6 | 1001M, 1003M, 1003M, 1005M, 1005M, 1005M, 1006M, 1002H, 1004H |

Kết quả: 7 đơn MOI ở đầu và 2 đơn HUY ở cuối. Theo cách đếm trong code, mỗi phép gán một phần tử vào list được tính một lần. Tổng số lần gán là **16**: bước 3 có 2, bước 4 có 2, các bước 6 đến 9 mỗi bước có 3. Các bước không cần di chuyển có 0 phép gán.

## 5. So sánh xóa bằng remove và dồn tại chỗ

Giả sử danh sách có (n) phần tử và cần bỏ (k) đơn hủy.

### Cách cũ: remove trong vòng lặp

Mỗi lần `remove` phải tìm phần tử và dịch các phần tử phía sau sang trái. Nếu xóa nhiều đơn ở đầu danh sách, tổng số phần tử phải dịch có thể xấp xỉ:

[
(n-1) + (n-2) + cdots + (n-k)
]

Độ phức tạp xấu nhất là (O(n^2)). Với hàng trăm nghìn đơn, số lần dịch rất lớn nên chương trình chậm.

### Cách mới: dồn bằng hai chỉ số

- `read_index` đọc từng đơn đúng một lần.
- `write_index` chỉ vị trí ghi tiếp theo của đơn được giữ lại.
- Khi gặp đơn MOI, nếu vị trí đọc khác vị trí ghi thì gán đơn đó về trước; sau đó tăng `write_index`.
- Sau khi duyệt xong, số đơn bị bỏ là độ dài ban đầu trừ `write_index`.
- Chỉ gọi `del orders[write_index:]` đúng một lần để cắt phần đuôi.

Độ phức tạp dồn là (O(n)), phần cắt đuôi một lần có chi phí tuyến tính theo số phần tử bị bỏ. Tổng thể vẫn là (O(n)), bộ nhớ phụ (O(1)), và thứ tự các đơn MOI được giữ nguyên.

### Vì sao del ở cuối được chấp nhận?

`del orders[write_index:]` chỉ chạy một lần sau khi đã dồn xong. Nó không lặp lại việc dịch phần đuôi cho từng đơn bị hủy. Đây là thao tác cắt một đoạn liên tục ở cuối list, không phải xóa từng phần tử ở giữa trong vòng lặp, nên không tạo ra chi phí bậc hai.

## 6. Độ phức tạp các thao tác

| Hàm | Thời gian | Bộ nhớ phụ | Ghi chú |
|---|---:|---:|---|
| `add_order` | (O(1)) trung bình | (O(1)) | Thêm một phần tử cuối list |
| `cancel_order` | (O(n)) | (O(1)) | Duyệt một lượt |
| `compact` | (O(n^2)) xấu nhất | (O(1)) | Một lượt đọc, dịch đoạn HUY để giữ ổn định thứ tự MOI |
| `drop_cancelled` | (O(n)) | (O(1)) | Một lượt dồn và cắt đuôi một lần |
| `merge_duplicates` | (O(n)) | (O(1)) | Một lượt đọc và ghi |
| `reverse_in_place` | (O(n)) | (O(1)) | Khoảng (n/2) lần đổi chỗ |

**Lưu ý:** `compact` cần giữ nguyên thứ tự tương đối của các đơn MOI và đưa các đơn HUY về cuối. Cách dịch đoạn HUY tại chỗ đáp ứng hai điều kiện này mà không tạo list phụ, nhưng số phép dịch có thể tăng theo (O(n^2)). Bài kiểm tra hiệu năng 200.000 đơn áp dụng cho `drop_cancelled`, hàm sử dụng thuật toán dồn tuyến tính.
