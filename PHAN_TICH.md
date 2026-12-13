# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không cần nhập thêm | Đang đọc: <mã bài hiện tại> | Ban đầu ở trang chủ in Đang đọc: A100 |
| 2 | raw_code (kiểu str) | Đang đọc: <mã bài mới> (đồng thời đẩy bài cũ vào back và xóa sạch forward) | Mã sai định dạng in Lỗi: Mã bài phải có dạng A và 3 chữ số; nhập trùng bài đang đọc in Lỗi: Bạn đang đọc bài <mã> |
| 3 | Không cần nhập thêm | Đang đọc: <mã bài trước đó> (đồng thời đẩy bài vừa rời vào forward) | Khi danh sách back rỗng in Lỗi: Không có bài để quay lại |
| 4 | Không cần nhập thêm | Đang đọc: <mã bài kế tiếp> (đồng thời đẩy bài đang đọc vào back) | Khi danh sách forward rỗng in Lỗi: Không có bài để tiến tới |
| 5 (2 loại lịch sử) | sub_choice (1 hoặc 2) | In các mã bài cách nhau bởi dấu phẩy theo thứ tự sắp tới trước, không làm đổi back và forward | Danh sách được chọn đang rỗng in (trống); nhập sai menu phụ in Lựa chọn không hợp lệ. |
| Menu | choice (kiểu str) | Chạy chức năng từ 1 đến 5, chọn 6 in Cảm ơn bạn đã đọc VnExpress! rồi dừng | Nhập sai (chữ, số ngoài 1-6, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. và hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo trạng thái reader = Reader() với bài đang đọc mặc định là A100, back là deque(maxlen=5) rỗng và forward là list rỗng.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 6 chức năng đọc báo.
   - Đọc lựa chọn choice từ bàn phím.
   - Nếu choice là 1: in mã bài đang đọc reader.current.
   - Nếu choice là 2: đọc chuỗi mã bài, gọi visit(reader, raw_code) để chuẩn hóa chữ hoa bằng check_code, kiểm tra khác bài đang đọc, đẩy bài cũ vào cuối back, cập nhật reader.current và xóa sạch forward; nếu dính ValueError thì in Lỗi: kèm thông báo.
   - Nếu choice là 3: gọi go_back(reader) đẩy bài hiện tại vào forward và lấy bài ở cuối back làm bài đang đọc mới; nếu back rỗng thì bắt ValueError và in lỗi.
   - Nếu choice là 4: gọi go_forward(reader) đẩy bài hiện tại vào back và lấy bài trên đỉnh forward làm bài đang đọc mới; nếu forward rỗng thì bắt ValueError và in lỗi.
   - Nếu choice là 5: gọi history_menu(reader) hỏi chọn 1 (quay lại) hoặc 2 (tiến tới), dùng history(reader, which) lấy bản sao đảo ngược để in từ bài sắp tới trước mà không làm thay đổi dữ liệu gốc.
   - Nếu choice là 6: in lời cảm ơn và dùng break thoát chương trình.
   - Trường hợp khác: báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo ban đầu | A100 | [] | [] |
| 3. Quay lại (lỗi rỗng) | A100 | [] | [] |
| 2. Mở bài a201 | A201 | [A100] | [] |
| 2. Mở bài A202 | A202 | [A100, A201] | [] |
| 2. Mở bài A202 (lỗi trùng) | A202 | [A100, A201] | [] |

## 4. deque(maxlen) và Big-O

- Vì sao xóa phần tử đầu list mỗi lần đầy là chậm và dễ sai:
  - Khi dùng list Python thông thường, mỗi lần gọi pop(0) để bỏ bài cũ nhất ở đầu danh sách đều phải dịch toàn bộ các phần tử đứng sau sang trái một ô nên tốn O(n). Ngoài ra, việc tự viết câu lệnh kiểm tra độ dài và xóa thủ công ở nhiều chỗ dễ xảy ra lỗi lệch chỉ số hoặc xóa nhầm bài vừa đọc nếu đặt nhầm vị trí trước khi thêm mới.
- Cách hoạt động của deque(maxlen=5) khi append lúc đã đủ 5 phần tử:
  - Hàng đợi hai đầu deque với giới hạn maxlen=5 tự động đẩy phần tử cũ nhất ở đầu bên trái (chỉ số 0) ra ngoài trong O(1) ngay khi append thêm phần tử mới vào cuối bên phải, luôn giữ đúng 5 bài gần nhất mà không cần kiểm tra độ dài thủ công.
- Độ phức tạp Big-O của các thao tác (với k là số bài trong lịch sử, tối đa bằng 5):
  - visit, go_back, go_forward đều chạy trong O(1) vì thao tác append, pop ở hai đầu deque và cuối list đều không phải dịch chuyển phần tử.
  - history tốn O(k) (tức O(1) với giới hạn tối đa 5 bài của back) do tạo một list bản sao theo chiều ngược lại để hiển thị.