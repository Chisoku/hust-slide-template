# Template slide HUST (HTML và LaTeX Beamer)

Template slide theo màu nhận diện Đại học Bách khoa Hà Nội (đỏ `#CE1628`, vàng `#F3C108`), khổ 16:9, dùng cho báo cáo môn học, đề xuất đề tài, bảo vệ luận văn. Có hai bản:

- **`html/`**: viết slide bằng HTML/CSS, xuất PDF bằng Chrome. Hợp với người quen web, muốn vẽ sơ đồ bằng SVG hoặc sinh slide bằng script.
- **`beamer/`**: theme LaTeX Beamer, biên dịch bằng XeLaTeX, chạy được trên Overleaf.

> Template không chính thức, không do nhà trường phát hành.

| Bìa | Thẻ | Sơ đồ cây |
|---|---|---|
| ![Bìa](preview/html-cover.png) | ![Thẻ](preview/html-cards.png) | ![Sơ đồ cây](preview/html-tree.png) |
| **Khối định nghĩa, lưu ý, ví dụ** | **Công thức** | **Biểu đồ cột** |
| ![Khối](preview/html-blocks.png) | ![Công thức](preview/html-formula.png) | ![Biểu đồ cột](preview/html-bars.png) |
| **So sánh ưu, nhược** | **Mã nguồn** | **Bảng kết quả** |
| ![So sánh](preview/html-compare.png) | ![Mã nguồn](preview/html-code.png) | ![Bảng](preview/html-table.png) |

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

`build.py` tự gắn footer và số trang cho mọi slide, trừ slide có `class="cover"`. Không tìm thấy trình duyệt thì đặt biến môi trường `CHROME` trỏ tới file chạy của Chrome. Font là Latin Modern Sans (font mặc định của LaTeX Beamer), đóng kèm trong `html/fonts/`, nên build không cần mạng. Riêng slide có công thức thì `build.py` nạp thêm KaTeX từ CDN, lúc đó cần mạng.

### Các kiểu slide có sẵn

`slides.html` có 19 slide mẫu. Chép slide cần dùng, xoá slide không dùng.

| Kiểu | Lớp CSS |
|---|---|
| Bìa, cảm ơn | `section.cover` (`.tblock`, `.kind`, `h1`, `.en`, `.who`, `.info`, `.motto`) |
| Chuyển phần (nền đỏ) | `section.maroon` (`.part`, `h1`, `.rule.light`, `.sub`) |
| Tiêu đề slide | `.band > h2` |
| Chữ | `.lead`, `.body`, `.small`, `.figcap`, ô nhấn `.callout` |
| Gạch đầu dòng | `ul.bullets` (lồng `ul` cho ý con) |
| Nhãn trong dòng | `span.chip` (`.gray`, `.gold`, `.ghost`) |
| Khối kiểu Beamer | `.block` (định nghĩa), `.block.alert` (lưu ý), `.block.example` (ví dụ), mỗi khối gồm `.bh` + `.bb` |
| So sánh ưu, nhược | `.grid2` > `.card` với `ul.ok` (✓) và `ul.no` (✗) |
| Công thức | `$$...$$` trong `div.formula`, `\(...\)` trong dòng (cú pháp LaTeX, render bằng KaTeX) |
| Mã nguồn | `pre.code`, tô màu bằng `span.k` (từ khoá), `.s` (chuỗi, số), `.c` (chú thích); trong dòng dùng `<code>` |
| Biểu đồ cột | `.bars > .bar` (`.bl` nhãn, `.bt > .bf` cột với `style="width:..%"`, `.bv` giá trị; `.bar.hl` để nhấn) |
| Trích dẫn | `.quote > .qt + .qs` |
| Tài liệu tham khảo | `ol.refs` |
| Danh sách đánh số | `.olist > .orow > .dot + .otext` |
| Thẻ | `.cards` / `.grid2` / `.grid3` > `.card` (`.hl` để nhấn: nền hồng nhạt, viền đỏ, chữ tối; `.num` cho số lớn; `.tag`) |
| Hình + chữ | `.split` > `img.fig` + `.col` |
| Luồng xử lý | `.pipe > .pbox`: các khối hình mũi tên (chevron) nối đuôi nhau; `.pbox.last` cho bước cuối, nền hồng nhạt |
| Bảng | `table` kiểu booktabs (3 đường kẻ, sọc xám nhạt); `table.num` căn giữa cột số; hàng nhấn `tr.hl` (chữ đỏ, vạch đỏ bên trái); bảng nhiều chữ `table.sm` |
| Dòng thời gian | `.tl > .trow > .twhen + .twhat` |
| Sơ đồ | `<svg>` trực tiếp trong slide, đơn vị là px của slide. Slide mẫu "Sơ đồ cây": gốc → 4 nhánh nối vuông góc, nhánh được chọn có nhãn ĐƯỢC CHỌN và đường đi tô đỏ xuống ô kết quả |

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

---

**English.** Unofficial 16:9 slide template in Hanoi University of Science and Technology (HUST) colors, in two versions: HTML/CSS (build a PDF with `python html/build.py`, needs Chrome or Edge) and LaTeX Beamer (XeLaTeX, works on Overleaf). HTML code is MIT. The HUST logos belong to the university. The cover background and Beamer title page are based on *Beamer Theme HUST* by Nguyễn Đức Hùng (LPPL 1.3c).
