# Đánh giá từng slide gốc

Các số bên dưới theo thứ tự trang PDF gốc. Bản hiện tại có cấu trúc gần với Intelligent Agent, trình bày bằng khối định nghĩa. CSPs 2 và Games 1 dùng hình giữ nguyên, mở từng bước và đặt câu hỏi trước đáp án. Đề xuất ưu tiên tăng cỡ chữ, tính một ví dụ xuyên suốt và cho người nghe dự đoán trước khi lộ kết quả.

1. **Bìa**. Bìa chỉ ghi Phát; kiểm tra phân công Thái–Phát, tên và ngày trước khi trình bày.

2. **Lộ trình trình bày (6 Chặng)**. Lộ trình có sáu hộp dày chữ. Rút thành 4 cụm: factor graph, xác suất, Gibbs, độc lập và thêm giá trị con người.

3. **1.1 Bức tranh tổng thể AI: Từ Trạng thái sang Biến**. Giữ bản đồ học phần; phóng to phần CSP → Markov để người nghe nhận ra vị trí chủ đề.

4. **1.2 Dẫn nhập: Đồ thị ràng buộc Nhóm học (Thái, Phát, Phi, Hưng)**. Ví dụ nhóm học cần định nghĩa rõ ý nghĩa biến 0/1 và quy tắc tương tác trước khi vẽ cạnh.

5. **1.3 Từ Đồ thị Ràng buộc (CSP) sang Đồ thị Nhân tử \& Mạng Markov**. Vẽ cùng một đồ thị trước và sau, làm rõ factor và hệ số, hoãn công thức phân phối tới phần sau.

6. **1.4 Đồ thị nhân tử (Factor Graphs): Cú pháp \& Thành phần**. Giữ hình factor graph, chỉ một ví dụ scope rồi giải thích factor 1 ngôi và 2 ngôi bằng màu.

7. **1.5 Đồ thị vô hướng (MRF) vs. Đồ thị nhân tử (Factor Graph)**. So sánh tam giác cùng một hình, chỉ nêu không thể xác định phân rã duy nhất từ đồ thị vô hướng.

8. **1.6 Trọng số phép gán (Assignment Weight)**. Bảng hai biến nên tính một dòng từng bước; đưa tích đầy đủ lên cùng hàng.

9. **1.7 Bài toán dẫn nhập: Theo dõi đối tượng (Object Tracking)**. Chú thích đơn vị vị trí, ý nghĩa đọc 0/2/2 và bảng điểm; dẫn ví dụ xe đi qua các vị trí.

10. **1.8 Tính tay Trọng số Object Tracking \& Hạn chế của CSP**. Chỉ tô một dòng bằng 8 và một dòng bằng 0. Hiển thị lần lượt từng hệ số.

11. **2.1 Định nghĩa chính thức Mạng Markov (Markov Network)**. Cần ghi Z > 0 và giải thích factor không cần là xác suất.

12. **2.2 Phân phối đồng thời của Object Tracking ($Z = 26$)**. Đồ thị đường và cột chữ quá nhỏ; dùng bảng sáu dòng, tô dòng lớn nhất và đặt Z=26 cạnh bảng.

13. **2.3 Xác suất biên (Marginal Probabilities): Truy vấn cục bộ**. Nhấn cộng bốn dòng có X2=1, ghi 16/26, giữ phân số chính xác thay cho cộng số đã làm tròn.

14. **2.4 Hiện tượng ``Sức mạnh số đông'' (MAP vs. Marginal)**. Giải thích MAP toàn cục và marginal tại X2 qua cùng bảng 8/26 so với 16/26.

15. **2.5 Đối chiếu: Đồ thị ràng buộc (CSP) vs. Mạng Markov (MRF)**. Bảng so sánh quá nhỏ; rút còn cách biểu diễn, câu hỏi, kết quả; CSP mềm cũng có trọng số.

16. **3.1 Ứng dụng 1: Mô hình Ising \& Hiện tượng Sắt từ (1920s)**. Ising nên có một hình nam châm và một cặp spin, giải thích beta dương trước công thức.

17. **3.2 Mô phỏng Lưới 2D Ising theo Cường độ Liên kết $\beta$**. Giải thích mỗi ô là spin và ảnh là mẫu mô phỏng, nêu beta tăng làm xu hướng cùng hướng mạnh hơn.

