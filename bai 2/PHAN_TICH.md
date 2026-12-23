# Phân tích bài 2: bảng xếp hạng shop

## Thiết kế và quy tắc

`ShopRanking` giữ `shops` là danh sách cặp `(mã, điểm)` đã xếp, cùng `by_code` là từ điển tra mã tồn tại và điểm hiện tại. Một cặp `a` đứng trước `b` khi điểm của `a` lớn hơn, hoặc điểm bằng nhau và mã `a` nhỏ hơn theo thứ tự chuỗi. Mã được trim và viết hoa trước khi xác thực/tra cứu; hợp lệ theo `SL` và đúng ba chữ số.

Mã giả so sánh: `a.rating > b.rating OR (a.rating == b.rating AND a.code < b.code)`. Điểm phải là số trong `[0, 5]` (boolean không được coi là điểm).

## Input/Output

- `add(code: str, rating: number)`: in thông báo thành công hoặc lỗi và trả bool. Kiểm tra mã, điểm, trùng theo thứ tự đó. Chuẩn hóa mã trước khi kiểm tra; mã trùng như `" sl103 "` bị từ chối như `SL103`. Điểm ngoài `[0,5]` không làm đổi bảng.
- `update(code: str, rating: number)`: kiểm tra điểm trước khi tìm shop; in thông báo và trả bool. Điểm sai bị từ chối dù mã không tồn tại. Mã hợp lệ nhưng không có trong bảng cho thông báo không có shop. Điểm hợp lệ thì bỏ cặp cũ, cập nhật và chèn cặp mới.
- `top(k: int)`: trả danh sách chuỗi xếp hạng; `k <= 0` trả `[]`, k lớn hơn số shop trả toàn bộ.
- `rank_of(code: str)`: trả chuỗi hạng trên tổng số shop, hoặc thông báo không tìm thấy; chuẩn hóa mã đầu vào.

## Update từng bước

1. Chuẩn hóa mã và xác thực điểm.
2. Tìm shop trong từ điển; nếu thiếu thì báo lỗi.
3. Lưu điểm cũ, tìm và xóa cặp cũ khỏi danh sách.
4. Ghi điểm mới vào từ điển.
5. Chèn cặp mới bằng cách dịch các cặp đứng sau nó sang phải.

Phải xóa trước khi chèn để shop không tồn tại hai lần và để số shop không đổi.

```mermaid
flowchart TD
    A([Bắt đầu update]) --> B{Điểm trong [0,5]?}
    B -- Không --> X[In lỗi điểm, trả về]
    B -- Có --> C{Mã có trong từ điển?}
    C -- Không --> Y[In không có shop, trả về]
    C -- Có --> D[Lưu điểm cũ và xóa cặp khỏi danh sách]
    D --> E[Cập nhật từ điển]
    E --> F[Chèn cặp mới theo thứ tự]
    F --> G[In kết quả cập nhật]
```

## Chạy tay kịch bản add

| Lệnh | Kết quả | Bảng sau lệnh |
|---|---|---|
| `add(SL101, 4.6)` | Thành công | `SL101:4.6` |
| `add(SL102, 4.9)` | Thành công | `SL102:4.9, SL101:4.6` |
| `add(SL103, 4.6)` | Thành công | `SL102:4.9, SL101:4.6, SL103:4.6` |
| `add(SL1A4, 4.2)` | Mã sai | Không đổi |
| `add(SL104, 5.3)` | Điểm sai | Không đổi |
| `add(SL101, 4.8)` | Trùng mã | Không đổi |
| `add(SL105, 3.8)` | Thành công | `SL102:4.9, SL101:4.6, SL103:4.6, SL105:3.8` |

## Bộ dữ liệu kiểm thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy |
|---|---|---|
| Thêm `" sl103 "`, 4.2; rồi thêm `SL103`, 4.5 | Mã chuẩn hóa thành `SL103`; lần hai báo trùng | Đúng theo kịch bản/logic đã cài |
| Thêm `SL109`, `SL101`, `SL105`, cùng 4.6 | `SL101, SL105, SL109` | Đúng theo `_before` và chèn ổn định |
| Thêm `SL110` điểm -0.1 và cập nhật shop hiện có thành 5.1 | Cả hai báo điểm sai; bảng không đổi | Đúng theo kiểm tra miền điểm |
| Thêm `SL111` 1.0, `SL112` 4.9; cập nhật `SL111` thành 5.0 | `SL111` đầu bảng, chỉ có một lần | Đúng theo xóa rồi chèn |
| Thêm `SL113` 3.0; cập nhật không tồn tại `SL999` với điểm 7 | Báo điểm sai trước; không đổi bảng | Đúng theo thứ tự kiểm tra |
| `top(0)`, `top(10)`, `rank_of(" sl101 ")` | `[]`; toàn bảng; hạng chuẩn hóa | Đúng theo các phương thức |

`python xep_hang_shop.py` là kịch bản chạy thực tế; các kết quả dự kiến tương ứng được in ra console.

## Độ phức tạp

Với `n` shop, `add` tra trùng trung bình O(1), nhưng dịch danh sách O(n) thời gian và O(1) bộ nhớ phụ. `update` tra mã O(1) trung bình, tìm/xóa/chèn trong danh sách O(n), bộ nhớ phụ O(1). `top(k)` tạo tối đa `min(k,n)` chuỗi: O(min(k,n)) thời gian và bộ nhớ. `rank_of` quét danh sách O(n), bộ nhớ phụ O(1). Từ điển chiếm O(n) bộ nhớ lưu trữ lâu dài.

Xếp lại toàn bộ bằng Insertion sort sau mỗi cập nhật tốn tới O(n²) trong trường hợp xấu; chèn đúng một cặp vào bảng đã xếp tốn O(n). Danh sách Python phải dịch phần tử nên thao tác chèn vẫn tuyến tính dù vị trí đã tìm được.
