# Hướng dẫn sử dụng FORBIDDEN MODE

## 📌 Chức năng mới: Vùng cấm (Forbidden Zone)

Mode này kiểm tra vùng **KHÔNG ĐƯỢC CÓ** object.

### ✅ Kết quả OK khi:
- Không phát hiện object nào trong vùng ROI

### ❌ Kết quả NG khi:
- Phát hiện 1 hoặc nhiều object trong vùng ROI

---

## 🎯 Khi nào dùng?

### Ví dụ thực tế:
1. **Vùng cấm có vật lạ** - Phát hiện bụi bẩn, mark sai vị trí
2. **Vùng phải trống** - Để gắn linh kiện khác
3. **Kiểm tra ngược** - Đảm bảo không có object không mong muốn

---

## 📝 Cách cấu hình trong CSV

### Format CSV:
```csv
roi_id,camera,model_name,class_id,class_name,detect_x_min,detect_y_min,detect_x_max,detect_y_max,compare_x_min,compare_y_min,compare_x_max,compare_y_max,confidence,check_mode,min_count,max_count
roi_003,CAM1,ClampV1,0,black_clamp,500,300,900,700,520,320,880,680,0.30,forbidden,,
```

### Các trường quan trọng:
- **check_mode**: Đặt `forbidden`
- **min_count, max_count**: Để trống (không dùng)
- **confidence**: Ngưỡng để phát hiện object (VD: 0.3)

---

## 🔄 So sánh 3 modes

| Mode | Mục đích | Kết quả OK | Kết quả NG |
|------|----------|-----------|-----------|
| **compare** | Phải có object tại vị trí | Object trong compare_roi | Object ngoài hoặc không có |
| **count** | Đếm số lượng | min_count ≤ số ≤ max_count | Ngoài khoảng |
| **forbidden** | Không được có object | Không phát hiện (0 object) | Phát hiện ≥1 object |

---

## 📁 File CSV mẫu

### 1. `demo_forbidden.csv` - Chỉ forbidden mode
Kiểm tra 2 vùng cấm trên CAM1 và CAM2

### 2. `demo_all_modes.csv` - Kết hợp cả 3 modes
- roi_001: Mode compare (kiểm tra vị trí mark)
- roi_002: Mode count (đếm clamp phải có 2 cái)
- roi_003: Mode forbidden (vùng cấm không được có clamp)

---

## 🚀 Cách test

### Bước 1: Cấu hình product code
Sửa file `config/config.yaml`:
```yaml
product:
  mode: manual
  code: demo_forbidden  # Hoặc demo_all_modes
```

### Bước 2: Chạy hệ thống
```bash
python main.py
```

### Bước 3: Xem kết quả
- Log hiển thị: `FORBIDDEN_OK(no_object)` hoặc `FORBIDDEN_NG(2_found)`
- Output image: Vẽ bounding box (nếu có)

---

## 💡 Tips

### Tránh false positive:
- Đặt **confidence cao hơn** (VD: 0.4-0.5) để tránh nhầm nhiễu
- **Điều chỉnh detect_roi** chính xác

### Tối ưu hiệu năng:
- Chỉ dùng forbidden mode cho vùng cần thiết
- Kết hợp với compare/count mode cho logic phức tạp

---

## 📊 Output format

### Log message:
```
roi_003: OK (FORBIDDEN_OK(no_object))
roi_003: NG (FORBIDDEN_NG(2_found))
```

### Reason codes:
- `FORBIDDEN_OK(no_object)` - Đạt yêu cầu (không có object)
- `FORBIDDEN_NG(N_found)` - Vi phạm (có N object)

---

## ⚠️ Lưu ý

1. **Không ảnh hưởng code cũ** - CSV cũ vẫn chạy bình thường
2. **Compare_roi vẫn hoạt động** - Dùng để crop vùng detect (giống count mode)
3. **Keypoint không áp dụng** - Forbidden mode chỉ kiểm tra có/không có object

---

**Cập nhật:** 27/02/2026  
**Phiên bản:** 1.0
