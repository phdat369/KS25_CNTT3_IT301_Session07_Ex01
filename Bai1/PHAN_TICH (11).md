# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                                             | Thông báo trong các bẫy                                                                                              |
| ----------- | ----------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| 1           |                         | In ra các thông tin của các thuốc có trong quầy theo số thứ tự | Hiện tại chưa có danh sách thuốc                                                                                   |
| 2           | str                     | Đã thêm thuốc thành công                                           | Mã thuốc đã tồn tại                                                                                                |
| 3           | str                     | In ra thông báo vị trí, còn bao nhiêu hộp trong kho               | Mã thuốc không tồn tại                                                                                              |
| 4           | str,int                 | Bán thuốc thành công                                                 | Mã thuốc không tồn tại<br />Số lượng bán không hợp lệ<br />Số lượng bán vượt quá số thuốc hiện có |
| 5           | int                     | Kết thúc chương trình                                               |                                                                                                                          |

## 2. Luồng chương trình

Người dùng nhập chức năng:

Khi chọn chức năng 1 => nếu danh sách hiện tại đang rỗng thì in ra thông báo là danh sách hiện tại không có thuốc => nếu có thuốc thì in ra danh sách theo số thứ tự gồm các thông tin bao gồm mã thuốc, tên thuốc và số hộp

Khi chọn chức năng 2 => thì yêu cầu người dùng nhập mã thuốc, tên thuốc và số hộp => hệ thống check xem đã có mã thuốc chưa, nếu đã có thì chỉ cần cộng thêm số hộp vào mã thuốc đó, còn nếu chưa có mã thuốc thì thêm mã thuốc đó và cuối danh sách

Khi chọn chức năng 3 => thì yêu cầu người dùng nhập mã thuốc => hệ thống kiểm tra xem mã thuốc có tồn tại không, nếu tồn tại thì hiển thị vị trí, tên, còn bao nhiêu hộp, còn nếu không tìm thấy thì thông báo không tìm thấy mã thuốc này

Khi chọn chức năng 4 => thì yêu cầu người dùng nhập mã thuốc cần bán và số hộp cần bán => hệ thống cần kiểm tra lần lượt mã thuốc và số hộp xem có đủ số lượng mà người dùng yêu cầu ở trên không, nếu mã thuốc không có hoặc số hộp thuốc không đủ thì hiển thị thông báo không thể bán, còn nếu đạt yêu cầu thì trừ số hộp trong kho và thông báo là bán thuốc thành công

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
| ---------- | ---- | -------- | ------ |
| 1          | 1    | 1        | 0      |
| 2          | 2    | 2        | 1      |
| 3          | 3    | 4        | 2      |
| 4          | 4    | 4        | 0      |
| 5          | 5    | 8        | 4      |
| 6          | 6    | 8        | 0      |
| 7          | 7    | 8        | 0      |
| 8          | 8    | 8        | 0      |
| 9          | 9    | 16       | 8      |

Tổng số lần chép khi thêm n thuốc:

## 4. Tìm theo mã và Big-O

| Thao tác               | Big-O | Lý do                                                            |
| ----------------------- | ----- | ----------------------------------------------------------------- |
| thêm thuốc vào cuối | O(1)  | Vì chỉ thêm vào cuối, không liên quan đến cả danh sách |
| tìm kiếm theo mã     | O(n)  | Vì phải duyệt cả danh sách                                   |
