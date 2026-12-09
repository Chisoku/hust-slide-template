# Template slide HUST (HTML và LaTeX Beamer)

Template slide theo màu nhận diện Đại học Bách khoa Hà Nội (đỏ `#CE1628`, vàng `#F3C108`), khổ 16:9, dùng cho báo cáo môn học, đề xuất đề tài, bảo vệ luận văn. Có hai bản:

- **`html/`**: viết slide bằng HTML/CSS, xuất PDF bằng Chrome. Hợp với người quen web, muốn vẽ sơ đồ bằng SVG hoặc sinh slide bằng script.
- **`beamer/`**: theme LaTeX Beamer, biên dịch bằng XeLaTeX, chạy được trên Overleaf.

> Template không chính thức, không do nhà trường phát hành.

| Bìa | Thẻ | Sơ đồ cây |
|---|---|---|
| ![Bìa](preview/html-1.png) | ![Thẻ](preview/html-5.png) | ![Sơ đồ cây](preview/html-9.png) |
| **Chữ và ô nhấn** | **Luồng xử lý** | **Bảng kết quả** |
| ![Chữ](preview/html-4.png) | ![Pipeline](preview/html-7.png) | ![Bảng](preview/html-8.png) |

## Bản HTML

Cần Python 3 và Chrome hoặc Edge. Không cần cài thư viện nào.

```bash
cd html
python build.py            # tạo deck.html và deck.pdf
python build.py --no-pdf   # chỉ tạo deck.html để xem trên trình duyệt
```

Ba file cần sửa:

| File | Sửa gì |
|---|---|
| `build.py` | `TITLE`, `FOOT_LEFT` (ô đỏ ở footer: tên, MSSV), `FOOT_CENTER` (ô xám: trường, đề tài) |
| `slides.html` | Nội dung. Mỗi `<section>` là một slide 1920×1080 px |
| `img/` | Đặt ảnh dùng trong slide |

`build.py` tự gắn footer và số trang cho mọi slide, trừ slide có `class="cover"`. Không tìm thấy trình duyệt thì đặt biến môi trường `CHROME` trỏ tới file chạy của Chrome. Font Source Sans 3 tải từ Google Fonts, nên lúc build cần mạng.

### Các kiểu slide có sẵn

`slides.html` có 11 slide mẫu. Chép slide cần dùng, xoá slide không dùng.

| Kiểu | Lớp CSS |
|---|---|
| Bìa, cảm ơn | `section.cover` (`.tblock`, `.kind`, `h1`, `.en`, `.who`, `.info`, `.motto`) |
| Chuyển phần (nền đỏ) | `section.maroon` (`.part`, `h1`, `.rule.light`, `.sub`) |
| Tiêu đề slide | `.band > h2` |
| Chữ | `.lead`, `.body`, `.small`, `.figcap`, ô nhấn `.callout` |
| Danh sách đánh số | `.olist > .orow > .dot + .otext` |
| Thẻ | `.cards` / `.grid2` / `.grid3` > `.card` (`.hl` để nhấn, `.num` cho số lớn, `.tag`) |
| Hình + chữ | `.split` > `img.fig` + `.col` |
| Luồng xử lý | `.pipe > .pbox` nối bằng `.parrow` (`.pbox.last` cho ô cuối) |
| Bảng | `table`, hàng nhấn `tr.hl`, bảng nhiều chữ `table.sm` |
| Dòng thời gian | `.tl > .trow > .twhen + .twhat` |
| Sơ đồ | `<svg>` trực tiếp trong slide, đơn vị là px của slide |

`<aside>` trong mỗi slide là lời nói của người trình bày, không hiện khi in.

## Bản Beamer

| Bìa | Thành phần vẽ sẵn |
|---|---|
| ![Bìa Beamer](preview/beamer-1.png) | ![Thành phần](preview/beamer-3.png) |

```bash
cd beamer
xelatex main.tex && xelatex main.tex
```

Trên Overleaf: tải cả thư mục `beamer/` lên, chọn Menu → Compiler → XeLaTeX. Thông tin chung (tên đề tài, footer) sửa ở đầu `main.tex`, mục "SỬA Ở ĐÂY". `main.pdf` là bản biên dịch mẫu.

## Giấy phép

- Mã nguồn bản HTML: [MIT](LICENSE).
- Logo trường (`hust_logo*.png`) thuộc về Đại học Bách khoa Hà Nội, không nằm trong giấy phép MIT.
- Ảnh nền bìa `hust_bg.png` và thiết kế trang bìa bản Beamer dựa trên *Beamer Theme HUST* của Nguyễn Đức Hùng (Overleaf), giấy phép [LPPL 1.3c](https://www.latex-project.org/lppl/lppl-1-3c/). Thư mục `beamer/` giữ giấy phép này.

---

**English.** Unofficial 16:9 slide template in Hanoi University of Science and Technology (HUST) colors, in two versions: HTML/CSS (build a PDF with `python html/build.py`, needs Chrome or Edge) and LaTeX Beamer (XeLaTeX, works on Overleaf). HTML code is MIT. The HUST logos belong to the university. The cover background and Beamer title page are based on *Beamer Theme HUST* by Nguyễn Đức Hùng (LPPL 1.3c).