18. **3.3 Đồ thị Hàm nhân tử \& Hiện tượng Chuyển pha Ising**. Đồ thị phase transition cần điều kiện mô hình, kích thước và nguồn; chuyển phần kỹ thuật sâu vào phụ lục.

19. **3.4 Ứng dụng 2: Khử nhiễu \& Phục hồi ảnh (Image Denoising)**. Dùng ảnh gốc, ảnh thiếu pixel và hình phục hồi. Phân biệt quan sát cố định với nhiễu thực sự.

20. **3.5 Cơ sở Lý thuyết các Trường hợp Khử nhiễu ảnh**. Nêu hình mô phỏng và tham số cụ thể. Tránh khẳng định tăng hệ số luôn cải thiện chất lượng.

21. **3.6 Khuôn mẫu Thiết kế Chung (Design Template) cho Mạng Markov**. Đặt ví dụ theo dõi đối tượng và pixel cạnh nhau, chỉ rõ observation factor và transition factor.

22. **4.1 Ý tưởng cốt lõi của Lấy mẫu Gibbs (Gibbs Sampling)**. Tách mục tiêu biên và quy tắc cập nhật thành hai bước, tô biến đang cập nhật.

23. **4.2 Biến đổi Toán học: Tại sao $Z$ và Nhân tử xa triệt tiêu?**. Tách phép triệt tiêu Z và factor xa thành hai lần hiện; yêu cầu mẫu số dương.

24. **4.3 Thuật toán Gibbs Sampling \& Cơ chế Quay số Ngẫu nhiên**. Mã giả quá nhỏ; giữ ba bước và ví dụ số nhất quán với trang sau.

25. **4.4 Chạy tay Từng bước: Gibbs Sampling trên Object Tracking**. Bảng chạy tay dài; phóng to một lượt cập nhật và kiểm tra từng hệ số với 0,1,2.

26. **4.5 Chạy tay Từng bước: Gibbs Sampling trên Lưới Khử nhiễu ảnh**. Đánh số bốn hàng xóm và lần lượt lộ 2,8 rồi 20%,80%; làm rõ đây là xác suất có điều kiện.

27. **4.6 Tìm kiếm cục bộ (ICM) vs. Lấy mẫu ngẫu nhiên (Gibbs)**. Hình cảnh quan nên ghi là minh họa; ICM tối ưu cục bộ, Gibbs lấy mẫu, hội tụ cần điều kiện.

28. **5.1 Động lực: Tận dụng Cấu trúc Đồ thị để Suy diễn Chính xác**. Đồ thị rời là một trường hợp cụ thể; nói rõ chi phí phụ thuộc cấu trúc và factor.

29. **5.2 Tính Độc lập trên Đồ thị nhân tử ($A \indep B$)**. Trên bản đồ tô Tasmania, giải thích không có đường nối tới các vùng lục địa.

30. **5.3 Khi Đồ thị Liên thông nhưng ``Gần như Độc lập''**. Dùng đồ thị sao và tô nút trung tâm; cho lớp dự đoán điều gì xảy ra khi biết giá trị nó.

31. **5.4 Phép Điều kiện hóa (Conditioning): Từ Nhân tử 2 ngôi về 1 ngôi**. Phóng to bảng factor và tô cột B; g(R)=7, g(B)=2, có thể tính 7/9 khi chỉ có một factor.

32. **5.5 Quy tắc Điều kiện hóa Tổng quát \& Ví dụ Bản đồ Úc**. Tách quy tắc tổng quát và bản đồ Úc; tô các factor còn lại sau conditioning.

33. **5.6 Độc lập có Điều kiện (Conditional Independence: $A \indep B \mid C$)**. Thêm ví dụ A–C–B và đường vòng trực tiếp; phân biệt đồ thị tách thì bảo đảm độc lập.

34. **5.7 Chăn Markov (Markov Blanket): Tập Che chắn Nhỏ nhất**. Vẽ một nút và hàng xóm; blanket là tập láng giềng theo đồ thị, không nhất thiết là tập tối thiểu duy nhất về xác suất.

