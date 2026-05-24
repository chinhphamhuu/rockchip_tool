# PROJECT_STATE.md

# Rockchip Android ROM Repack GUI — Project State

## Cập nhật gần nhất

- Trạng thái: GUI Setup đang chờ review
- Mục tiêu hiện tại: review MainWindow/sidebar/shared LogPanel và tab Setup mock theo ảnh reference `01_setup_environment.png`
- Code status: Đã tạo theme PySide6, MainWindow với sidebar 9 tab, shared LogPanel, bộ component GUI dùng lại và tab Setup mock; đã verify bằng compile/pytest/smoke-test/entrypoint
- MVP target: RK3318 Android 11, ROM Rockchip `update.img`

---

## Stack đã khóa

- GUI: Python 3.11+ + PySide6
- Backend: WSL Ubuntu qua `wsl.exe`
- Tools Linux:
  - afptool-rs
  - simg2img
  - img2simg
  - lpunpack
  - lpmake
  - lpdump
  - debugfs
  - e2fsck
  - resize2fs
  - dumpe2fs
  - avbtool.py
  - python3
  - file
  - coreutils
  - rsync

---

## Kiến trúc đã khóa

- GUI không gọi subprocess trực tiếp
- `core/wsl_runner.py` là nơi duy nhất gọi `wsl.exe`
- `core/rkfw.py` xử lý RKFW header + MD5 tail
- `core/super_image.py` xử lý `super.img`, `lpdump`, `lpunpack`, `lpmake`
- `core/ext4_image.py` xử lý ext4 image, resize, debugfs, e2fsck
- `core/diff_scanner.py` scan thay đổi folder ROM
- `core/verifier.py` verify final ROM

---

## Quyết định kỹ thuật quan trọng

1. Workspace chính nên nằm trong filesystem WSL, không phải NTFS.
2. Folder `ROM/` cho user chỉnh là staging, không phải source filesystem tuyệt đối.
3. MVP ưu tiên apply diff vào image copy bằng `debugfs`, không rebuild ext4 toàn bộ từ folder.
4. Không hard-code thông số `lpmake`.
5. Tất cả thông số dynamic partitions phải parse từ `lpdump`.
6. RKFW final phải restore header từ ROM gốc offset `0x15`.
7. RKFW final phải tính lại 32 byte ASCII MD5 cuối file.
8. MVP không flash thiết bị.
9. MVP chỉ claim `verify offline pass`, không claim boot thành công.
10. AVB/vbmeta có descriptor phải cảnh báo đỏ.

---

## Task đã xong

- TASK-0001: Tạo tài liệu nền dự án.
- TASK-0002: Tạo skeleton project (`app.py`, `gui/`, `core/`, `scripts/`, `tests/`).

---

## Task đang làm

- TASK-0601: Main window + tab layout — Status REVIEW.
- TASK-0602: Setup tab — Status REVIEW.

---

## Task tiếp theo đề xuất

- Reviewer kiểm tra visual và code cho TASK-0601/TASK-0602.
- Sau khi reviewer approve Setup, tiếp tục tab Project hoặc quay lại TASK-0101 `core/wsl_runner.py` tùy ưu tiên.

---

## Known issues

- Chưa có core backend functions.
- Tab Setup hiện dùng dữ liệu mock, chưa kiểm tra WSL/tools thật.
- Các tab Project, Unpack, Analyze, Edit ROM Folder, Apply Changes, Rebuild Super, Repack, Verify mới là placeholder theo đúng yêu cầu dừng sau Setup.
- Chỉ mới có skeleton test; chưa có unit test cho core logic.
- Chưa có parser `lpdump`.
- Chưa test với ROM RK3318 thật.
- Chưa có cơ chế xử lý AVB expert.
- Chưa có cơ chế flash.

---

## Cách chạy dự kiến sau khi có code

```bash
pip install -r requirements.txt
python app.py
```

---

## Cách test dự kiến

```bash
python -m pytest
python -m compileall .
python app.py --smoke-test
```

---

## Checkpoint gần nhất

```text
checkpoint: TASK-0602 implement setup tab mock UI for review
```

---

## Nhắc nhở cho session mới

Khi session mới bắt đầu, AI phải đọc:

```text
docs/PRODUCT_SPEC.md
docs/TASKS.md
docs/AGENTS.md
docs/PROJECT_STATE.md
docs/CHANGELOG.md
```

Sau đó mới chọn task tiếp theo.
