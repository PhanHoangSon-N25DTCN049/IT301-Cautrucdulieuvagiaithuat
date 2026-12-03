# Phân tích và thiết kế: số cách ghép thẻ quà tặng

## 1. Input / Output

Mệnh giá và số tiền được tính theo nghìn đồng. Hai cách đếm coi các thẻ giống
mệnh giá là không phân biệt nhau, và hai cách ghép chỉ khác thứ tự thẻ vẫn là
một cách.

| Hàm | Input | Kết quả thường | Bẫy / trường hợp biên |
|---|---|---|---|
| `clean_values(values)` | List các mệnh giá | List số nguyên dương, không lặp, tăng dần | Bỏ giá trị 0, âm và giá trị không phải số nguyên; list rỗng trả `[]`. |
| `count_pay_ways_v1(amount, values)` | Số tiền nguyên và list mệnh giá | Số cách ghép không kể thứ tự | `amount == 0` trả `1` (không dùng thẻ), `amount < 0` trả `0`; mệnh giá lặp bị tính một lần, 0 và âm bị bỏ; không ghép được trả `0`. |
| `count_pay_ways_v2(amount, values)` | Như v1 | Cùng kết quả với v1, tính bằng quy hoạch động từ dưới lên | Cùng quy tắc cho amount âm/0, giá trị bẩn và trường hợp không có cách ghép. |
| `pay_ways_message(amount, values)` | Số tiền và list mệnh giá | Trả thông báo số cách; mệnh giá được làm sạch và in tăng dần | Số tiền <= 0 trả `Số tiền không hợp lệ.`; không có cách trả thông báo không ghép được. |

Hai ví dụ yêu cầu:

```text
clean_values([50, 20, 10, 20, 0, -10]) -> [10, 20, 50]
count_pay_ways_v1(100, [10, 20, 50]) -> 10
count_pay_ways_v2(35, [10, 20]) -> 0
count_pay_ways_v1(0, [10, 20]) -> 1
```

## 2. Giải pháp 1 — đệ quy có ghi nhớ

**Ý tưởng:** Với mệnh giá hiện tại, tách số cách thành hai nhánh: dùng thêm
một thẻ mệnh giá này (giữ nguyên vị trí mệnh giá) hoặc bỏ mệnh giá này và
chuyển sang mệnh giá tiếp theo. Dùng `lru_cache` để mỗi bài toán con
`(vị_trí_mệnh_giá, số_tiền_còn_lại)` chỉ được tính một lần.

Ví dụ 100 từ 10, 20, 50: từ `ways(10, 100)` tách thành
`ways(10, 90) + ways(20, 100)`. Nhánh đầu tiếp tục dùng thêm thẻ 10; nhánh
sau bỏ thẻ 10 và chỉ xét 20, 50. Khi số tiền còn lại bằng 0 có đúng một
cách hoàn tất; khi hết mệnh giá mà số tiền vẫn dương thì có 0 cách.

Mã giả:

```text
ways(i, remaining):
    nếu remaining == 0: trả 1
    nếu remaining < 0 hoặc i == số_mệnh_giá: trả 0
    trả ways(i, remaining - values[i]) + ways(i + 1, remaining)
ghi nhớ kết quả ways(i, remaining)
```

**Ba câu hỏi kiểm tra đệ quy:**

1. **Điều kiện dừng:** `remaining == 0` là một cách hoàn tất; `remaining < 0`
   hoặc đã xét hết mệnh giá là không có cách.
2. **Bài toán con nhỏ hơn:** Nhánh dùng thẻ giảm `remaining`; nhánh bỏ thẻ
   tăng `i`, nên tiến đến một điều kiện dừng.
3. **Kết hợp kết quả:** Hai nhánh rời nhau (có dùng mệnh giá `i` hay không),
   nên cộng số cách của hai nhánh và không đếm trùng thứ tự thẻ.

