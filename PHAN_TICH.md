# Phân tích kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lô | Chọn toàn bộ hoặc nhập số nguyên dương `k` | Toàn bộ theo thứ tự phát kèm số voucher và tổng giá trị, hoặc tối đa `k` voucher từ mới đến cũ | Lô rỗng in `Lô voucher đang trống.`. Nếu `k` sai, in `Lỗi: Số voucher phải là số nguyên dương`. |
| Phát voucher | Mã và giá trị dạng chuỗi | Chuẩn hóa mã, thêm voucher vào cuối, in mã, giá trị và kích thước mới | Mã phải dài 8 ký tự chữ hoặc số và bắt đầu bằng LZ. Giá trị chỉ nhận 10, 20, 50 hoặc 100. Mã trùng vẫn được phát. |
| Kiểm tra trùng | Chọn một trong hai thuật toán | Mỗi mã trùng xuất hiện một lần cùng số lượt, theo thứ tự mã tăng dần | Lô rỗng, một voucher hoặc chỉ có mã khác nhau đều in `Không có mã trùng.`. |
| Đo so sánh | Chọn chức năng 4 | Bảng thời gian tính bằng ms mỗi lượt cho 1.000, 2.000 và 4.000 mục | Dùng lô giả lập riêng. |
| Thoát | Chọn chức năng 5 | In `Đã khóa lô voucher. Tạm biệt!`. | Lựa chọn sai ở menu chính yêu cầu nhập số từ 1 đến 5. Menu phụ báo `Lựa chọn không hợp lệ.`. |

## 2. Luồng chương trình

Khởi tạo lô mẫu một lần rồi lặp menu. Mỗi lựa chọn gọi chức năng tương ứng. Chức năng phát xác thực toàn bộ dữ liệu trước khi thêm để một lần nhập lỗi giữ nguyên lô. In kết quả hoặc thông báo rồi quay về menu. Chọn 5 kết thúc vòng lặp.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1 — Dò lại danh sách cho từng mã

Tạo danh sách mã. Mỗi khi gặp mã chưa xét, dùng `count` để đếm số lần trong cả danh sách. Dùng list `seen` để mỗi mã được kiểm tra đúng một lần.

```text
Tạo list mã, list đã xét và list kết quả
Với mỗi mã chưa xét
    Đánh dấu đã xét và đếm mã trong toàn bộ list
    Nếu gặp hơn một lần, lưu (mã, số lần)
Sắp xếp và trả kết quả
```

Ví dụ, lần đầu gặp `LZ8K2Q1A` đếm được 3 lượt. Hai lần gặp lại đều bỏ qua. Tương tự, `LZ3M9P0B` có 2 lượt. Sắp xếp hai cặp cho `[(LZ3M9P0B, 2), (LZ8K2Q1A, 3)]`.

### Giải pháp 2 — Sắp xếp rồi đếm từng nhóm

Sắp xếp bản sao các mã để mã giống nhau đứng liền nhau. Với mỗi nhóm, ghi số phần tử khi gặp mã mới. Kiểm tra cả nhóm cuối sau khi duyệt.

```text
Sắp xếp bản sao chứa các mã
Duyệt theo thứ tự đã xếp và đếm độ dài nhóm hiện tại
Khi mã đổi, ghi nhóm vừa hết nếu dài hơn một
Sau vòng lặp, kiểm tra nhóm cuối theo cùng quy tắc
Trả kết quả theo thứ tự đã xếp
```

Lô mẫu sau khi xếp có bốn nhóm `LZ1X5W6D × 1 → LZ3M9P0B × 2 → LZ7T4R2C × 1 → LZ8K2Q1A × 3`. Chỉ giữ hai nhóm có số lượt từ 2 trở lên. Cả hai giải pháp chỉ đọc lô gốc.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²) xấu nhất. 193,901 ms ở n = 4.000. | O(n log n) xấu nhất. 0,294 ms ở n = 4.000. |
| Bộ nhớ phụ | O(n) cho list mã và list đã xét | O(n) cho bản sao sắp xếp, kể cả kết quả |
| Độ dễ đọc | Dễ theo dõi vì mỗi mã gọi `count` một lần | Cần hiểu cách các mã giống nhau tạo thành từng nhóm |
| Dễ bảo trì | Ít trạng thái, thích hợp đối chiếu trên lô nhỏ | Cần kiểm tra nhóm cuối và lô rỗng |
| Phù hợp lô 200.000 mã | Số lượt dò tăng quá nhanh khi có nhiều mã khác nhau | Chạy 61,509 ms trên lô giả lập 200.000 voucher |

Đo bằng `timeit`, một lượt mỗi giải pháp và mỗi cỡ, với Python 3.12.9, Windows 11 và CPU Intel64 Family 6 Model 186 Stepping 3. Dữ liệu được tạo trước phép đo. Một lượt rất ngắn có thể dao động, như ở cột giải pháp 2.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 11,174 | 0,082 |
| 2.000 | 43,921 | 0,324 |
| 4.000 | 193,901 | 0,294 |

Chọn giải pháp 2 cho lô lớn vì tránh dò lại toàn bộ lô cho từng mã. Bộ kiểm tra của giảng viên đạt **8/8**, gồm ca 200.000 voucher và chạy qua menu với dữ liệu nhập sai.

*Bản tham khảo có hỗ trợ AI. Đề quy định AI-0 cho bài này.*
