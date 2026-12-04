"""Cấu hình chung của dự án: đường dẫn, tên biến, hằng số nghiệp vụ.

Mọi notebook đều import từ đây, nên khi cần đổi chỉ phải sửa ở một chỗ.
"""
from pathlib import Path

# ---- Đường dẫn ----
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT_DIR / "data" / "raw"
DATA_PROCESSED = PROJECT_DIR / "data" / "processed"
MODEL_DIR = PROJECT_DIR / "models"
FIG_DIR = PROJECT_DIR / "reports" / "figures"
TABLE_DIR = PROJECT_DIR / "reports" / "tables"
OUTPUT_DIR = PROJECT_DIR / "outputs"

FILE_TU_DIEN = "00_tu_dien_du_lieu.csv"
FILE_KHACH_HANG = "01_danh_sach_khach_hang.csv"
FILE_BIEN = "02_bien_da_tinh.csv"
FILE_T10 = "03_danh_sach_can_cham_diem_T10.csv"

# ---- Biến ----
ID = "ma_kh"
TARGET = "nhan_troi_31"
SPLIT_COL = "tap"
MONTH_COL = "thang_qua_han"
FEATURES = [
    "so_ngay_qua_han", "luong_ve_tai_khoan", "ty_le_luong_du_no", "ty_le_da_tra",
    "so_lan_tre_12t", "ty_le_nghe_may", "loi_hua_truoc", "bien_dong_so_du", "du_no",
]
# Cột chỉ dùng để mô tả / kiểm tra công bằng, KHÔNG đưa vào mô hình
DESCRIPTIVE_COLS = ["san_pham", "khu_vuc"]

# ---- Hằng số nghiệp vụ (theo đề bài, có thể điều chỉnh và phải ghi rõ trong báo cáo) ----
RANDOM_STATE = 42
CALL_CAPACITY = 50 * 80          # 4.000 cuộc gọi nhân viên / ngày
EFFECT_STAFF_CALL = 0.25         # cuộc gọi nhân viên giảm 25% khả năng trôi
EFFECT_AUTO_CALL = EFFECT_STAFF_CALL / 2
EFFECT_SPECIALIST_EXTRA = 0.20   # chuyên viên giảm thêm 20% so với cuộc gọi thường
EFFECT_SMS = 0.0

PSI_STABLE, PSI_WARNING = 0.10, 0.25
