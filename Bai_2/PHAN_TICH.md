# Phân tích lỗi: băng chuyền đóng gói cài bằng list đổi đầu cuối

## 1. _items sau bốn lần enqueue; peek đọc chỉ số nào

_items sau bốn lần enqueue của mã hiện tại là [TK204, TK203, TK202, TK201]
đơn đứng đầu hàng là TK201 nằm ở chỉ số cuối cùng của list, tức chỉ số 3 hay -1
peek đang đọc phần tử ở chỉ số 0 nên trả về TK204 là đơn mới vào nhất thay vì đơn đứng đầu hàng TK201

## 2. take_batch khi còn ít đơn

sau lần gọi take_batch lấy 3 đơn đầu tiên thì _items chỉ còn 1 đơn là TK204
lần gọi take_batch lấy 3 đơn tiếp theo vẫn lặp đủ 3 lượt nên lượt đầu lấy TK204 làm list rỗng, lượt thứ hai gọi pop trên list rỗng gây lỗi IndexError: pop from empty list
cần kiểm tra nếu hàng đợi rỗng trong vòng lặp thì dừng bằng break để chỉ lấy tối đa k đơn

## 3. Chi phí enqueue; số đo

khi list đang có i phần tử thì mỗi lần enqueue bằng insert ở chỉ số 0 phải dịch i tham chiếu sang phải một vị trí
tổng số lần dịch tham chiếu khi thêm 200.000 đơn là 19.999.900.000 lần dịch, gần 20 tỉ tham chiếu

| Số đơn | Thời gian thêm (giây) |
|---|---|
| 20.000 | 0.0460 |
| 40.000 | 0.1721 |
| 80.000 | 0.6794 |

Phiên bản Python và máy đo: Python 3.12.10, Windows 64-bit Intel

## 4. Cách lưu mới; phương thức phải viết lại

dùng collections.deque để lưu _items với đầu hàng ở chỉ số 0 bên trái và cuối hàng ở bên phải, thêm ở cuối bằng append và lấy ở đầu bằng popleft để enqueue, dequeue, peek đều đạt O(1)
các phương thức phải viết lại gồm __init__, enqueue, dequeue, take_batch
phương thức peek giữ nguyên đọc chỉ số 0 vì đầu hàng đã nằm ở bên trái, phương thức size giữ nguyên trả về len của _items

## 5. Big-O của take_batch

sau khi sửa, take_batch lặp tối đa min(k, n) lần với n là số đơn đang chờ, mỗi lần popleft và append vào danh sách kết quả đều tốn O(1) nên độ phức tạp là O(min(k, n)) hay O(k)

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| băng chuyền rỗng gọi peek, dequeue, take_batch 3 | None, None, [], còn 0 | None, None, [], còn 0 |
| có TK1, TK2 gọi take_batch 5 | [TK1, TK2], còn 0 | [TK1, TK2], còn 0 |
| có TK1, TK2 gọi take_batch 0 | [], còn 2 | [], còn 2 |
| thêm TK1, TK2 rồi dequeue, thêm TK3 rồi take_batch 2 | dequeue trả TK1, lô trả [TK2, TK3], peek là None, còn 0 | dequeue trả TK1, lô trả [TK2, TK3], peek là None, còn 0 |

## 7. Giữ list thêm ở cuối và lấy bằng pop ở chỉ số 0

nếu thêm ở cuối bằng append và lấy ở đầu bằng pop tại chỉ số 0 thì enqueue trở thành O(1) nhưng dequeue và mỗi bước trong take_batch lại phải dịch toàn bộ phần tử còn lại sang trái tốn O(n)
chi phí chỉ đổi chiều từ chậm lúc thêm sang chậm lúc lấy, khi xử lý 200.000 đơn tổng thời gian lấy hết toàn bộ vẫn là O(n^2)
cả hai cách dùng list thuần đều không đạt yêu cầu hiệu năng vì luôn tồn tại một đầu bị dịch phần tử tốn O(n)