35. **5.8 Ứng dụng Độc lập có điều kiện: Giảm từ Hàm mũ về Tuyến tính**. Công thức tổng quát O(d^c n d) không đúng cho mọi đồ thị sau conditioning; nêu rõ giả định các lá tách rời và factor cặp.

36. **6.1 Bản đồ Tổng kết Toàn diện về Mạng Markov**. Ba cột quá nhiều chữ; rút 3 câu chốt và liên kết sang lựa chọn giá trị con người.

37. **Cảm ơn / Q&A**. Bổ sung cả hai thành viên theo bảng phân công sau khi nhóm xác nhận.

## Đánh giá phần mới theo số trang của bản trình chiếu

| Trang | Khi trình bày, người nghe cần thấy gì? | Chi tiết cần chú ý khi tập |
| --- | --- | --- |
| 36 | Việc đặt hệ số láng giềng là một lựa chọn của người thiết kế. | Nối sang việc chọn mục tiêu sản phẩm. Giữ hai xác suất 80% và 50% trong lời nói nếu lớp còn nhớ ví dụ ô ảnh. |
| 37 | Pi tự giới thiệu là một người bạn trò chuyện. | Dừng ở câu hỏi về lời chào trước khi lật trang. |
| 38 | Ô gợi ý và lời mở đầu là dấu vết của chủ đích thiết kế. | Đọc bản dịch tiếng Việt và trỏ vào chi tiết tương ứng trên ảnh. |
| 39 | Nhận diện giá trị và định nghĩa giá trị trả lời hai câu hỏi khác nhau. | Gọi tên từng bước, dùng lời chào của Pi minh họa ngay. |
| 40 | Người ghi, người nghe và người bị ghi đều có lợi ích liên quan. | Bắt đầu bằng nhu cầu ôn bài của một bạn vắng mặt, sau đó chỉ ra vị trí micro. |
| 41 | Thêm bản chép lời làm thay đổi ai có thể tiếp cận buổi học. | Giữ nguyên góc nhìn vào cùng máy phát khi chuyển trang, như cách Hưng và Phi giữ robot ở trang 18–19. |
| 42 | Ba nguồn thiên lệch có cơ chế khác nhau. | Hỏi lớp việc chuyển micro giải quyết được dòng nào. |
| 43 | Điểm 0,99 chỉ có nghĩa khi biết hệ thống đang chấm thuộc tính gì. | Đọc tiêu chí độc hại và hỏi lợi ích của nền tảng khác lợi ích của người đọc ở điểm nào. |
| 44 | Lời chia việc nghe lịch sự vẫn có thể tước cơ hội của người khác. | Hai câu này là tình huống để phân tích. Chỉ câu trên trang 43 có số điểm từ bài mẫu. |
| 45 | Việc chọn định nghĩa hòa nhập dẫn đến hai cơ chế và hai tác hại cụ thể. | Dành thời gian cho ví dụ người bị bắt nạt vì tôn giáo. Chi tiết này nằm trong transcript. |
| 46 | Người vắng học và người phát biểu coi trọng hai điều khác nhau. | Dừng cho lớp đề xuất cách giữ cả nội dung lẫn riêng tư. |
| 47 | Hóa giải, dung hòa và đánh đổi tạo ra hệ quả khác nhau cho cùng hai người. | Đọc ngang từng dòng. Việc ẩn danh phải bỏ cả chi tiết nhận diện trong nội dung câu hỏi. |
| 48 | Tổng kết nối suy diễn xác suất với quyết định dùng tiêu chí nào. | Câu 8/26 nói về cả quỹ đạo. Câu 16/26 nói về riêng vị trí thứ hai. |
| 49 | Hỏi đáp. | Giữ 4 phút cho lớp và quay lại trang có ví dụ liên quan. |

## Trạng thái sau khi sửa

- Trang 30 và 33 hiện nêu đúng vai trò của tách đồ thị. Trang 34 dùng tập láng giềng theo cấu trúc, trang 35 giới hạn chi phí vào hình sao với nhân tử cặp.
- Hai PDF có cùng 49 trang. Sổ tay phân bổ 12 phút 30 giây cho trang 36–47 trong tổng thời gian 60 phút. Nhóm cần chạy thử để biết tốc độ thực tế.
- Bìa và kết thúc ghi tên Phát theo bản tác giả. Bảng phân công nhóm 11 có thêm Nguyễn Quốc Thái.
