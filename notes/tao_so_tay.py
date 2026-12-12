"""Tạo sổ tay từ PDF đã biên dịch và lời dẫn. Chạy bằng Python có PyMuPDF."""
import csv
import html
import re
from pathlib import Path

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "notes"
DEST = ROOT / "So_tay_trinh_bay_60_phut.pdf"
CSS = """
body {font-family: sans-serif; color: #173754; font-size: 13pt; line-height: 1.37;}
h2 {font-size: 11pt; color: #006c70; margin: 4pt 0 4pt;}
p {margin: 0 0 12pt;}
.small {font-size: 9.5pt; color: #52687a;}
"""


def clock(seconds):
    return f"{seconds // 60:02}:{seconds % 60:02}"


def chapters(page):
    for stop, name in [(2, "Mở đầu"), (10, "Đồ thị nhân tử"), (15, "Mạng Markov"),
                       (21, "Ứng dụng"), (27, "Lấy mẫu Gibbs"), (35, "Độc lập có điều kiện"),
                       (47, "Giá trị con người"), (49, "Tổng kết và thảo luận")]:
        if page <= stop:
            return name
    raise ValueError(f"Thiếu tên phần cho trang {page}")


def put(page, box, content):
    free, scale = page.insert_htmlbox(pdf.Rect(*box), content, css=CSS, scale_low=1)
    if free < 0 or scale < 1:
        raise ValueError(f"Nội dung quá dài ở trang {page.number + 1}")


def build():
    with (NOTES / "loi_dan.tsv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    section = (ROOT / "sections/06_encoding_human_values.tex").read_text(encoding="utf-8-sig")
    lecture = iter(re.findall(r"\\note\{([^{}]*)\}", section, flags=re.S))
    elapsed = 0
    with pdf.open(ROOT / "Markov_Network_presentation.pdf") as slides, pdf.open() as guide:
        if len(slides) != len(rows):
            raise ValueError("Số dòng lời dẫn phải bằng số trang trình chiếu.")
        for index, row in enumerate(rows):
            page = guide.new_page(width=600, height=700)
            duration = int(row["giay"])
            text = row["loi_dan"]
            if text == "@tex":
                text = next(lecture)
            cue, has_source, source = re.split(r"(Nguồn(?: ý tưởng)?:)", text, maxsplit=1) if "Nguồn" in text else (text, "", "")
            pg = index + 1
            put(page, (24, 14, 580, 49), f"<b>Slide {pg:02} / {len(slides)}</b>　 {chapters(pg)}")
            target = pdf.Rect(24, 53, 576, 363.5)
            page.show_pdf_page(target, slides, index)
            page.draw_rect(target, color=(.76, .81, .85), width=.5)
            timing = f"{clock(elapsed)} – {clock(elapsed + duration)}　 ·　 {clock(duration)} cho trang này"
            put(page, (24, 377, 576, 409), f"<span class='small'>Thời gian dự kiến　 {timing}</span>")
            body = "<h2>Lời dẫn</h2><p>" + html.escape(cue.strip()) + "</p>"
            body += "<h2>Điểm cần chỉ trên slide</h2><p>" + html.escape(row["diem_can_chi"]) + "</p>"
            if has_source:
                body += "<p class='small'>Đối chiếu tài liệu: " + html.escape(source.strip().replace("--", "–")) + "</p>"
            put(page, (24, 416, 576, 679), body)
            elapsed += duration
        if elapsed != 3600 or next(lecture, None) is not None:
            raise ValueError("Kiểm tra lại thời gian hoặc số ghi chú của phần giá trị con người.")
        guide.set_metadata({"title": "Sổ tay thuyết trình Mạng Markov và giá trị con người"})
        guide.subset_fonts()
        guide.save(DEST, garbage=4, deflate=True)


if __name__ == "__main__":
    build()
