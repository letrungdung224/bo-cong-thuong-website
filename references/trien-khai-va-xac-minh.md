# Triển khai và xác minh trên web thật

1. Sao lưu bản đang chạy trước khi sửa.
2. Đưa 8 trang chính sách lên đúng địa chỉ đã thống nhất, kiểm tra từng trang mở được, không lỗi 404 (không tìm thấy trang) hay 403 (bị chặn quyền truy cập).
3. Chuẩn hóa chân trang ở mọi trang, kể cả trang tĩnh viết tay, trang giới thiệu, trang bài viết. Dùng mẫu `templates/chan-trang.html`.
4. Trang thanh toán có ô bắt buộc đồng ý điều khoản giao dịch, bảo mật, đổi trả trước nút đặt hàng.
5. Xóa bộ nhớ đệm (cache — bản sao trang cũ lưu tạm để tải nhanh) ở máy chủ và mạng phân phối nội dung nếu trang cũ còn hiện; đổi số phiên bản ở địa chỉ file giao diện đã sửa.
6. Chạy `scripts/kiem-tra-website.py https://ten-mien` và kiểm tra tay trên điện thoại, máy tính.
7. Trang bị hệ thống chống robot chặn trình duyệt tự động thì không vượt chặn; nhờ chủ trang kiểm tra tay và chụp màn hình.
8. Chỉ báo hoàn thành khi kiểm tra trên địa chỉ thật đạt.
