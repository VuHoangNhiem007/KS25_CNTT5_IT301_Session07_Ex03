
# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Danh sách orders | Hiển thị từng đơn và tổng số đơn | Danh sách rỗng: Chưa có đơn nào. |
| Nhận đơn | Mã đơn (str), số tiền (str) | Thêm đơn mới trạng thái MOI | Lỗi: Mã đơn phải có dạng PC và 4 chữ số; Lỗi: Số tiền phải là số nguyên dương |
| Hủy đơn | Mã đơn (str) | Chuyển tất cả đơn cùng mã đang MOI sang HUY | Lỗi: Không có đơn PCxxxx đang chờ |
| Bỏ đơn hủy | Danh sách orders | Đã bỏ <k> đơn hủy. Còn <n> đơn. | Không có đơn hủy: Đã bỏ 0 đơn hủy. |
| Gộp đơn trùng | Danh sách orders | Đã gộp <k> đơn trùng. Còn <n> đơn. | Danh sách rỗng: Đã gộp 0 đơn trùng. |
| Đảo thứ tự | Danh sách orders | Đã đảo thứ tự danh sách. | Danh sách rỗng hoặc một đơn vẫn xử lý bình thường. |
| Thoát | Lựa chọn 5 | Đã chốt danh sách đơn. Tạm biệt! | Lựa chọn sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

Bước 1: Tạo danh sách đơn bằng make_orders().

Bước 2: Hiển thị menu chính gồm 5 chức năng.

Bước 3: Nhận lựa chọn của người dùng.

- Chọn 1: Gọi show_orders() để hiển thị danh sách.
- Chọn 2: Nhập mã đơn và số tiền, gọi add_order() để thêm đơn.
- Chọn 3: Nhập mã đơn, gọi cancel_order() để hủy đơn.
- Chọn 4: Hiển thị menu phụ:
  + Chọn 1: Gọi drop_cancelled().
  + Chọn 2: Gọi merge_duplicates().
  + Chọn 3: Gọi reverse_in_place().
- Chọn 5: Thoát chương trình.

Bước 4: Nếu dữ liệu nhập sai thì bắt ValueError và in thông báo lỗi, không làm dừng chương trình.

Bước 5: Nếu chưa chọn thoát thì quay lại menu chính.

## 3. Chạy tay compact

Danh sách ban đầu:

PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI),
PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI),
PC1006(MOI).

Thuật toán sử dụng hai chỉ số:
- read: vị trí đang đọc.
- write: vị trí tiếp theo để đưa đơn MOI vào.

Khi gặp đơn MOI, nếu read khác write thì đổi chỗ hai đơn.
Mỗi lần đổi chỗ có 2 lần gán phần tử vào list.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | 1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006 | 0 |
| 1 | 1 | Không đổi | 0 |
| 2 | 1 | 1001, 1003, 1002, 1003, 1004, 1005, 1005, 1005, 1006 | 2 |
| 3 | 2 | 1001, 1003, 1003, 1002, 1004, 1005, 1005, 1005, 1006 | 2 |
| 4 | 3 | Không đổi | 0 |
| 5 | 3 | 1001, 1003, 1003, 1005, 1004, 1002, 1005, 1005, 1006 | 2 |
| 6 | 4 | 1001, 1003, 1003, 1005, 1005, 1002, 1004, 1005, 1006 | 2 |
| 7 | 5 | 1001, 1003, 1003, 1005, 1005, 1005, 1004, 1002, 1006 | 2 |
| 8 | 6 | 1001, 1003, 1003, 1005, 1005, 1005, 1006, 1002, 1004 | 2 |

Kết quả:
- Có 7 đơn MOI ở đầu.
- Có 2 đơn HUY ở cuối.
- Tổng số lần gán: 12.
- Danh sách vẫn có 9 phần tử.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa phải dịch các phần tử phía sau. Trường hợp xấu có thể dịch gần n²/2 phần tử. | O(n²) |
| Dồn tại chỗ | Mỗi phần tử chỉ được đọc một lần và ghi tối đa một lần. | O(n) |

Giải thích:

Khi sử dụng remove trong vòng lặp, mỗi lần xóa một phần tử Python phải dịch các phần tử phía sau sang trái để lấp vị trí trống. Nếu có nhiều đơn HUY thì phải dịch rất nhiều lần.

Cách dồn tại chỗ sử dụng hai chỉ số read và write. Chỉ số read duyệt danh sách, chỉ số write xác định vị trí ghi đơn MOI. Nhờ vậy chỉ cần duyệt một lượt.

Lệnh del orders[write:] ở cuối được chấp nhận vì chỉ thực hiện một lần để cắt toàn bộ phần đuôi không cần thiết, không xóa từng phần tử trong vòng lặp.

Vì vậy cách dồn tại chỗ có độ phức tạp O(n), phù hợp với danh sách 200.000 đơn.
