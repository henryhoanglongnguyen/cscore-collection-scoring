# C-Score: Mô hình chấm điểm thu hồi nợ và tối ưu chiến lược nhắc nợ

> **Collection Scoring & Capacity-Constrained Collection Strategy** · Python · scikit-learn · XGBoost

<!-- ✍️ Điền các con số thật sau khi hoàn thành notebook 03, rồi xoá dòng chú thích này -->
**Kết quả chính:** Với cùng 50 nhân viên (4.000 cuộc gọi/ngày), chiến lược phân tầng theo C-Score giảm **[...] tỷ đồng ([...]%)** dư nợ kỳ vọng trôi lên 31+ ngày so với cách gọi theo số ngày quá hạn đang áp dụng.

---

## 1. Bài toán
Một ngân hàng có **10.000 khoản vay tiêu dùng quá hạn 1–30 ngày** (khoảng 293 tỷ đồng dư nợ) nhưng chỉ đủ nhân lực cho **4.000 cuộc gọi/ngày**. Cách làm hiện tại là gọi theo thứ tự số ngày quá hạn giảm dần.
**Mục tiêu:** dự báo xác suất mỗi khoản *trôi lên 31+ ngày quá hạn trong 30 ngày tới*, rồi phân bổ kênh nhắc nợ (SMS, gọi tự động, nhân viên, chuyên viên) để giảm tối đa dư nợ trôi.

> ⚠️ Dữ liệu **mô phỏng** (40.000 khoản lịch sử, T1–T9/2026), thuộc một bài thực hành ứng dụng học máy trong quản trị rủi ro ngân hàng.

## 2. Cách tiếp cận
```
Dữ liệu ─► EDA (khả năng trả / thiện chí trả) ─► Logistic vs XGBoost (CV, Gini/KS, OOT)
        ─► PD × Dư nợ = Rủi ro tiền ─► 4 kịch bản + ràng buộc 4.000 cuộc gọi ─► Mô phỏng tác động
        ─► Giám sát (PSI, Gini theo tháng) ─► Giải thích & kiểm tra công bằng
```

## 3. Kết quả
| Hạng mục | Kết quả |
|---|---|
| Mô hình triển khai | [Logistic / XGBoost], lý do: [...] |
| Gini test / OOT | [...] / [...] |
| Top 20% điểm cao nhất bắt được | [...]% khách trôi |
| Rủi ro tiền danh mục T10 | [...] tỷ đồng |
| Lợi ích so với cách cũ | [...] tỷ đồng ([...]%) |
| Độ nhạy (hiệu quả cuộc gọi 10–40%) | [kết luận có giữ nguyên không] |
| Giám sát | PSI điểm số T09 = [...]; biến lệch nhất: [...] |

<!-- Chèn 2–3 hình đẹp nhất, ví dụ: -->
<!-- ![Decile](reports/figures/B4_1_decile.png) -->
<!-- ![So sánh phương án](reports/figures/C4_1_so_sanh_phuong_an.png) -->

## 4. Cấu trúc thư mục
```
cscore-collection-scoring/
├── data/
│   ├── raw/                  # 4 file CSV gốc (không đưa lên GitHub)
│   └── processed/
├── notebooks/
│   ├── 01_EDA.ipynb                    # A. Khám phá dữ liệu
│   ├── 02_Modeling.ipynb               # B. Logistic, XGBoost, tuning, Gini/KS, decile
│   ├── 03_Decision_Strategy.ipynb      # C. Kịch bản, ràng buộc nguồn lực, mô phỏng
│   ├── 04_Monitoring.ipynb             # D. PSI, giám sát theo tháng
│   └── 05_Explainability_Ethics.ipynb  # E. Giải thích, công bằng, pháp lý
├── src/
│   ├── config.py             # đường dẫn, biến, hằng số nghiệp vụ
│   ├── utils.py              # đọc dữ liệu, lưu hình/bảng
│   └── metrics.py            # gini, ks, bang_decile, psi
├── models/                   # cscore_model.joblib, model_card.json
├── reports/
│   ├── figures/              # hình đặt tên theo mã câu hỏi (A1_1_..., B4_1_...)
│   └── tables/
├── outputs/KetQua_T10.csv    # PD, rủi ro tiền, kịch bản, kênh cho 10.000 khoản
├── docs/
├── requirements.txt
└── README.md
```

## 5. Cách chạy
1. `pip install -r requirements.txt` (Google Colab đã có sẵn các thư viện này).
2. Đặt 4 file CSV vào `data/raw/`.
3. Chạy lần lượt các notebook từ `01` đến `05`. Notebook `02` lưu model vào `models/`, các notebook sau sẽ nạp lại model này.

## 6. Bài học rút ra
<!-- ✍️ 3–4 gạch đầu dòng, viết bằng lời của bạn. Ví dụ hướng suy nghĩ: -->
- [Vì sao xếp hạng theo rủi ro tiền hiệu quả hơn xếp theo số ngày quá hạn]
- [Model đơn giản hay phức tạp, và đánh đổi giữa hiệu năng và khả năng giải thích]
- [Model suy giảm ở OOT và vai trò của giám sát]

## 7. Tác giả
**Nguyễn Hoàng Long**, sinh viên Công nghệ thông tin, Học viện Ngân hàng · [LinkedIn] · [Email]
