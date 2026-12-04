"""Hàm tiện ích: đọc dữ liệu, lưu hình/bảng cho báo cáo."""
import pandas as pd
import matplotlib.pyplot as plt
from . import config as cfg


def ensure_dirs():
    """Tạo các thư mục đầu ra nếu chưa có."""
    for d in [cfg.DATA_PROCESSED, cfg.MODEL_DIR, cfg.FIG_DIR, cfg.TABLE_DIR, cfg.OUTPUT_DIR]:
        d.mkdir(parents=True, exist_ok=True)


def load_raw():
    """Đọc 3 file dữ liệu gốc. Trả về (kh, bien, t10)."""
    kh = pd.read_csv(cfg.DATA_RAW / cfg.FILE_KHACH_HANG)
    bien = pd.read_csv(cfg.DATA_RAW / cfg.FILE_BIEN)
    t10 = pd.read_csv(cfg.DATA_RAW / cfg.FILE_T10)
    return kh, bien, t10


def load_modeling_data():
    """File 02 đã ghép thêm san_pham, khu_vuc từ file 01 (chỉ để mô tả)."""
    kh, bien, _ = load_raw()
    return bien.merge(kh[[cfg.ID] + cfg.DESCRIPTIVE_COLS], on=cfg.ID, how="left")


def save_fig(name, dpi=150):
    """Lưu hình hiện tại vào reports/figures/<name>.png — đặt tên theo mã câu hỏi, ví dụ 'B3_1_gini'."""
    ensure_dirs()
    plt.tight_layout()
    path = cfg.FIG_DIR / f"{name}.png"
    plt.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"📊 Đã lưu {path.relative_to(cfg.PROJECT_DIR)}")


def save_table(df, name, index=True):
    """Lưu bảng vào reports/tables/<name>.csv (UTF-8 có BOM để mở bằng Excel không lỗi font)."""
    ensure_dirs()
    path = cfg.TABLE_DIR / f"{name}.csv"
    df.to_csv(path, index=index, encoding="utf-8-sig")
    print(f"📋 Đã lưu {path.relative_to(cfg.PROJECT_DIR)}")
