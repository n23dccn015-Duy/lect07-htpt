# Chương 07 · Mô hình nhất quán

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 07 · Proxy bảo đảm tính nhất quán theo phiên

Đặt proxy giữa client và ba bản sao S1, S2, S3. Theo dõi V_read và V_write, mô phỏng độ trễ sao chép và bảo đảm Monotonic Reads cùng Read-Your-Writes. Khi bản sao đích chưa theo kịp, proxy phải chờ và lấy các bản ghi còn thiếu trước khi trả dữ liệu.

[Mã nguồn](Lab07/code/) · [Nhật ký chạy](Lab07/console_trace.txt) · [Bài tập và lời giải](B%C3%A0i%20T%E1%BA%ADp.pdf) · [Báo cáo thiết kế](B%C3%A1o%20C%C3%A1o.pdf)

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect07-htpt` và chạy `.\Lab07\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab07/run.bat) trong File Explorer.
3. Khi kịch bản kết thúc, nhấn phím bất kỳ để đóng cửa sổ.

### Giải thích lệnh chạy

`run.bat` gọi `code\main.py` để tạo ba bản sao S1, S2, S3 trong bộ nhớ. Chương trình giả lập độ trễ sao chép rồi chuyển lần đọc sang một bản sao chưa cập nhật. Dòng `STALE!` cho biết proxy phải lấy thêm bản ghi trước khi trả kết quả.

### Chạy trực tiếp bằng Python

```powershell
python -X utf8 -u .\Lab07\code\main.py
```

Cờ `-X utf8` bật chế độ UTF-8 và `-u` hiển thị log ngay khi chương trình ghi ra.

## Tình huống demo

1. **Phần A – Read-Your-Writes.** Client ghi W1 vào S1 rồi đọc R1 tại S2. Tìm dòng `Apply W1` trước khi S2 trả “Alice”.
2. **Phần B – Monotonic Reads.** Sau cập nhật W2 tại S2, client đọc R2 ở S2 và R3 ở S3. S3 nhận W1 và W2 nên cả hai lần đọc đều trả “Alice Nguyen”.
3. **Phần C – Đổi bản sao sau khi ghi.** Client ghi W3 tại S3 rồi đọc R4 ở S1. S1 lấy các bản ghi còn thiếu và trả “Alice Tran”.

## Kết quả chạy

Proxy lấy giá trị lớn nhất theo từng thành phần của `V_read` và `V_write` làm mốc kiểm tra. Cuối phiên, cả hai vector và đồng hồ của cả ba bản sao đều là `[1, 1, 1]`.

## Ảnh chụp màn hình

![Đọc tại bản sao chậm](screenshots/demo-1.png)

![Đồng bộ và trạng thái cuối phiên](screenshots/demo-2.png)
