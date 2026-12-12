# Bài thuyết trình Mạng Markov

Mở `Markov_Network_presentation.pdf` để trình chiếu. Phần **Giá trị con người trong thiết kế AI** nằm ở trang 36–47. `So_tay_trinh_bay_60_phut.pdf` dùng để tập nói. Mỗi trang sổ tay ứng với trang trình chiếu cùng số, kèm lời dẫn, vị trí cần chỉ và thời gian dự kiến.

## Chỉnh nội dung

- `Markov_Network_presentation.tex` khai báo giao diện và thứ tự các phần.
- `sections/00_mo_dau.tex` chứa bìa và lộ trình. Các tệp 01 đến 05 chứa các phần kỹ thuật.
- `sections/06_encoding_human_values.tex` chứa cả 12 trang mới. Lệnh `\note{...}` ở mỗi trang ghi lời dẫn và nguồn tư liệu. Ảnh dùng trong phần này nằm ở `figures/values/`.
- `sections/07_tong_ket.tex` chứa phần tổng kết và hỏi đáp.
- `Danh_gia_tung_slide.md` ghi nhận xét theo từng trang. Bản trước khi chia tệp nằm ở `ban_goc_2026_12_13/`.

## Đối chiếu phần giá trị con người với bài giảng

Các trang mẫu dưới đây thuộc `../encoding-human-values.pdf`. Lời dẫn dùng `../values_mp4_transcript.txt` để giải thích những gì ảnh chụp chỉ thể hiện một phần.

| Trang trình chiếu | Trang mẫu | Cách trình bày |
| --- | --- | --- |
| 36 | 1–2 | Ảnh phác thảo giao diện mở câu hỏi về lựa chọn thiết kế. Liên hệ với trọng số láng giềng ở trang 20 và 26. |
| 37–38 | 3–5 | Ảnh giới thiệu Pi đặt cạnh câu hỏi về đồng cảm. Trang sau dùng ảnh giao diện gốc để đọc lời chào và tìm chủ đề gợi ý. |
| 39–40 | 5–7 | Hai biểu tượng của bài mẫu đánh dấu hai bước nhận diện và định nghĩa. Lớp thực hành bước đầu qua bốn câu hỏi về bản ghi buổi học. |
| 41–42 | 8–10 | Giữ cùng một máy phát, thêm bản chép lời để minh họa người dùng mặc định. Phân biệt ba nguồn thiên lệch trong cùng tình huống. |
| 43–44 | 11–12 | Giữ câu đầu vào và số 0,99 của hình Perspective. Hai lời bình do nhóm đặt minh họa tác hại định nghĩa này có thể bỏ sót. |
| 45 | 12–13 | Hai hình Tay và Zo đặt cạnh hai cách định nghĩa hòa nhập và hệ quả được giảng viên phân tích. |
| 46–47 | 14–15 | Ảnh hai con chim từ trang mẫu mở phần xung đột. Thử ba cách xử lý trên một quyết định của lớp và chỉ rõ ai còn chịu thiệt. |

Trong `../IntelligentAgent_handout.pdf`, Hưng và Phi giữ hình robot hút bụi khi thay tiêu chí đánh giá ở trang 18–19. Trang 40–41 áp dụng cách này với máy phát bài giảng. Cách đặt hai phương án cạnh nhau trên trang 45 mượn từ phần so sánh bằng ví dụ ở trang 42 và 49 của handout.

## Biên dịch và luyện nói

Từ thư mục dự án, chạy hai lần:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error Markov_Network_presentation.tex
```

Sổ tay dành 42 phút 10 giây cho trang 1–35, 12 phút 30 giây cho phần giá trị con người, 1 phút 20 giây tổng kết và 4 phút hỏi đáp. Đây là phân bổ để tập, có tính thời gian mời lớp trả lời. Sửa thời lượng và điểm cần chỉ trong `notes/loi_dan.tsv`. Lời nói cho phần giá trị con người lấy từ lệnh `\note` trong LaTeX. Sau khi biên dịch lại slide, chạy `python notes/tao_so_tay.py` bằng Python có PyMuPDF để cập nhật bản sổ tay.
