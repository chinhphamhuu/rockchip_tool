# CHANGELOG.md

# Changelog

Dự án dùng format gần giống Keep a Changelog.

Các nhóm thay đổi:

- Added
- Changed
- Fixed
- Removed
- Security
- Known Issues
- Notes

---

## [Unreleased]

### Added

- Khởi tạo tài liệu nền cho dự án **Rockchip Android ROM Repack GUI**.
- Xác định MVP tập trung vào RK3318 Android 11.
- Khóa stack:
  - Python 3.11+
  - PySide6
  - Windows GUI
  - WSL Ubuntu backend
- Khóa kiến trúc module:
  - `core/wsl_runner.py`
  - `core/path_utils.py`
  - `core/rkfw.py`
  - `core/rkaf.py`
  - `core/super_image.py`
  - `core/ext4_image.py`
  - `core/diff_scanner.py`
  - `core/avb.py`
  - `core/verifier.py`
- Ghi rõ quy trình xử lý RKFW/RKAF, `super.img`, dynamic partition, AVB/vbmeta.
- Ghi rõ yêu cầu fix RKFW chip header tại offset `0x15`.
- Ghi rõ yêu cầu tính lại 32 byte ASCII MD5 cuối file RKFW.
- Ghi rõ chiến lược editable folder:
  - Folder `ROM/` là staging
  - Scan diff
  - Apply diff vào image copy bằng debugfs
- Ghi rõ MVP không tích hợp flash thiết bị.
- Tạo task plan nhiều phase trong `docs/TASKS.md`.
- Tạo quy tắc agents trong `docs/AGENTS.md`.
- Tạo skeleton source cho `TASK-0002`:
  - `app.py`
  - `gui/`
  - `core/`
  - `scripts/`
  - `tests/test_skeleton.py`
- Tạo theme/style PySide6 dùng chung cho GUI.
- Tạo MainWindow với sidebar 9 tab đúng thứ tự MVP và shared LogPanel.
- Tạo các component GUI dùng lại:
  - `Sidebar`
  - `StatusBadge`
  - `LogPanel`
  - `ToolPathField`
  - `StepCard`
  - `InfoCard`
  - `PartitionTable`
  - `DiffTable`
  - `CommandPreviewBox`
- Implement tab Setup theo `docs/design/screenshots/01_setup_environment.png` bằng dữ liệu mock.

### Changed

- Cập nhật trạng thái docs sau khi verify skeleton project bằng compile, pytest, và smoke-test GUI.
- Cập nhật trạng thái TASK-0601/TASK-0602 sang REVIEW để dừng lại cho reviewer sau tab Setup.

### Fixed

- Chưa có bug fix.

### Known Issues

- Chưa có core backend functions.
- GUI hiện có MainWindow/sidebar/shared LogPanel và tab Setup mock; các tab còn lại vẫn là placeholder.
- Tab Setup chưa kiểm tra WSL/tools thật, chưa lưu cấu hình thật.
- Test hiện mới cover skeleton, chưa cover core ROM logic.
- Chưa test với ROM thật.
- Chưa hỗ trợ AVB signing/disable phức tạp.
- Chưa hỗ trợ flash thiết bị.
- Chưa đảm bảo boot thành công; mục tiêu MVP chỉ là **verify offline pass**.

### Notes

- Mọi session mới phải đọc:
  - `docs/PRODUCT_SPEC.md`
  - `docs/TASKS.md`
  - `docs/AGENTS.md`
  - `docs/PROJECT_STATE.md`
  - `docs/CHANGELOG.md`
- Không được claim ROM boot OK nếu chưa flash và test boot thật.

---

## [0.0.0] - Initial planning

### Added

- Ý tưởng sản phẩm:
  - GUI Windows cho người dùng chỉnh sửa ROM Rockchip dễ hơn
  - Backend chạy tool Linux qua WSL
  - Tập trung xử lý đúng Android 10/11/12 để tránh treo logo do repack sai

### Technical Notes

- Android 10/11/12 có rủi ro cao vì:
  - `super.img`
  - dynamic partitions
  - AVB/vbmeta
  - permission/SELinux/xattr
  - RKFW wrapper
- Case thực tế đã ghi nhận:
  - Header gốc `H223`
  - Repack có thể ra `H033`
  - Sai header gây `Check Chip Fail`
  - Sai MD5 tail gây `Loading firmware failed`
