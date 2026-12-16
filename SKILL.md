---
name: bo-cong-thuong-website
description: Chuẩn bị website bán hàng/dịch vụ theo yêu cầu thông báo hoặc đăng ký thương mại điện tử với Bộ Công Thương Việt Nam qua cổng online.gov.vn. Dùng khi một trang bắt đầu bán hàng, thu tiền, thanh toán trực tuyến hoặc phát trực tiếp bán hàng; khi rà soát trang chính sách, chân trang pháp nhân, ô đồng ý điều khoản; hoặc khi soạn bộ hồ sơ để nộp. Đối chiếu quy định và giao diện cổng chính thức tại thời điểm nộp, vì văn bản và cổng có thể thay đổi.
---

# Chuẩn Bộ Công Thương cho website

Bộ quy trình do Lê Trung Dũng và Muse tự viết, tham khảo ý tưởng từ kho công khai phannho1232/bct-compliance (giấy phép CC BY 4.0). Mọi mẫu chữ và mã trong kho này đều tự viết nguyên bản.

## Nguyên tắc cứng
- Đây là hỗ trợ soạn thảo, không phải tư vấn pháp lý. Người nộp đọc lại và chịu trách nhiệm trước khi ký, đóng dấu, nộp.
- Không gắn biểu tượng “Đã thông báo Bộ Công Thương” khi chưa có xác thực trên online.gov.vn.
- Không bịa thông tin pháp nhân. Thiếu thì ghi [CẦN ĐIỀN] và hỏi chủ trang.
- Không đưa giấy đăng ký kinh doanh, căn cước, hồ sơ nộp lên kho mã công khai.

Đọc thêm khi cần: `references/phan-loai-thu-tuc.md`, `references/doc-giay-dang-ky-kinh-doanh.md`, `references/trien-khai-va-xac-minh.md`, `references/huong-dan-nop-va-thoi-han.md`.

## Bước 1 — Phân loại
Xác định trang thuộc diện nào theo quy định hiện hành tại thời điểm làm (đối chiếu online.gov.vn và văn bản mới nhất):
- Miễn trừ: không bán hàng, không thu tiền, chỉ giới thiệu.
- Thông báo: website bán hàng của chính mình.
- Đăng ký: sàn giao dịch, trung gian, có người bán thứ ba.
Ghi rõ loại sản phẩm: hàng vật lý, sản phẩm số, dịch vụ, khóa học, hay hỗn hợp.

## Bước 2 — Thông tin pháp nhân
Thu thập từ giấy đăng ký kinh doanh hoặc đăng ký hộ kinh doanh: tên đúng, mã số thuế, ngày cấp lần đầu, lần thay đổi gần nhất, nơi cấp, địa chỉ đúng từng dấu, người đại diện và chức danh, điện thoại, email. Hỏi thêm: hotline hỗ trợ, giờ làm việc, phương thức thanh toán, giá đã gồm thuế giá trị gia tăng chưa, thời hạn đổi trả và hoàn tiền.

## Bước 3 — Tám trang chính sách
Tạo và kiểm tra mở được cả 8 trang, dùng mẫu trong thư mục templates/ rồi điền đúng cách trang đang vận hành thật:
1. Chính sách bảo mật thông tin — /chinh-sach-bao-mat/
2. Giải quyết khiếu nại — /giai-quyet-khieu-nai/
3. Chính sách giá — /chinh-sach-gia/
4. Phương thức thanh toán — /phuong-thuc-thanh-toan/
5. Điều kiện và hạn chế cung cấp dịch vụ — /dieu-kien-cung-cap-dich-vu/
6. Cung cấp dịch vụ, đổi trả, chấm dứt và hoàn tiền — /chinh-sach-doi-tra/
7. Vận chuyển và giao nhận — /chinh-sach-van-chuyen/
8. Điều khoản giao dịch chung — /dieu-khoan-giao-dich/
Có phát trực tiếp bán hàng thì thêm /quy-che-livestream/. Giá lấy giá thật trên trang. Không hứa điều trang không làm được.

## Bước 4 — Chân trang và thanh toán
Chân trang mọi trang, kể cả trang tĩnh: tên pháp nhân, mã số thuế, ngày cấp, nơi cấp, người đại diện, địa chỉ, hotline, email, liên kết 8 trang chính sách.
Trang thanh toán: ô bắt buộc đồng ý điều khoản giao dịch, bảo mật, đổi trả trước nút đặt hàng hoặc thanh toán; liên kết mở tab mới.

## Bước 5 — Đưa lên và kiểm tra web thật
Triển khai theo cách dự án đang dùng, có sao lưu. Sau khi lên, chạy scripts/kiem-tra-website.py trên địa chỉ thật, kiểm tra thêm trên điện thoại và máy tính. Chỉ báo xong khi kiểm tra trên web thật đạt.

## Bước 6 — Bộ hồ sơ nộp
Điền các mẫu chính sách, rồi chạy scripts/xuat-ho-so.py để xuất bảng thông tin kê khai và 8 file sẵn in PDF đúng thứ tự, có quốc hiệu và ô ký đóng dấu. Soạn sẵn nội dung dán vào các ô văn bản trên cổng. Chuẩn bị kèm giấy đăng ký kinh doanh và giấy tờ tên miền. Hồ sơ lưu riêng, không công khai.

## Bước 7 — Nộp và theo dõi
Nộp trên online.gov.vn theo hướng dẫn của cổng; việc ký, đóng dấu và bấm gửi là của chủ trang. Ghi lại ngày nộp, mã hồ sơ, hạn bổ sung nếu bị yêu cầu. Được duyệt mới gắn mã biểu tượng vào chân trang và kiểm tra lại web thật. Có thay đổi thông tin pháp nhân, tên miền, loại hàng thì báo thay đổi theo hạn quy định hiện hành.

## Báo cáo
Mỗi lần làm, báo ngắn: diện thủ tục, 8 trang đã lên và kiểm tra chưa, hồ sơ gồm file gì, mục nào còn [CẦN ĐIỀN], việc nào cần chủ trang quyết hoặc ký.
