
# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm                                 | Đầu vào (kiểu dữ liệu)             | Trả về khi hợp lệ    | Trả về trong các bẫy                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------ | ---------------------------------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `same_orders_v1(ours, carrier)`    | 2 list chứa các chuỗi mã đơn hàng | trả về True (boolean)  | Bẫy 1 (khác thứ tự, khác viết hoa/thường, thừa dấu cách) **$\rightarrow$** `True`.<br />Bẫy 2 (cùng mã nhưng khác tần suất) **$\rightarrow$** `False`.<br />Bẫy 3 (khác độ dài danh sách) **$\rightarrow$** `False`.<br />Bẫy 4 (cả hai list rỗng `[]`) **$\rightarrow$** `True`.<br />Bẫy 5 (**$n = 50.000$**) **$\rightarrow$** Trả về `True`/`False` trong dưới 3 giây, không làm thay đổi list gốc.                                                                                                                                                                                                                                                                                    |
| `same_orders_v2(ours, carrier)`    | 2 list chứa các chuỗi mã đơn hàng | trả về True (boolean)  | Bẫy 1 (khác thứ tự, khác viết hoa/thường, thừa dấu cách) **$\rightarrow$** `True`.<br />Bẫy 2 (cùng mã nhưng khác tần suất) **$\rightarrow$** `False`.<br />Bẫy 3 (khác độ dài danh sách) **$\rightarrow$** `False`.<br />Bẫy 4 (cả hai list rỗng `[]`) **$\rightarrow$** `True`.<br />Bẫy 5 (**$n = 50.000$**) **$\rightarrow$** Trả về `True`/`False` trong dưới 3 giây, không làm thay đổi list gốc.                                                                                                                                                                                                                                                                                    |
| `reconcile_message(ours, carrier)` | 2 list chứa các chuỗi mã đơn hàng | Chuỗi thông báo (str) | Bẫy 1 (Khác thứ tự, khác cách viết — khớp dữ liệu): Trả về "Khớp {n} đơn."<br />Bẫy 2 (Cùng các mã nhưng khác số lần xuất hiện — lệch tần suất): Trả về "Lệch: có mã đơn không khớp."<br />Bẫy 3 (Khác số lượng đơn giữa hai bên): Kiểm tra độ dài ngay từ đầu và trả về "Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."<br />Bẫy 4 (Cả hai bên đều chưa có đơn, tức ours = [] và carrier = []): Trả về "Chưa có đơn để đối soát.".<br />Bẫy 5 (Dữ liệu lớn 50.000 đơn mỗi bên): Trả về chuỗi kết quả tương ứng (ví dụ "Khớp 50000 đơn.") trong thời gian dưới 3 giây và đảm bảo không làm thay đổi thứ tự hay định dạng của hai danh sách đầu vào. |

## 2. Giải pháp 1

Ý tưởng: Trước tiên, kIểm tra độ dài 2 danh sách, nếu bằng nhau -> tạo 2 danh sách bản sao chứa các mã đã chuẩn hóa bằng hàm normalize_code. Sau đó, duyệt qua danh sách chuẩn hóa của Shoppe với 2 danh sách để đếm số lần xuất hiện . Nếu bất kỳ mã nào số lần xuất hiện khác nhau giữa 2 bên -> Không khớp và ngược lại.

Minh họa trên ví dụ ở mục 1: 

* Dữ liệu đầu vào:
  	ours = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
  	carrier = ['DH9003', ' dh9001', 'DH9005', 'DH9002', 'DH9004 ']
* Bước 1 (Kiểm tra số lượng): len(ours) = 5 và len(carrier) = 5 (bằng nhau, tiếp tục).
* Bước 2 (Tạo bản sao chuẩn hóa):
  	norm_ours = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
  	norm_carrier = ['DH9003', 'DH9001', 'DH9005', 'DH9002', 'DH9004']
* Bước 3 (Đối chiếu tần suất từng mã):
  * Kiểm tra 'DH9001': xuất hiện 1 lần ở norm_ours và 1 lần ở norm_carrier -> khớp.
  * Kiểm tra 'DH9002': xuất hiện 1 lần ở norm_ours và 1 lần ở norm_carrier -> khớp.
  * Kiểm tra 'DH9003': xuất hiện 1 lần ở norm_ours và 1 lần ở norm_carrier -> khớp.
  * Kiểm tra 'DH9004': xuất hiện 1 lần ở norm_ours và 1 lần ở norm_carrier -> khớp.
  * Kiểm tra 'DH9005': xuất hiện 1 lần ở norm_ours và 1 lần ở norm_carrier -> khớp.
