# Bản chiếu Mạng Markov

Bản chiếu gồm 33 slide Beamer, tương ứng 46 trang PDF. Khi bấm tiếp trong một cụm, số slide ở chân trang giữ nguyên. Dùng số trang PDF bên dưới để nhảy trực tiếp. Khi tập bài 60 phút, dùng tổng thời lượng của các trang luyện nói tương ứng cho cả cụm.

| Bản tập (49 trang) | Slide | Trang PDF | Nội dung |
|---:|---:|---:|---|
| 1 | 1 | 1 | Mạng Markov |
| 2 | 2 | 2 | Lộ trình trình bày |
| 3–6 | 3 | 3–4 | Từ câu trả lời của bốn bạn đến đồ thị nhân tử |
| 7 | 4 | 5 | Một tam giác có thể biểu diễn hai cách phân tích |
| 8 | 5 | 6 | Trọng số của một phép gán màu |
| 9–10 | 6 | 7–9 | Theo dõi vật thể bằng ba số đo |
| 11–14 | 7 | 10–11 | Từ trọng số quỹ đạo đến xác suất biên |
| 15 | 8 | 12 | CSP và mạng Markov trả lời câu hỏi nào? |
| 16 | 9 | 13 | Hai spin kề nhau có xu hướng cùng chiều |
| 17 | 10 | 14 | Tăng liên kết, các vùng cùng màu lớn dần |
| 18 | 11 | 15 | Liên kết giữa hai spin và độ từ hóa của cả lưới |
| 19–20 | 12 | 16–17 | Khôi phục vòng trắng từ một ảnh có nhiễu |
| 21 | 13 | 18 | Cùng hai loại nhân tử, hai cấu trúc khác nhau |
| 22–23 | 14 | 19–20 | Gibbs lấy mẫu một biến từ các nhân tử kề nó |
| 24 | 15 | 21 | Quay số theo các trọng số 1, 2, 2 |
| 25 | 16 | 22–24 | Một vòng quét Gibbs trên cùng quỹ đạo |
| 26–27 | 17 | 25–26 | Cùng một ô giữa, ICM và Gibbs cập nhật thế nào? |
| 28 | 18 | 27 | Khi đồ thị tách thành hai phần |
| 29 | 19 | 28 | Vì sao có thể tô riêng đảo Tasmania? |
| 30 | 20 | 29 | Các lá còn nối với nhau qua tâm |
| 31 | 21 | 30 | Cố định một biến trong bảng nhân tử |
| 32–33 | 22 | 31–32 | Cố định hai bang để tách đồ thị tô màu |
| 34 | 23 | 33 | Chăn Markov của Victoria gồm những bang nào? |
| 35 | 24 | 34 | Chi phí suy luận trên đồ thị sao |
| 36 | 25 | 35 | Ai chọn điều hệ thống ưu tiên? |
| 37–39 | 26 | 36–37 | Đọc một quyết định thiết kế qua giao diện Pi |
| 40–42 | 27 | 38–39 | Ai có thể ôn bài từ cùng một bản ghi? |
| 43 | 28 | 40 | Điểm 0,99 của Perspective API nói lên điều gì? |
| 44 | 29 | 41 | Một định kiến có thể được nói rất lịch sự |
| 45 | 30 | 42 | Tay và Zo hiểu “hòa nhập” theo hai cách |
| 46–47 | 31 | 43–44 | Có nên ghi âm phần hỏi đáp của lớp? |
| 48 | 32 | 45 | Hai điều có thể hỏi lại sau buổi học |
| 49 | 33 | 46 | Câu hỏi và thảo luận |

## Chỉnh sửa và biên dịch

Mở tệp chính trong thư mục này. Sáu tệp trong `phan/` chứa các trang theo chủ đề. `bo_cuc.tex` chứa kiểu chữ, màu và các hình TikZ dùng lặp lại. Ảnh mô phỏng cắt nằm trong `hinh/`, các hình dùng chung nằm trong `../figures/`. Chạy hai lần từ thư mục này.

```powershell
pdflatex Markov_Network_ban_chieu.tex
pdflatex Markov_Network_ban_chieu.tex
```

## Tài liệu dùng để dựng hình

Đồ thị quỹ đạo vẽ lại theo ví dụ ở trang PDF 7–14 của `markovnetwork.pdf`. Các trang 25–27 của `CSPS_2.pdf` gợi ý giữ cố định vị trí nút qua từng bước. Các trang 37–38 của `IntelligentAgent_handout.pdf` gợi ý ghép một định nghĩa ngắn với hình minh họa cụ thể.

Các hình Pi, Tay, Zo, Perspective lấy từ `encoding-human-values.pdf`. Nội dung đi theo bài giảng và `values_mp4_transcript.txt`. Máy phát bản ghi là tình huống minh họa do nhóm xây dựng.
