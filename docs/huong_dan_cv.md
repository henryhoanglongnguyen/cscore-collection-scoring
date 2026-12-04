# Hướng dẫn đưa dự án vào CV fresher

## 1. Nguyên tắc
- **Trung thực:** ghi rõ "dữ liệu mô phỏng" hoặc "bài thực hành". Người phỏng vấn ở ngân hàng rất dễ nhận ra nếu bạn ngầm ý là đã triển khai thật.
- **Kết quả trước, công cụ sau:** câu đầu tiên nói về **tác động kinh doanh**, sau đó mới đến kỹ thuật.
- **Chỉ ghi điều bạn giải thích được:** mỗi con số trong CV đều có thể bị hỏi "em tính thế nào?".

## 2. Mẫu mô tả (điền số thật của bạn, KHÔNG dùng số minh hoạ)
**C-Score: Mô hình chấm điểm thu hồi nợ** | Python, scikit-learn, XGBoost | [tháng/năm]
*Dự án cá nhân trên dữ liệu mô phỏng 40.000 khoản vay tiêu dùng quá hạn*
- Xây dựng mô hình dự báo khả năng khách trôi lên 31+ ngày quá hạn (Logistic Regression, XGBoost tuning bằng cross-validation), đạt Gini [..] trên tập test và [..] trên tập out-of-time.
- Thiết kế chiến lược nhắc nợ 4 tầng dựa trên PD × dư nợ, tuân thủ giới hạn 4.000 cuộc gọi/ngày. Mô phỏng cho thấy chiến lược **giảm [..] tỷ đồng ([..]%) dư nợ trôi** so với cách làm hiện tại với cùng nhân lực.
- Xây dựng khung giám sát mô hình (PSI, Gini theo tháng), phát hiện [biến ..] dịch chuyển phân phối ở giai đoạn gần đây; kiểm tra công bằng theo khu vực và sản phẩm.

## 3. Câu hỏi phỏng vấn nên tự trả lời được
1. Gini và KS là gì? Vì sao ngân hàng dùng Gini thay cho accuracy?
2. Vì sao Gini trên OOT thấp hơn trên test? Bạn xử lý thế nào?
3. Vì sao bạn chọn Logistic (hoặc XGBoost) để triển khai?
4. Data leakage là gì? Trong dự án này, bạn đã tránh nó ở những bước nào?
5. Vì sao xếp hạng theo PD × dư nợ tốt hơn xếp theo số ngày quá hạn?
6. Nếu hiệu quả cuộc gọi chỉ còn 10%, kết luận có thay đổi không?
7. PSI bằng 0,3 thì bạn làm gì?
8. Mô hình có thể gây bất công cho nhóm khách nào? Bạn kiểm tra ra sao?
9. Nếu được làm lại, bạn sẽ cải thiện điều gì? (Gợi ý: uplift modeling, thêm dữ liệu hành vi, calibration...)

## 4. Đưa lên GitHub
- Repo **public**, tên `cscore-collection-scoring`. README là trang đầu tiên nhà tuyển dụng nhìn thấy.
- **Không** đẩy dữ liệu và đề bài của khoá học lên nếu chưa được phép (`.gitignore` đã chặn `data/raw/`).
- Trước khi đẩy: Restart & Run all từng notebook để output hiển thị đầy đủ và không còn cell lỗi.
- Xoá các ô gợi ý và phần kiểm tra chỉ dành cho việc học, hoặc giữ lại kèm ghi chú "learning checkpoints". Cách gọn nhất là xoá.
