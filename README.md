# Chương 07 · Mô hình nhất quán

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 07 · Proxy bảo đảm tính nhất quán theo phiên

Đặt proxy giữa client và ba bản sao S1, S2, S3. Theo dõi V_read và V_write, mô phỏng độ trễ sao chép và bảo đảm Monotonic Reads cùng Read-Your-Writes. Khi bản sao đích chưa theo kịp, proxy phải chờ và lấy các bản ghi còn thiếu trước khi trả dữ liệu.

[Mã nguồn](Lab07/code/) · [Nhật ký chạy](Lab07/console_trace.txt) · [Bài tập và lời giải](B%C3%A0i%20T%E1%BA%ADp.pdf) · [Báo cáo thiết kế](B%C3%A1o%20C%C3%A1o.pdf)

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect07-htpt` và chạy `.\Lab07\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab07/run.bat) trong File Explorer.
3. Đọc kết quả trong cửa sổ lệnh. Khi kịch bản hoàn tất, nhấn phím bất kỳ để đóng cửa sổ.

Để chạy trực tiếp từ `lect07-htpt`, dùng lệnh sau.

```powershell
python -X utf8 -u .\Lab07\code\main.py
```

## Kết quả chạy

Ba bản sao lưu dữ liệu trong RAM. Proxy lấy giá trị lớn nhất theo từng thành phần của `V_read` và `V_write` làm mốc kiểm tra. W1 ghi “Alice” ở S1. Khi R1 chuyển sang S2, proxy lấy W1 trước khi trả “Alice”. Sau W2 ở S2, R2 và R3 đều trả “Alice Nguyen” dù R3 đọc ở S3. Sau W3 ở S3, R4 đọc “Alice Tran” từ S1.

Cuối phiên cả ba bản sao có vector `[1, 1, 1]`. Độ trễ được mô phỏng khi áp dụng từng bản ghi còn thiếu.

## Ảnh chụp màn hình

![Đọc tại bản sao chậm](screenshots/demo-1.png)

![Đồng bộ và trạng thái cuối phiên](screenshots/demo-2.png)
