# Nâng cấp hình ảnh 3D (look3d.py)

Áp dụng cho bộ code video (art.py, common.py…), chép look3d.py vào cùng thư mục rồi:

1. Thêm vào CUỐI art.py:
```python
import sys as _sys, look3d as _l3
_l3.install(_sys.modules[__name__])
```
2. Trong common.py, hàm install(): thay dòng `    R.render_frame = rf` bằng
```python
    import look3d
    R.render_frame = lambda si, t, cache: look3d.grade(rf(si, t, cache))
```
Hiệu ứng: nhân vật, cây, nhà, mây, bánh xe thành khối nổi có ánh sáng và điểm bóng loáng;
bóng đổ mềm dưới xe; núi xa mờ sương (chiều sâu); quầng nắng; mặt đường đổ dốc sáng tối;
chữ tiêu đề nổi khối 3D; chỉnh màu ấm + viền tối (vignette). Cần numpy, scipy.

Bộ mẫu đã áp dụng sẵn: src/mau-3d (bản sao src/tap33-tap34 có look3d; chỉ cần viết epA.py/epB.py mới).
