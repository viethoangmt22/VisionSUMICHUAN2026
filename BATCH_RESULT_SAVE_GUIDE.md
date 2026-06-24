# Hướng dẫn: BATCH RESULT SAVE (Thay thế Per-ROI)

## 📌 Thay đổi chính

### Cách lưu cũ (Per-ROI):
```
Lưu 1 file/ROI với đầy đủ thông tin
- 20240227_112345_roi_001_CAM1.jpg
- 20240227_112345_roi_002_CAM1.jpg
- 20240227_112345_roi_003_CAM2.jpg
→ 3 files, mỗi ~500KB (full image + bbox)
```

### Cách lưu mới (Batch):
```
Lưu 1 file/batch với grid layout
- 20240227_112345_batch_001_RESULT.jpg
  ├─ Header: Batch #1 | Product ABC123 | OK | Time 1.23s
  ├─ Grid: [ROI_001 OK] [ROI_002 NG] [ROI_003 OK]
  └─ Footer: Total 3 | OK: 2 | NG: 1
→ 1 file, ~200KB (crops resize + headers)
```

---

## 📊 So sánh chi tiết

| Tiêu chí | Per-ROI (Cũ) | Batch (Mới) |
|----------|--------------|-----------|
| **Files/batch** | N (mỗi ROI 1 file) | 1 (all ROI) |
| **Kích thước** | ~500KB/file | ~200KB/file |
| **Tổng dung lượng** | ~N x 500KB | ~200KB |
| **Dễ xem** | Phải mở N files | 1 file, thấy hết |
| **Dễ lưu trữ** | Khó (nhiều files) | Dễ (1 file gọn) |
| **Kiểm tra nhanh** | Chậm | Nhanh |
| **So sánh batches** | Khó | Dễ |

---

## 🎯 File output mới

### Format tên file:
```
{TIMESTAMP}_batch_{BATCH_NUM:03d}_RESULT.jpg
```

### Ví dụ:
```
20240227_112345_batch_001_RESULT.jpg ← Batch #1
20240227_112346_batch_002_RESULT.jpg ← Batch #2
20240227_112347_batch_003_RESULT.jpg ← Batch #3
```

### Nơi lưu:
```
output/results/
├─ 20240227_112345_batch_001_RESULT.jpg
├─ 20240227_112346_batch_002_RESULT.jpg
└─ 20240227_112347_batch_003_RESULT.jpg
```

---

## 🎨 Layout Batch Image

```
┌───────────────────────────────────────────────────┐
│ [OK] Batch #1 | ABC123 | Time 1.23s               │ ← Header (60px)
├───────────────────────────────────────────────────┤
│                Grid of ROI Crops                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │ roi_001  │  │ roi_002  │  │ roi_003  │        │
│  │   OK     │  │   NG     │  │   OK     │        │
│  │ CAM1     │  │ CAM1     │  │ CAM2     │        │
│  └──────────┘  └──────────┘  └──────────┘        │
│                                                    │
│   Mỗi crop:                                       │
│   - Border: Xanh (OK) / Đỏ (NG)                   │
│   - Label: ROI_ID (CAMERA): STATUS              │
│   - Bbox: Vàng (object detected)                 │
│   - Compare ROI: Đường net (dashed)              │
│   - Reason: NG reason (nếu có)                    │
│                                                    │
├───────────────────────────────────────────────────┤
│ Total: 3 | OK: 2 | NG: 1                          │ ← Footer (50px)
└───────────────────────────────────────────────────┘
```

---

## 🔧 Chỉnh sửa code

### main.py
- **Xóa**: `from modules.result_visualizer import visualize_detection_result`
- **Thêm**: `from modules.result_visualizer import save_batch_result`
- **Xóa**: Vòng lặp gọi `visualize_detection_result()` per-ROI
- **Thêm**: Gọi `save_batch_result()` 1 lần sau khi tính final_status

### result_visualizer.py
- **Thêm**: Hàm `save_batch_result()`
- **Thêm**: Helper functions:
  - `_draw_roi_crop_for_batch()` - Vẽ 1 ROI crop
  - `_arrange_batch_grid()` - Xếp grid layout
  - `_draw_dashed_rect()` - Vẽ đường net

---

## 📝 Input/Output

### Input (roi_items):
```python
{
    "roi_id": "roi_001",
    "camera": "CAM1",
    "crop_image": numpy_array,      # Anh crop
    "passed": True/False,
    "reason": "OK" / "NG",
    "detect_result": {...},
    "detect_roi": (x1, y1, x2, y2),
    "compare_roi": (x1, y1, x2, y2),
}
```

### Batch Info:
```python
{
    "batch_num": 1,                 # Số batch
    "product_code": "ABC123",       # Mã sản phẩm
    "batch_time": 1.234,            # Thời gian (s)
}
```

### Output:
- 1 file JPG tại: `output/results/{timestamp}_batch_{num:03d}_RESULT.jpg`
- Log: `[OK] Saved batch result: {output_path}`

---

## ✅ Lợi ích

1. **Tiết kiệm dung lượng**: 1 file/batch thay vì N files
2. **Dễ xem**: 1 ảnh thấy hết tất cả ROI → so sánh nhanh
3. **Dễ lưu trữ**: Gộp nhiều batch vào 1 folder gọn gàng
4. **Tương tự GUI**: Layout giống như hiển thị trên GUI
5. **Thống kê rõ**: Header + footer hiển thị tất cả info batch

---

## ⚠️ Lưu ý

1. **GUI vẫn hoạt động bình thường** - Không ảnh hưởng
2. **metadata không thay đổi** - roi_items vẫn giống cũ
3. **Chỉ sửa cách lưu file** - Logic detect không đổi
4. **Full image không lưu nữa** - Chỉ lưu crops resize
5. **Per-ROI visualization bị xóa** - Tất cả data đã trong batch file

---

## 🧪 Test nhanh

### Xem ảnh batch đã lưu:
```
1. Chạy hệ thống: python main.py
2. Đợi batch hoàn thành
3. Mở: output/results/{timestamp}_batch_001_RESULT.jpg
4. Kiểm tra layout, border color, labels
```

### Kiểm tra thống kê:
- **Header**: Batch #1 | Product | Time
- **Grid**: 3 crops (ví dụ)
- **Footer**: Total / OK / NG

---

**Cập nhật:** 27/02/2026  
**Phiên bản:** 2.0
