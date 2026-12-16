#!/usr/bin/env python3
"""Xuất bộ hồ sơ sẵn in PDF từ các file chính sách đã điền.

Chỉ dùng thư viện chuẩn của Python 3.
Cách dùng: python3 xuat-ho-so.py thu-muc-chinh-sach thu-muc-ho-so
File đầu vào là các file .md đặt tên như trong templates/ (01-... đến 09-...).
Kết quả: 00-bang-thong-tin-ke-khai.html và các file HTML đánh số đúng thứ tự,
mở bằng trình duyệt rồi in thành PDF để ký, đóng dấu, nộp.
"""
import html
import pathlib
import re
import shutil
import subprocess
import sys

ORDER = [
    "01-chinh-sach-bao-mat.md",
    "02-giai-quyet-khieu-nai.md",
    "03-chinh-sach-gia.md",
    "04-phuong-thuc-thanh-toan.md",
    "05-dieu-kien-cung-cap-dich-vu.md",
    "06-chinh-sach-doi-tra.md",
    "07-chinh-sach-van-chuyen.md",
    "08-dieu-khoan-giao-dich.md",
    "09-quy-che-livestream.md",
]

CSS = "body{font-family:'Times New Roman',serif;font-size:13pt;line-height:1.5;margin:2.5cm 2cm}h1{font-size:16pt;text-align:center}h2{font-size:13pt}.quoc-hieu{text-align:center;font-weight:bold}.ky{margin-top:3cm;text-align:right}table{border-collapse:collapse;width:100%}td{border:1px solid #333;padding:8px}"

def md_to_html(text):
    out = []
    for line in text.splitlines():
        line = line.rstrip()
        if line.startswith("# "):
            out.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.strip():
            bold = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(line))
            out.append(f"<p>{bold}</p>")
    return "\n".join(out)

def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style></head>
<body>
<p class="quoc-hieu">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM<br>Độc lập - Tự do - Hạnh phúc</p>
{body}
<p class="ky">Ngày ..... tháng ..... năm .....<br><strong>ĐẠI DIỆN PHÁP LUẬT</strong><br>(Ký, ghi rõ họ tên, đóng dấu)</p>
</body></html>
"""

def main():
    if len(sys.argv) != 3:
        print("Cách dùng: python3 xuat-ho-so.py thu-muc-chinh-sach thu-muc-ho-so")
        return 2
    src = pathlib.Path(sys.argv[1])
    dst = pathlib.Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    rows = [
        ("Tên pháp nhân", "{{ten_phap_nhan}}"),
        ("Mã số thuế", "{{ma_so_thue}}"),
        ("Ngày cấp đăng ký", "{{ngay_cap}}"),
        ("Nơi cấp", "{{noi_cap}}"),
        ("Địa chỉ", "{{dia_chi}}"),
        ("Người đại diện", "{{nguoi_dai_dien}}"),
        ("Điện thoại", "{{dien_thoai}}"),
        ("Email", "{{email}}"),
        ("Website", "{{website}}"),
        ("Loại hàng hóa, dịch vụ", "{{loai_hang_hoa_dich_vu}}"),
    ]
    table = "<h1>BẢNG THÔNG TIN KÊ KHAI</h1><table>" + "".join(
        f"<tr><td>{html.escape(k)}</td><td>{html.escape(v)}</td></tr>" for k, v in rows
    ) + "</table>"
    (dst / "00-bang-thong-tin-ke-khai.html").write_text(page("Bảng thông tin kê khai", table), encoding="utf-8")
    made = ["00-bang-thong-tin-ke-khai.html"]
    missing = []
    for name in ORDER:
        f = src / name
        if not f.exists():
            missing.append(name)
            continue
        title = name[3:-3].replace("-", " ")
        out_name = name[:-3] + ".html"
        (dst / out_name).write_text(page(title, md_to_html(f.read_text(encoding="utf-8"))), encoding="utf-8")
        made.append(out_name)
    print("Đã xuất:", ", ".join(made))
    if missing:
        print("Thiếu file đầu vào:", ", ".join(missing))
    # Xuất PDF thật nếu máy có LibreOffice; không có thì giữ HTML sẵn in PDF.
    soffice = shutil.which("libreoffice") or shutil.which("soffice")
    if soffice:
        html_files = [str(dst / name) for name in made]
        r = subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(dst)] + html_files,
                           capture_output=True, text=True, timeout=300)
        pdfs = sorted(f.name for f in dst.glob("*.pdf"))
        if pdfs:
            print("Đã xuất PDF thật:", ", ".join(pdfs))
        else:
            print("Chưa xuất được PDF tự động; mở từng file HTML bằng trình duyệt, in thành PDF.")
            print(r.stderr.strip()[:500])
    else:
        print("Máy chưa có LibreOffice nên giữ HTML sẵn in PDF: mở từng file bằng trình duyệt, in thành PDF.")
    print("Ký, đóng dấu trước khi nộp.")
    return 0 if not missing else 1

if __name__ == "__main__":
    raise SystemExit(main())