Độ sâu ngăn xếp tối đa xấp xỉ `amount / mệnh_giá_nhỏ_nhất + số_mệnh_giá + 1`.
Với mệnh giá 1 và amount 1.000, độ sâu khoảng 1.007 mức. Hàm tăng tạm giới
hạn đệ quy đủ cho độ sâu này rồi khôi phục giới hạn cũ. Bộ nhớ cache tối đa
O(m*A), ngoài ra call stack dùng O(A/min_value + m), với m là số mệnh giá và
A là số tiền.

Ví dụ amount 40, mệnh giá 10 và 20:

```text
ways(10, 40)
= ways(10, 30) + ways(20, 40)
= ways(10, 20) + ways(20, 30) + ways(20, 40)
...
```

`ways(20, 20)` được đi tới từ nhánh `ways(10, 20)` khi bỏ mệnh giá 10, và
cũng từ nhánh `ways(20, 40)` khi dùng một thẻ 20. Lần gọi thứ hai là cache
hit nên không tính lại phần bài toán con.

## 3. Giải pháp 2 — quy hoạch động một chiều

**Ý tưởng:** Tạo `ways[s]` là số cách tạo tổng s, khởi tạo `ways[0] = 1`.
Với từng mệnh giá, cập nhật tổng từ chính mệnh giá đó tăng dần đến amount;
thứ tự cập nhật bảo đảm có thể dùng nhiều thẻ cùng mệnh giá nhưng không đếm
các thứ tự hoán vị riêng.

Ví dụ dùng thẻ 10, 20, 50 để ghép 100: bắt đầu có một cách tạo 0; xử lý thẻ
10 để tính các tổng bội 10, tiếp tục cộng các cách dùng thẻ 20, rồi thẻ 50.
Kết thúc `ways[100] = 10`.

Mã giả:

```text
ways = list 0 có độ dài amount + 1
ways[0] = 1
với mỗi coin trong values tăng dần:
    với subtotal từ coin đến amount:
        ways[subtotal] += ways[subtotal - coin]
trả ways[amount]
```

Giải pháp không dùng đệ quy, nên call stack phụ O(1). Bảng một chiều dùng
O(A) bộ nhớ; thời gian O(m*A).

## 4. Đo thời gian và số lời gọi

Đo `timeit` với các mệnh giá `[1, 2, 5, 10, 20, 50]`, mỗi phép đo một lần.
Với giải pháp đệ quy, tổng lời gọi là cache hits cộng cache misses; một miss
là một trạng thái thực sự được tính, còn hit là lời gọi lặp được lấy từ cache.

| Số tiền | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Tổng lời gọi đệ quy | Cache miss / hit |
|---:|---:|---:|---:|---:|
| 50 | 0.000141 | 0.000012 | 601 | 351 / 250 |
| 100 | 0.000253 | 0.000023 | 1.201 | 701 / 500 |
| 150 | 0.000321 | 0.000033 | 1.801 | 1.051 / 750 |
| 200 | 0.000520 | 0.000044 | 2.401 | 1.401 / 1.000 |

Môi trường đo: Python **3.14.2 (64-bit)**, **Windows 11 Home Single
Language**, CPU **Intel Core i5-12450HX**. Thời gian rất ngắn nên có thể dao
động theo tải hệ thống; bảng là kết quả thực tế của một lượt `timeit` trên
máy này, không phải cam kết thời gian cho mọi máy.

## 5. So sánh

