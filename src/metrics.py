"""Các thước đo đánh giá mô hình rủi ro.

⚠️ File này được BẠN viết từ notebook bằng lệnh %%writefile:
   - 02_Modeling.ipynb  → gini, ks, bang_decile
   - 04_Monitoring.ipynb → psi (nối thêm vào cuối file)
Hiện tại các hàm chỉ là khung.
"""


def gini(y_true, y_score):
    raise NotImplementedError("Hoàn thành ở notebook 02_Modeling, Bài B0")


def ks(y_true, y_score):
    raise NotImplementedError("Hoàn thành ở notebook 02_Modeling, Bài B0")


def bang_decile(y_true, y_score, n=10):
    raise NotImplementedError("Hoàn thành ở notebook 02_Modeling, Bài B4")