* Kết quả: Toàn bộ tần suất đều trùng khớp, hàm trả về True.

Mã giả:

Hàm same_orders_v1(ours, carrier):
	Nếu độ_dài(ours) != độ_dài(carrier):
		Trả về False

	Tạo danh sách rỗng norm_ours
	Tạo danh sách rỗng norm_carrier
	Với mỗi mã trong ours:
   		Thêm normalize_code(mã) vào cuối norm_ours
	Với mỗi mã trong carrier:
	 	Thêm normalize_code(mã) vào cuối norm_carrier

	Với mỗi mã trong norm_ours:
 	 	Nếu số_lần_xuất_hiện(mã, norm_ours) != số_lần_xuất_hiện(mã, norm_carrier):
        		Trả về False

	Trả về True

## 3. Giải pháp 2

Ý tưởng: Trước tiên, kiểm tra số lượng 2 danh sách -> loại bỏ trường hợp không khớp số lượng đơn. Tiếp theo tạo 2 danh sách chứa các mã đã chuẩn hóa và sắp xếp 2 danh sách theo thứ tự tăng dần. Sau đó, so sánh từng cặp phần tử ở cùng 1 vị trí; nếu tất cả vị trí bằng nhau thì danh sách khớp và ngược lại.

Minh họa trên ví dụ ở mục 1:

* Dữ liệu đầu vào:
  	ours = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
  	carrier = ['DH9003', ' dh9001', 'DH9005', 'DH9002', 'DH9004 ']
* Bước 1 (Kiểm tra số lượng): len(ours) = 5 và len(carrier) = 5 (bằng nhau, tiếp tục).
* Bước 2 (Tạo bản sao chuẩn hóa):
  	norm_ours = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
  	norm_carrier = ['DH9003', 'DH9001', 'DH9005', 'DH9002', 'DH9004']
* Bước 3 (Sắp xếp tăng dần hai bản sao):
  	norm_ours = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
  	norm_carrier = ['DH9001', 'DH9002', 'DH9003', 'DH9004', 'DH9005']
* Bước 4 (So sánh từng cặp vị trí i từ 0 đến 4):
  * i = 0: 'DH9001' == 'DH9001'
  * i = 1: 'DH9002' == 'DH9002'
  * i = 2: 'DH9003' == 'DH9003'
  * i = 3: 'DH9004' == 'DH9004'
  * i = 4: 'DH9005' == 'DH9005'
* Kết quả: Tất cả các cặp phần tử đều khớp, hàm trả về True.

Mã giả:

Hàm same_orders_v2(ours, carrier):
	Nếu độ_dài(ours) != độ_dài(carrier):
		Trả về False

	Tạo danh sách rỗng norm_ours
	Tạo danh sách rỗng norm_carrier
	Với mỗi mã trong ours:
   		Thêm normalize_code(mã) vào cuối norm_ours
	Với mỗi mã trong carrier:
    		Thêm normalize_code(mã) vào cuối norm_carrier

	Sắp xếp tăng dần norm_ours
	Sắp xếp tăng dần norm_carrier

	Với i chạy từ 0 đến độ_dài(norm_ours) - 1:
    		Nếu norm_ours[i] != norm_carrier[i]:
        		Trả về False

	Trả về True

## 4. Đo thời gian bằng timeit

| n    | Giải pháp 1 (giây)  | Giải pháp 2 (giây) |
| ---- | ---------------------- | --------------------- |
| 1000 | **0,0589 giây** | 0,000896 giây        |
| 2000 | 0,1907 giây           | 0,001202 giây        |
| 4000 | 0,9736 giây           | 0,002102 giây        |

