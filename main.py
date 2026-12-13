"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def history_menu(reader):
    """Menu phụ chức năng 5: xem danh sách quay lại hoặc tiến tới."""
    print("1. Quay lại  2. Tiến tới")
    sub_choice = input("Chọn loại lịch sử: ").strip()
    match sub_choice:
        case "1":
            items = history(reader, "back")
            print(", ".join(items) if items else "(trống)")
        case "2":
            items = history(reader, "forward")
            print(", ".join(items) if items else "(trống)")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                print(f"Đang đọc: {reader.current}")
            case "2":
                raw_code = input("Mã bài: ")
                try:
                    code = visit(reader, raw_code)
                    print(f"Đang đọc: {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                try:
                    code = go_back(reader)
                    print(f"Đang đọc: {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                try:
                    code = go_forward(reader)
                    print(f"Đang đọc: {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "5":
                history_menu(reader)
            case "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()