| Tiêu chí | Giải pháp 1: đệ quy có cache | Giải pháp 2: quy hoạch động |
|---|---|---|
| Thời gian | O(m*A) trạng thái, mỗi trạng thái O(1) ngoài chi phí lời gọi | O(m*A) |
| Bộ nhớ phụ, kể cả call stack | O(m*A) cache + O(A/min_value + m) stack | O(A) bảng + O(1) stack |
| Kết quả đo | 0.000141 / 0.000253 / 0.000321 / 0.000520 giây ở A=50/100/150/200 | 0.000012 / 0.000023 / 0.000033 / 0.000044 giây |
| Dễ đọc, dễ bảo trì | Thể hiện trực tiếp hai lựa chọn dùng hoặc bỏ một mệnh giá; cần hiểu cache và điều kiện dừng | Vòng lặp và bảng `ways` rõ ràng, nhưng phải giữ đúng thứ tự duyệt coin/tổng |
| Phù hợp với bối cảnh | Tốt để học đệ quy và tránh tính lại bài toán con; dùng thêm bộ nhớ cache và call stack | Phù hợp hơn cho số tiền lớn; không có nguy cơ tràn call stack và nhanh hơn trong đo thử |

**Lựa chọn:** `pay_ways_message` dùng giải pháp 2. Cả hai cho kết quả như
nhau, nhưng quy hoạch động chạy nhanh hơn trong các kích thước đã đo, chỉ
dùng O(A) bộ nhớ và không cần tăng giới hạn đệ quy. Với A = 1.000, nó trả
kết quả chính xác `103119386` trong bài kiểm tra dưới 2 giây.

## 6. Chạy tay: 40 nghìn đồng từ thẻ 10 và 20

### Đệ quy có ghi nhớ

Gọi `ways(i, remaining)`, trong đó `i=0` là thẻ 10 và `i=1` là thẻ 20.

| Thứ tự | Bài toán con | Kết quả |
|---:|---|---:|
| 1 | `ways(0, 40) = ways(0, 30) + ways(1, 40)` | Chưa biết |
| 2 | `ways(0, 30) = ways(0, 20) + ways(1, 30)` | Chưa biết |
| 3 | `ways(0, 20) = ways(0, 10) + ways(1, 20)` | Chưa biết |
| 4 | `ways(0, 10) = ways(0, 0) + ways(1, 10)` | Chưa biết |
| 5 | `ways(0, 0) = 1` | 1 |
| 6 | `ways(1, 10) = ways(1, -10) + ways(2, 10) = 0` | 0 |
| 7 | `ways(0, 10) = 1 + 0` | 1 |
| 8 | `ways(1, 20) = ways(1, 0) + ways(2, 20) = 1` | 1 |
| 9 | `ways(0, 20) = 1 + 1` | 2 |
| 10 | `ways(1, 30) = ways(1, 10) + ways(2, 30) = 0` | 0 |
| 11 | `ways(0, 30) = 2 + 0` | 2 |
| 12 | `ways(1, 40) = ways(1, 20) + ways(2, 40) = 1` | 1 |
| 13 | `ways(0, 40) = 2 + 1` | 3 |

Trong đệ quy thuần, `ways(1, 20)` được tính khi đi qua `ways(0, 20)` và lại
được yêu cầu qua `ways(1, 40)`; `ways(1, 10)` cũng được gọi từ hai nhánh.
`lru_cache` chỉ tính mỗi trạng thái lần đầu, các lần sau là cache hit.

### Quy hoạch động

Khởi tạo `ways[0..40] = 0` rồi đặt `ways[0] = 1`.

| Thứ tự | Mệnh giá đang xét | Các cập nhật có giá trị khác 0 liên quan đến 40 | `ways[40]` |
|---:|---:|---|---:|
| 1 | 10 | `ways[10]=1`, `ways[20]=1`, `ways[30]=1`, `ways[40]=1` | 1 |
| 2 | 20 | `ways[20] += ways[0]` thành 2; `ways[30] += ways[10]` thành 2; `ways[40] += ways[20]` thành 3 | 3 |

Mệnh giá 10 tạo một cách cho tổng 40; mệnh giá 20 bổ sung cách `20+20` và
`10+10+20`. Kết quả cuối là 3 cách: `10+10+10+10`, `10+10+20`, `20+20`.
