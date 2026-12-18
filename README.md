![Chuẩn Bộ Công Thương cho website Việt Nam — bản cơ bản miễn phí](assets/cover.svg)

![License](https://img.shields.io/badge/license-CC%20BY%204.0-blue) ![GitHub stars](https://img.shields.io/github/stars/letrungdung224/bo-cong-thuong-website?style=flat) ![Author](https://img.shields.io/badge/author-L%C3%AA%20Trung%20D%C5%A9ng-teal)

[EnterFun — www.enterfun.app](https://www.enterfun.app) · [GitHub @letrungdung224](https://github.com/letrungdung224) · [Bản nâng cao trên Agensi / Enhanced edition on Agensi](https://www.agensi.io/skills/vietnam-moit-website-compliance-enhanced-edition) · [Báo lỗi / Report a bug](https://github.com/letrungdung224/bo-cong-thuong-website/issues/new/choose) · [Đóng góp / Contributing](CONTRIBUTING.md)

# Chuẩn Bộ Công Thương cho website — bo-cong-thuong-website


![7 bước chuẩn bị hồ sơ / 7 steps](assets/demo.svg)

Bộ quy trình, mẫu chính sách và mã kiểm tra giúp một website bán hàng hoặc dịch vụ ở Việt Nam chuẩn bị hồ sơ thông báo hoặc đăng ký thương mại điện tử với Bộ Công Thương qua cổng online.gov.vn.

Tác giả: **Lê Trung Dũng** (GitHub: letrungdung224), viết cùng Muse.

> Đây là công cụ hỗ trợ soạn thảo, không phải tư vấn pháp lý. Người nộp phải đọc lại toàn bộ nội dung, đối chiếu quy định và giao diện cổng chính thức tại thời điểm nộp, và tự chịu trách nhiệm khi ký, đóng dấu, gửi hồ sơ. Không gắn biểu tượng “Đã thông báo Bộ Công Thương” khi chưa được duyệt và chưa có xác thực trên online.gov.vn.

## Trong kho có gì
- `SKILL.md` — quy trình 7 bước cho trợ lý AI đọc và làm theo.
- `templates/` — 8 mẫu chính sách tiếng Việt tự viết, có chỗ trống dạng `{{...}}` để điền, cộng quy chế phát trực tiếp bán hàng, biến thể sản phẩm số/dịch vụ/khóa học, mẫu chân trang HTML, mẫu nội dung dán vào cổng.
- `references/` — phân loại thủ tục, đọc giấy đăng ký kinh doanh, triển khai và xác minh web thật, hướng dẫn nộp và mốc thời hạn, câu hỏi thường gặp song ngữ, lỗi thường gặp khiến hồ sơ bị trả, duy trì sau duyệt, thuật ngữ Anh–Việt.
- `scripts/kiem-tra-website.py` — mã Python 3 (chỉ dùng thư viện chuẩn, tức phần có sẵn trong Python) kiểm tra 8 trang chính sách và chân trang trên một địa chỉ web thật, báo đạt/thiếu.
- `scripts/xuat-ho-so.py` — mã Python 3 chỉ dùng thư viện chuẩn, xuất bảng thông tin kê khai và các file HTML sẵn in thành PDF đúng thứ tự hồ sơ.


## Bảng chức năng
| Chức năng | Có trong bộ này |
|---|---|
| Rà soát web thiếu trang chính sách, chân trang, ô đồng ý điều khoản | Có — `scripts/kiem-tra-website.py` và bước 3, 4 trong `SKILL.md` |
| Phân loại Miễn trừ / Thông báo / Đăng ký | Có — `references/phan-loai-thu-tuc.md` |
| Đọc giấy đăng ký kinh doanh lấy thông tin pháp nhân | Có — `references/doc-giay-dang-ky-kinh-doanh.md` |
| 8 trang chính sách, biến thể sản phẩm số, dịch vụ, khóa học | Có — `templates/01-...` đến `08-...` và `templates/bien-the-san-pham-so-dich-vu-khoa-hoc.md` |
| Quy chế phát trực tiếp bán hàng | Có — `templates/09-quy-che-livestream.md` |
| Chuẩn hóa chân trang mọi trang kể cả trang tĩnh, ô đồng ý điều khoản | Có — `templates/chan-trang.html` |
| Triển khai và xác minh web thật, bộ nhớ đệm | Có — `references/trien-khai-va-xac-minh.md` |
| Xuất hồ sơ đúng thứ tự, quốc hiệu, ô ký đóng dấu, PDF thật khi máy có LibreOffice | Có — `scripts/xuat-ho-so.py` |
| Nội dung dán sẵn vào các ô trên cổng | Có — `templates/noi-dung-dan-vao-cong.md` |
| Hướng dẫn nộp từng bước và mốc thời hạn | Có — `references/huong-dan-nop-va-thoi-han.md` |

## Cách dùng với trợ lý AI
1. Chép thư mục này vào nơi trợ lý AI của bạn đọc kỹ năng (skill — bộ hướng dẫn cho trợ lý AI), hoặc mở `SKILL.md` và yêu cầu trợ lý làm theo.
2. Đưa cho trợ lý giấy đăng ký kinh doanh hoặc đăng ký hộ kinh doanh của bạn để lấy đúng thông tin pháp nhân. Không đưa giấy tờ này lên kho mã công khai.
3. Yêu cầu trợ lý: phân loại diện thủ tục, điền 8 mẫu trong `templates/`, đưa 8 trang lên web, chuẩn hóa chân trang, thêm ô đồng ý điều khoản ở trang thanh toán.
4. Chạy kiểm tra web thật, xuất hồ sơ, đọc lại, ký đóng dấu, rồi nộp trên online.gov.vn.

## Chạy mã bằng tay
Kiểm tra một trang web thật:

```bash
python3 scripts/kiem-tra-website.py https://ten-mien-cua-ban.vn
```

Xuất hồ sơ từ các file chính sách đã điền (đặt trong một thư mục, tên file như trong `templates/`):

```bash
python3 scripts/xuat-ho-so.py thu-muc-chinh-sach ho-so
```

Kết quả là thư mục `ho-so/` gồm bảng thông tin kê khai và các file HTML đánh số đúng thứ tự; mở từng file bằng trình duyệt rồi in thành PDF. Thư mục hồ sơ đã được chặn trong `.gitignore` (file liệt kê những thứ không đưa lên kho mã) để tránh lộ giấy tờ.

## Bảy bước tóm tắt
1. Phân loại: miễn trừ, thông báo, hay đăng ký; xác định loại sản phẩm.
2. Thu thập thông tin pháp nhân từ giấy đăng ký.
3. Tạo 8 trang chính sách khớp vận hành thật.
4. Chuẩn hóa chân trang và ô đồng ý điều khoản khi thanh toán.
5. Đưa lên web và kiểm tra trên địa chỉ thật.
6. Xuất bộ hồ sơ đúng thứ tự, sẵn ký đóng dấu.
7. Nộp trên online.gov.vn, theo dõi phản hồi, được duyệt mới gắn biểu tượng.

## Giấy phép và ghi nguồn
Giấy phép CC BY 4.0: tự do dùng, sửa, chia sẻ kể cả thương mại, chỉ cần ghi nguồn “bo-cong-thuong-website by Lê Trung Dũng”. Xem file `LICENSE`.

Ý tưởng đóng gói bộ quy trình dạng kỹ năng cho trợ lý AI được tham khảo từ kho công khai [phannho1232/bct-compliance](https://github.com/phannho1232/bct-compliance) của Phan Đức Nho (CC BY 4.0). Toàn bộ mẫu chữ và mã trong kho này do tác giả tự viết nguyên bản, không sao chép mã hay mẫu của kho đó.

---

# Vietnam Ministry of Industry and Trade website compliance — bo-cong-thuong-website

A workflow, policy templates, and checker scripts that help a Vietnamese e-commerce or service website prepare its notification or registration filing with Vietnam's Ministry of Industry and Trade through the official portal online.gov.vn.

Author: **Lê Trung Dũng** (GitHub: letrungdung224), written with Muse.

> This is drafting support, not legal advice. The filer must review everything, check the current rules and the official portal at filing time, and take responsibility when signing, stamping, and submitting. Never display the “Đã thông báo Bộ Công Thương” badge before approval and verification on online.gov.vn.

## What's inside
- `SKILL.md` — a 7-step workflow for an AI assistant to follow (in Vietnamese).
- `templates/` — 8 original Vietnamese policy templates with `{{...}}` placeholders, plus a livestream-selling rules template.
- `references/` — filing classification, reading a business registration, live-site verification, filing steps and deadlines, a bilingual FAQ, common rejection reasons, post-approval maintenance, and English–Vietnamese terminology.
- `CHANGELOG.md` — what changed in each public update.
- `scripts/kiem-tra-website.py` — a Python 3 standard-library-only checker for the 8 policy pages and footer on a live website.
- `scripts/xuat-ho-so.py` — a Python 3 standard-library-only exporter that turns filled policy files into a numbered, print-ready HTML dossier with a declaration sheet.

## How to use with an AI assistant
1. Copy this folder where your AI assistant reads skills, or open `SKILL.md` and ask the assistant to follow it.
2. Give the assistant your business registration to extract exact legal-entity details. Never publish those documents in a public repository.
3. Ask the assistant to classify the filing type, fill the 8 templates, publish the 8 pages, standardize the footer, and add the terms-consent checkbox at checkout.
4. Run the live-site check, export the dossier, review it, sign and stamp, then file on online.gov.vn.

## Run the scripts manually
```bash
python3 scripts/kiem-tra-website.py https://your-domain.vn
python3 scripts/xuat-ho-so.py policy-folder ho-so
```

## License and attribution
CC BY 4.0: free to use, modify, and share, including commercially, with attribution “bo-cong-thuong-website by Lê Trung Dũng”. See `LICENSE`.

The idea of packaging this workflow as an AI-agent skill was inspired by the public repository [phannho1232/bct-compliance](https://github.com/phannho1232/bct-compliance) by Phan Đức Nho (CC BY 4.0). All templates and code in this repository are original work by the author; no code or templates were copied from that repository.

## Bản nâng cao / Enhanced edition

Kho này là **bản cơ bản miễn phí** (CC BY 4.0). **Bản nâng cao** — dành cho người muốn bộ đầy đủ hơn để dùng ngay cho công việc — được bán trên Agensi với giá **19 USD**:

👉 **[Vietnam MoIT Website Compliance — Enhanced Edition trên Agensi](https://www.agensi.io/skills/vietnam-moit-website-compliance-enhanced-edition)**

This repository is the **free basic edition** (CC BY 4.0). The **enhanced edition**, for people who want the fuller package ready for client work, is sold on Agensi for **19 USD** at the link above. The enhanced edition is not published in this repository.

---

## Dự án khác của Lê Trung Dũng / More by Lê Trung Dũng

- [AI Engineering 30 Days](https://github.com/letrungdung224/ai-engineering-30-days) — lộ trình 30 ngày, 20 giai đoạn, 523 bài khung về AI Agent, MCP, kiểm định và triển khai. / A 30-day roadmap, 20 phases, 523 lesson outlines on AI agents, MCP, evaluation and deployment.
- [Chuẩn Bộ Công Thương cho website](https://github.com/letrungdung224/bo-cong-thuong-website) — quy trình, 8 mẫu chính sách và mã kiểm tra hồ sơ online.gov.vn (bản cơ bản miễn phí). / Workflow, 8 policy templates and checker scripts for online.gov.vn filings (free basic edition).
- [EasySend](https://github.com/letrungdung224/easysend) — gửi chữ, ảnh, file giữa máy tính và điện thoại qua mã QR. / Send text, images and files between computer and phone via QR.
- [VietQR Generator](https://github.com/letrungdung224/vietqr-generator) · [Bỏ dấu tiếng Việt & tạo slug](https://github.com/letrungdung224/bo-dau-tieng-viet) · [Đọc số thành chữ](https://github.com/letrungdung224/doc-so-thanh-chu)
- Công cụ dùng ngay trên trình duyệt / Browser tools you can use right away: [EnterFun — www.enterfun.app](https://www.enterfun.app)
- GitHub: [@letrungdung224](https://github.com/letrungdung224)
