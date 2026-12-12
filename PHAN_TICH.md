# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thường và các trường hợp biên |
|---|---|---|
| `rotate_v1(drivers, k)` | `drivers`: list tên tài xế; `k`: số nguyên | Trả list mới đã xoay trái `k` lượt; `k` âm tương đương xoay phải. `k=0` hoặc bội của số tài xế: thứ tự không đổi nhưng vẫn là list mới. Hàng rỗng trả `[]`; một tài xế luôn giữ nguyên. Không sửa list gốc. |
| `rotate_v2(drivers, k)` | Như `rotate_v1` | Trả cùng kết quả như `rotate_v1`, bằng cách cắt-ghép list. Xử lý hàng rỗng trước khi chia dư; list gốc không đổi. |
| `next_round_message(drivers, k)` | List tên tài xế và số lượt nguyên | Trả thông báo gồm tài xế ưu tiên và tối đa hai người tiếp theo. Hàng rỗng trả `Chưa có tài xế nào trong hàng.`; một người có phần sau để trống. |

Chuẩn hóa số lượt bằng `k % n` (với `n > 0`) giúp `k` lớn hoặc âm có cùng kết quả với số bước tương đương trong một vòng.

## 2. Giải pháp 1: mô phỏng từng lượt

Tạo bản sao của hàng, rồi lặp lại thao tác đưa người đầu xuống cuối. Dùng `r = k % n` lượt nên kết quả vẫn đúng với `k` âm hoặc lớn hơn hàng, nhưng mỗi `pop(0)` phải dời các tham chiếu còn lại.

Ví dụ hàng `[An, Bình, Chi, Dũng, Em]`, `k=2`: sau lượt một là `[Bình, Chi, Dũng, Em, An]`; sau lượt hai là `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
# Mô phỏng trên bản sao để không đổi hàng gốc.
bản_sao = sao_chép(drivers)
nếu hàng rỗng: trả bản_sao
r = k chia dư n
lặp r lần:
    lấy và xóa người đầu
    thêm người đó vào cuối
trả bản_sao
```

## 3. Giải pháp 2: cắt và ghép

Tính vị trí bắt đầu mới bằng `k % n`, sau đó ghép phần từ vị trí đó đến cuối với phần đầu list. Cách này không mô phỏng từng lượt; nó tạo list kết quả mới trong một số thao tác tuyến tính theo số tài xế.

Với cùng ví dụ và `k=2`, cắt thành `[Chi, Dũng, Em]` và `[An, Bình]`, rồi ghép thành `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
# Tránh chia dư cho 0 nếu hàng rỗng.
nếu drivers rỗng: trả list rỗng mới
vị_trí = k chia dư n
trả drivers[vị_trí:] ghép với drivers[:vị_trí]
```

## 4. Đo thời gian và đếm thao tác

Đo bằng `timeit.repeat(number=3, repeat=5)`; mỗi cách được gọi làm nóng một lần trước khi đo. Bảng ghi trung vị thời gian cho một lần gọi; list đầu vào được tạo ngoài vùng đo.

Biến đếm tham chiếu:

```python
# Cách 1: mỗi pop(0) dời n-1 tham chiếu; append không dời phần tử hiện có.
shifted_refs = 0
for _ in range(k % n):
    shifted_refs += n - 1

# Cách 2: đếm tham chiếu được sao chép bởi hai lát cắt và phép ghép.
split_index = k % n
copied_refs = (n - split_index) + split_index + n
```

Với `k=n-1`, số tham chiếu dời ở cách 1 là `(n-1)²`; cách 2 sao chép `2n` tham chiếu theo cách đếm trên.

| Số tài xế `n` (`k=n-1`) | Cách 1 (giây/lần) | Cách 2 (giây/lần) | Cách 1: tham chiếu dời | Cách 2: tham chiếu sao chép |
|---:|---:|---:|---:|---:|
| 10.000 | 0,015576 | 0,000075 | 99.980.001 | 20.000 |
| 20.000 | 0,059645 | 0,000128 | 399.960.001 | 40.000 |
| 40.000 | 0,350413 | 0,000624 | 1.599.920.001 | 80.000 |

**Môi trường đo:** Python 3.15.1; Windows 10; Dell Latitude 3400, Intel Core i5-8265U @ 1.60 GHz. Thời gian thực tế có thể khác theo máy và tải hệ thống.

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: mô phỏng `pop(0)` | Giải pháp 2: cắt-ghép |
|---|---|---|
| Thời gian (Big-O) | `O(nr)`, xấu nhất `O(n²)`, với `r=k % n` | `O(n)` |
| Bộ nhớ phụ | `O(n)` cho bản sao | `O(n)` cho list kết quả và các lát cắt |
| Kết quả đo | Tăng nhanh: khoảng 0,350 giây ở 40.000 tài xế | Khoảng 0,000624 giây ở 40.000 tài xế |
| Dễ đọc, bảo trì | Dễ liên hệ với thao tác xếp hàng thực tế | Ngắn gọn; cần hiểu cắt list và phép chia dư |
| Phù hợp bối cảnh | Tốt để minh họa, không phù hợp hàng lớn | Phù hợp để trả lời nhanh với 100.000 tài xế |

`next_round_message` chọn **giải pháp 2** vì thời gian tuyến tính và số đo nhanh hơn rõ rệt. Chạy thử với 100.000 tài xế và 99.999 lượt cho kết quả yêu cầu; danh sách gốc vẫn bắt đầu bằng `TX0`.

## 6. Chạy tay với 5 tài xế và `k=7`

Do `7 % 5 = 2`, cách 1 trong chương trình chỉ cần mô phỏng hai bước; hai bước này cho cùng kết quả với bảy lượt đầy đủ.

| Bước | Cách 1: hàng sau bước mô phỏng | Cách 2: vị trí/các phần được ghép |
|---:|---|---|
| 0 | An, Bình, Chi, Dũng, Em | Chia tại vị trí 2 |
| 1 | Bình, Chi, Dũng, Em, An | Phần sau: Chi, Dũng, Em |
| 2 | Chi, Dũng, Em, An, Bình | Ghép phần trước: An, Bình |
| Kết quả | Chi, Dũng, Em, An, Bình | Chi, Dũng, Em, An, Bình |

Ở cách 1, mỗi `pop(0)` dời 4 tham chiếu; chương trình chuẩn hóa còn 2 lượt nên tổng cộng dời **8 tham chiếu**. Nếu mô phỏng đủ cả 7 lượt thì hàng đi qua các trạng thái sau lượt 3–7: `[Dũng, Em, An, Bình, Chi]`, `[Em, An, Bình, Chi, Dũng]`, `[An, Bình, Chi, Dũng, Em]`, `[Bình, Chi, Dũng, Em, An]`, rồi trở lại `[Chi, Dũng, Em, An, Bình]`; cách mô phỏng thô sẽ dời `7 × 4 = 28` tham chiếu.

Ở cách 2, không có thao tác dời phần tử trong list gốc. Hai lát cắt sao chép lần lượt 3 và 2 tham chiếu; phép ghép sao chép thêm 5 tham chiếu vào list kết quả, tổng cộng **10 tham chiếu được sao chép** theo cách đếm ở mục 4.