Phiên bản Python và máy đo: Python 3.15 và Dell Inspiron 3543 (CPU Intel Core i5-5200U, RAM 8 GB, hệ điều hành Windows 10 ltsc

## 5. So sánh

| Tiêu chí                | Giải pháp 1                                                                                                                                                  | Giải pháp 2                                                                                                                                                   |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Thời gian (Big-O)        | **$O(n^2)$**                                                                                                                                           | **$O(n \log n)$**                                                                                                                                       |
| Bộ nhớ phụ (Big-O)     | **$O(n)$**                                                                                                                                             | **$O(n)$**                                                                                                                                              |
| Kết quả đo             | `0,0589s` (n=1000) **$\rightarrow$** `0,1907s` (n=2000) **$\rightarrow$** `0,9736s` (n=4000) — tăng gấp ~4 lần mỗi khi n gấp đôi | `0,000896s` (n=1000) **$\rightarrow$** `0,001202s` (n=2000) **$\rightarrow$** `0,002102s` (n=4000) — nhanh hơn gấp ~463 lần ở n=4000 |
| Dễ đọc, dễ bảo trì  | Dễ hiểu tư duy đếm tần suất trực tiếp, nhưng chi phí tính toán ẩn trong hàm `.count()` dễ gây chậm khi mở rộng dữ liệu                 | Ngắn gọn, logic tách bạch rõ ràng giữa bước chuẩn hóa và bước đối chiếu sau khi sắp xếp                                                      |
| Phù hợp với bối cảnh | **Không đạt:** khi **$n = 50.000$** ước tính mất hơn 2 phút, vi phạm giới hạn 3 giây của ngày sale                                | **Rất phù hợp:** xử lý **$50.000$** đơn chỉ mất vài chục mili-giây (đạt chuẩn dưới 3 giây) và bảo toàn dữ liệu gốc        |

Giải pháp được chọn và lý do: Giải pháp 2 (`same_orders_v2` — Chuẩn hóa kết hợp sắp xếp). Lý do: Giải pháp 2 có độ phức tạp thời gian **$O(n \log n)$** vượt trội hoàn toàn so với **$O(n^2)$** của Giải pháp 1. Kết quả đo thực tế cho thấy tại mốc **$n = 4.000$**, Giải pháp 1 đã mất gần 1 giây (`0,9736s`), nên nếu chạy với **$50.000$** đơn vào cuối ngày sale sẽ vượt xa giới hạn 3 giây; trong khi đó Giải pháp 2 chỉ tốn `0,002102s` tại **$n = 4.000$** và dễ dàng hoàn thành **$50.000$** đơn trong vài chục mili-giây.

## 6. Chạy tay

| Bước | Giải pháp 1                                                                                                                                                                                                                                        | Giải pháp 2                                                                                                                                                                                                                       |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1      | `len(ours) = 3` bằng `len(carrier) = 3` **$\rightarrow$** Thỏa điều kiện, đi tiếp.                                                                                                                                                | `len(ours) = 3` bằng `len(carrier) = 3` **$\rightarrow$** Thỏa điều kiện, đi tiếp.                                                                                                                               |
| 2      | Tạo 2 bản sao chuẩn hóa<br />norm_ours = ['DH9001', 'DH9001', 'DH9002']<br />norm_carrier = ['DH9001', 'DH9002', 'DH9002']                                                                                                                       | Tạo 2 bản sao chuẩn hóa:<br />norm_ours = ['DH9001', 'DH9001', 'DH9002']<br />norm_carrier = ['DH9001', 'DH9002', 'DH9002']                                                                                                     |
| 3      | Bắt đầu duyệt từng phần tử `code` trong `norm_ours` để đếm tần suất.                                                                                                                                                                | Sắp xếp tăng dần 2 bản sao:<br />norm_ours = ['DH9001', 'DH9001', 'DH9002']<br />norm_carrier = ['DH9001', 'DH9002', 'DH9002']                                                                                                 |
| 4      | Xét phần tử đầu tiên code = 'DH9001':<br />`norm_ours.count('DH9001')` = **2**<br />`norm_carrier.count('DH9001')` = **1**<br />Vì `2 != 1` **$\rightarrow$** Dừng vòng lặp và trả về  **`False`** . | Duyệt chỉ số `i` từ `0` đến `2`:<br />`i = 0`: `'DH9001' == 'DH9001'` (Khớp, tăng `i`).<br />`i = 1`: `'DH9001' != 'DH9002'` **$\rightarrow$** Dừng vòng lặp và trả về  **`False`** . |
