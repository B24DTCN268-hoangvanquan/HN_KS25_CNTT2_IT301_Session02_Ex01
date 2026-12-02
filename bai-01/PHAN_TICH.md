# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Danh sách đơn hiện tại (`list`) | Từng dòng có STT, cuối dòng `Tổng: <số đơn> đơn, thu hộ <tổng tiền>` | Danh sách rỗng in `Danh sách đơn đang trống.` |
| 2 | `code`, `name`, `district`, `cod_text` (`str`) | `Đã thêm đơn <mã>. Hiện có <n> đơn.` | In `Lỗi: <thông báo>` khi mã/tên/quận trống, trùng mã (`gh1001`), tiền âm hoặc sai định dạng (`-5000`, `12.5`, `abc`) |
| 3 | `code` (`str`) | `Tìm thấy: <mã> \| <người nhận> \| <quận> \| <tiền> (đã so sánh <k> mã).` | Không có: `Không tìm thấy đơn <MÃ> (đã so sánh <k> mã).` |
| 4 | `district` (`str`) | `Quận <tên> có <k> đơn.` | Tên quận trống: `Lỗi: Quận không được để trống` |
| Menu | Phím chọn (`str`) | Chạy chức năng 1-4; phím `5` in `Đã lưu ca làm việc. Tạm biệt!` và thoát | Nhập `abc`, `7`, `2.5`, hoặc Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

- Tạo danh sách ban đầu từ `make_orders()`.
- Lặp menu chính, nhận lựa chọn từ người dùng.
- Kiểm tra lựa chọn: nếu không phải `1..5` thì báo lỗi và hỏi lại.
- Gọi hàm xử lý tương ứng cho từng chức năng `1..4`; nếu `chon == "5"` thì in lời chào và dừng.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách & tổng tiền | O(n) | Duyệt qua toàn bộ n đơn |
| 2. Thêm đơn mới | O(n) | Quét danh sách để kiểm tra trùng mã trước khi thêm |
| 3. Tra cứu đơn theo mã | O(n) | Tìm tuần tự từ đầu đến cuối |
| 4. Đếm đơn theo quận | O(n) | Duyệt qua toàn bộ n đơn để đếm |