#!/usr/bin/env python3
"""Kiểm tra 8 trang chính sách và chân trang trên một website thật.

Chỉ dùng thư viện chuẩn của Python 3.
Cách dùng: python3 kiem-tra-website.py https://ten-mien.vn
"""
import re
import sys
import http.client
import urllib.error
import urllib.request

PAGES = [
    ("Chính sách bảo mật", "/chinh-sach-bao-mat/"),
    ("Giải quyết khiếu nại", "/giai-quyet-khieu-nai/"),
    ("Chính sách giá", "/chinh-sach-gia/"),
    ("Phương thức thanh toán", "/phuong-thuc-thanh-toan/"),
    ("Điều kiện cung cấp dịch vụ", "/dieu-kien-cung-cap-dich-vu/"),
    ("Đổi trả và hoàn tiền", "/chinh-sach-doi-tra/"),
    ("Vận chuyển và giao nhận", "/chinh-sach-van-chuyen/"),
    ("Điều khoản giao dịch", "/dieu-khoan-giao-dich/"),
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; bo-cong-thuong-website-checker/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            try:
                body = resp.read()
            except http.client.IncompleteRead as e:
                body = e.partial or b""
            return resp.status, body.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return 0, str(e)

def main():
    if len(sys.argv) != 2:
        print("Cách dùng: python3 kiem-tra-website.py https://ten-mien.vn")
        return 2
    base = sys.argv[1].rstrip("/")
    if not base.startswith(("http://", "https://")):
        base = "https://" + base
    ok = True
    print(f"Kiểm tra {base}")
    status, home = fetch(base + "/")
    print(f"[{'ĐẠT' if status == 200 else 'THIẾU'}] Trang chủ: mã {status}")
    ok = ok and status == 200
    for name, path in PAGES:
        status, _ = fetch(base + path)
        good = status == 200
        ok = ok and good
        print(f"[{'ĐẠT' if good else 'THIẾU'}] {name}: {path} (mã {status})")
    text = re.sub(r"<[^>]+>", " ", home)
    checks = [
        ("mã số thuế trong chân trang", bool(re.search(r"mã số thuế|mst", text, re.I))),
        ("email liên hệ", bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text))),
        ("số điện thoại liên hệ", bool(re.search(r"(0\d[\s.]?){9,11}", text))),
        ("liên kết trang chính sách", home.count("chinh-sach") >= 2 or home.count("dieu-khoan") >= 1),
    ]
    for name, good in checks:
        ok = ok and good
        print(f"[{'ĐẠT' if good else 'THIẾU'}] Chân trang: {name}")
    print("KẾT LUẬN:", "ĐẠT các mục kiểm tra tự động" if ok else "CHƯA ĐẠT, còn mục THIẾU ở trên")
    print("Lưu ý: kiểm tra tự động không thay việc đọc nội dung và đối chiếu quy định hiện hành.")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
