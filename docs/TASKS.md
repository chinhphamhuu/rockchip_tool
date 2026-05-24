# TASKS.md

# Rockchip Android ROM Repack GUI — Task Plan

## Quy tắc quản lý task

Mỗi task phải có:

- ID
- Phase
- Status: `TODO`, `DOING`, `REVIEW`, `DONE`, `BLOCKED`
- Owner: `Architect`, `Implementer`, `Reviewer`, `Tester`, `DocKeeper`
- Mục tiêu
- Phạm vi
- File dự kiến sửa
- Acceptance criteria
- Test command / cách test
- Notes

Không được chuyển task sang `DONE` nếu:

- Chưa có test hoặc dry-run phù hợp
- Chưa cập nhật `docs/CHANGELOG.md`
- Chưa cập nhật `docs/PROJECT_STATE.md`
- Chưa ghi reviewer notes

---

## Phase 0 — Bootstrap tài liệu và skeleton

### TASK-0001 — Tạo tài liệu nền dự án

- Status: DONE
- Owner: Architect + DocKeeper
- Mục tiêu:
  - Tạo bộ docs nền để mọi AI agent bám sát dự án.
- Phạm vi:
  - `docs/PRODUCT_SPEC.md`
  - `docs/TASKS.md`
  - `docs/AGENTS.md`
  - `docs/CHANGELOG.md`
  - `docs/PROJECT_STATE.md`
  - `README.md`
- Acceptance criteria:
  - Có mô tả rõ mục tiêu MVP
  - Có stack đã khóa
  - Có kiến trúc module
  - Có quy trình làm việc cho session mới
- Test:
  - Đọc lại docs, không có mâu thuẫn lớn.
- Reviewer notes:
  - Đảm bảo tài liệu không claim ROM boot 100%.

---

### TASK-0002 — Tạo skeleton project

- Status: DONE
- Owner: Implementer
- Mục tiêu:
  - Tạo cây thư mục/source ban đầu.
- File dự kiến:
  - `app.py`
  - `requirements.txt`
  - `config.example.json`
  - `gui/`
  - `core/`
  - `scripts/`
  - `tests/`
- Acceptance criteria:
  - `python app.py` chạy được cửa sổ rỗng hoặc main window cơ bản
  - `pip install -r requirements.txt` thành công
- Test command:
  - `python -m compileall .`
  - `python app.py`
  - `python app.py --smoke-test`
- Notes:
  - Chưa cần xử lý ROM thật.
  - 2026-05-24: Re-created skeleton source because docs marked this task DONE while filesystem was missing `app.py`, `gui/`, `core/`, `scripts/`, and `tests/`.
  - Test pass: `python -m compileall .`, `python -m pytest tests/test_skeleton.py`, `python app.py --smoke-test`.
  - Reviewer notes: PASS. Scope kept to skeleton only; no ROM logic, no GUI subprocess calls, and no hard-coded `lpmake` parameters.

---

### TASK-0003 — Tạo README hướng dẫn chạy ban đầu

- Status: TODO
- Owner: DocKeeper
- Mục tiêu:
  - Hướng dẫn cài Python, PySide6, WSL, Ubuntu, tools.
- File:
  - `README.md`
- Acceptance criteria:
  - Có lệnh cài Python packages
  - Có lệnh cài Ubuntu dependencies
  - Có cảnh báo chưa flash trong MVP
- Test:
  - Người mới đọc có thể hiểu cách chạy app.

---

## Phase 1 — Core foundation

### TASK-0101 — Implement `core/wsl_runner.py`

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Tạo wrapper duy nhất để gọi `wsl.exe`.
- File:
  - `core/wsl_runner.py`
  - `tests/test_wsl_runner.py` nếu có thể mock
- Yêu cầu:
  - Chạy command qua `wsl bash -lc`
  - Hỗ trợ distro tùy chọn
  - Stream log realtime
  - Return exit code
  - Raise lỗi rõ ràng khi command fail
- Acceptance criteria:
  - GUI/core khác không gọi `subprocess` trực tiếp để chạy WSL
  - Có test mock subprocess
- Test:
  - `python -m pytest tests/test_wsl_runner.py`
- Reviewer check:
  - Không hard-code distro
  - Không nuốt lỗi stderr

---

### TASK-0102 — Implement `core/path_utils.py`

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Chuyển path Windows ↔ WSL.
- File:
  - `core/path_utils.py`
  - `tests/test_path_utils.py`
- Cases:
  - `G:\codex\file.img` → `/mnt/g/codex/file.img`
  - `D:\ROM_BOX\abc.apk` → `/mnt/d/ROM_BOX/abc.apk`
  - UNC WSL path nếu cần
- Acceptance criteria:
  - Không làm hỏng dấu cách trong path
  - Có quote an toàn cho bash
- Test:
  - `python -m pytest tests/test_path_utils.py`

---

### TASK-0103 — Implement `core/project_state.py`

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Lưu/truy xuất trạng thái project.
- File:
  - `core/project_state.py`
- State cần lưu:
  - ROM gốc
  - project dir
  - WSL distro
  - tool paths
  - phase đã xong
  - hash ROM gốc
  - output path
  - partition list
  - warnings
- Acceptance criteria:
  - Save/load JSON
  - Có version schema
- Test:
  - Save/load roundtrip

---

### TASK-0104 — Implement logger

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Log ra GUI và file.
- File:
  - `core/logger.py`
- Acceptance criteria:
  - Có levels: INFO/WARN/ERROR/SUCCESS
  - Ghi `logs/session.log`
- Test:
  - Tạo log file thành công

---

### TASK-0105 — Implement tool config

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Quản lý đường dẫn tools.
- File:
  - `core/tool_config.py`
  - `config.example.json`
- Tools:
  - afptool-rs
  - avbtool.py
  - lpunpack
  - lpmake
  - lpdump
  - simg2img
  - img2simg
- Acceptance criteria:
  - Load config
  - Validate tools tồn tại trong WSL
  - Báo thiếu tool rõ ràng

---

## Phase 2 — RKFW / RKAF

### TASK-0201 — Implement RKFW header reader

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Đọc header chip tại offset `0x15`.
- File:
  - `core/rkfw.py`
  - `tests/test_rkfw_md5.py`
- Acceptance criteria:
  - Đọc đúng 4 byte
  - Hiển thị được dạng ASCII như `H223`, `H033`
- Test:
  - Tạo binary fake và kiểm tra offset

---

### TASK-0202 — Implement RKFW MD5 tail verifier

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Kiểm tra 32 byte ASCII MD5 cuối file.
- File:
  - `core/rkfw.py`
  - `tests/test_rkfw_md5.py`
- Logic:
  - body = toàn bộ file trừ 32 byte cuối
  - tail = 32 byte cuối
  - md5(body) == tail
- Acceptance criteria:
  - Trả về body_md5, tail_md5, match
- Test:
  - Fake file có MD5 đúng/sai

---

### TASK-0203 — Implement fix header + MD5

- Status: TODO
- Owner: Implementer
- Mục tiêu:
  - Copy repacked ROM thành final ROM
  - Restore header từ ROM gốc
  - Tính lại MD5 tail
- File:
  - `core/rkfw.py`
  - `scripts/fix_rkfw_header_md5.py`
- Acceptance criteria:
  - Header final giống original
  - MD5 tail match
- Test:
  - Fake file repack có header sai, fix ra đúng

---

### TASK-0204 — Wrapper unpack RKFW/RKAF bằng afptool-rs

- Status: TODO
- Owner: Implementer
- File:
  - `core/rkaf.py`
- Commands:
  - `afptool-rs unpack original.img outer/`
  - `afptool-rs unpack outer/embedded-update.img update/`
- Acceptance criteria:
  - Detect missing `embedded-update.img`
  - Log rõ ràng
- Test:
  - Dry-run command builder
  - ROM thật test thủ công sau

---

## Phase 3 — Super image

### TASK-0301 — Detect sparse/raw super.img

- Status: TODO
- Owner: Implementer
- File:
  - `core/super_image.py`
- Logic:
  - Sparse magic: bytes `3a ff 26 ed`
- Acceptance criteria:
  - Detect đúng sparse/raw
- Test:
  - Fake magic

---

### TASK-0302 — Wrapper simg2img/img2simg

- Status: TODO
- Owner: Implementer
- File:
  - `core/super_image.py`
- Acceptance criteria:
  - Build command đúng
  - Log output
  - Báo lỗi nếu missing input

---

### TASK-0303 — Parse `lpdump`

- Status: TODO
- Owner: Implementer
- File:
  - `core/super_image.py`
  - `scripts/parse_lpdump.py`
  - `tests/test_lpdump_parser.py`
- Cần parse:
  - metadata size
  - metadata slots
  - block device size
  - group name
  - group max size
  - partition names
  - partition sizes
  - attributes readonly
- Acceptance criteria:
  - Không hard-code RK3318
  - Hỗ trợ `_a` và không `_a`
- Test:
  - Sample lpdump text

---

### TASK-0304 — Wrapper `lpunpack`

- Status: TODO
- Owner: Implementer
- File:
  - `core/super_image.py`
- Acceptance criteria:
  - Unpack vào `super/parts`
  - Validate có partition image

---

### TASK-0305 — Build `lpmake` command

- Status: TODO
- Owner: Implementer
- File:
  - `core/super_image.py`
  - `tests/test_command_builder.py`
- Acceptance criteria:
  - Dùng data từ lpdump
  - Update size partition đã resize
  - Kiểm tra tổng size <= group max size
  - Output command preview
- Test:
  - Unit test với sample partitions

---

### TASK-0306 — Verify rebuilt super.img

- Status: TODO
- Owner: Tester
- File:
  - `core/verifier.py`
- Steps:
  - `simg2img`
  - `lpdump`
  - `lpunpack`
  - check file expected
- Acceptance criteria:
  - Fail rõ khi `lpunpack` lỗi

---

## Phase 4 — Editable ROM folder

### TASK-0401 — Extract partition image ra folder staging

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
- Preferred:
  - mount read-only + rsync `-aHAX --numeric-ids`
- Fallback:
  - debugfs dump nếu mount không khả dụng
- Acceptance criteria:
  - Tạo `ROM/product_a` hoặc `ROM/product`
  - Không sửa image gốc
- Test:
  - Dry-run command builder

---

### TASK-0402 — Manifest before

- Status: TODO
- Owner: Implementer
- File:
  - `core/diff_scanner.py`
- Data:
  - path
  - type
  - size
  - mode
  - uid/gid
  - sha256 for file
  - symlink target
- Acceptance criteria:
  - Save JSON manifest

---

### TASK-0403 — Open ROM folder from GUI

- Status: TODO
- Owner: Implementer
- File:
  - `gui/edit_tab.py`
  - `core/path_utils.py`
- Acceptance criteria:
  - Mở Explorer tới `\\wsl$\<distro>\...`

---

### TASK-0404 — Scan diff after user edit

- Status: TODO
- Owner: Implementer
- File:
  - `core/diff_scanner.py`
- Output:
  - added
  - deleted
  - modified
  - type_changed
- Acceptance criteria:
  - GUI hiển thị diff cơ bản
- Test:
  - Temp folder manifest test

---

### TASK-0405 — Risk classifier

- Status: TODO
- Owner: Reviewer
- File:
  - `core/diff_scanner.py`
- Rules:
  - GREEN: product app/priv-app APK
  - YELLOW: build.prop, etc, xóa app
  - RED: vendor/bin, vendor/lib, init, sepolicy, framework, apex
- Acceptance criteria:
  - Mỗi diff có risk level

---

## Phase 5 — Apply changes / resize

### TASK-0501 — Compute required resize

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
- Logic:
  - used_after + reserve
  - round to 1 MiB
  - check group max size
- Acceptance criteria:
  - Không vượt group dynamic partition
  - Có preview trước khi apply

---

### TASK-0502 — Resize ext4 image

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
- Commands:
  - `truncate -s <size> image.img`
  - `resize2fs image.img`
- Acceptance criteria:
  - Chạy `e2fsck` sau resize

---

### TASK-0503 — Apply added files bằng debugfs

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
  - `scripts/debugfs_apply_diff.py`
- Commands:
  - `mkdir`
  - `write`
  - `set_inode_field mode`
  - `ea_set security.selinux`
- Acceptance criteria:
  - Thêm APK vào `/app/AppName/AppName.apk`
  - Permission folder 0755
  - Permission APK 0644
  - SELinux `u:object_r:system_file:s0`

---

### TASK-0504 — Apply deleted files bằng debugfs

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
- Acceptance criteria:
  - Xóa file user đã xóa trong folder staging
  - Cảnh báo nếu xóa file risk RED

---

### TASK-0505 — Apply modified files bằng debugfs

- Status: TODO
- Owner: Implementer
- File:
  - `core/ext4_image.py`
- Acceptance criteria:
  - Replace file text/APK/zip
  - Giữ mode cũ nếu file có trong manifest
  - File mới dùng default rule

---

### TASK-0506 — e2fsck verify

- Status: TODO
- Owner: Tester
- File:
  - `core/ext4_image.py`
- Acceptance criteria:
  - `e2fsck -fy` pass hoặc báo lỗi rõ

---

## Phase 6 — GUI

### TASK-0601 — Main window + tab layout

- Status: REVIEW
- Owner: Implementer
- File:
  - `app.py`
  - `gui/main_window.py`
  - `gui/sidebar.py`
  - `gui/theme.py`
  - `gui/widgets/`
- Acceptance criteria:
  - Có 9 tab MVP
  - Có log panel
- Test command:
  - `python -m compileall app.py gui`
  - `python -m pytest tests/test_skeleton.py`
  - `python app.py --smoke-test`
  - `python app.py` với `ROCKCHIP_GUI_AUTO_EXIT_MS=1000` để xác nhận entrypoint khởi động rồi tự thoát
- Notes:
  - 2026-05-24: Đã tạo theme/style PySide6 dùng chung, MainWindow, Sidebar đủ 9 tab đúng thứ tự, shared LogPanel và các component dùng lại: `StatusBadge`, `ToolPathField`, `StepCard`, `InfoCard`, `PartitionTable`, `DiffTable`, `CommandPreviewBox`.
  - Các tab ngoài Setup chỉ là placeholder để giữ khung điều hướng; chưa implement workflow khác.
  - Reviewer notes: cần review visual trước khi chuyển DONE.

---

### TASK-0602 — Setup tab

- Status: REVIEW
- Owner: Implementer
- File:
  - `gui/setup_tab.py`
  - `gui/widgets/`
- Acceptance criteria:
  - Kiểm tra WSL
  - Kiểm tra tools
  - Hiển thị OK/FAIL
- Test command:
  - `python -m compileall app.py gui`
  - `python app.py --smoke-test`
- Notes:
  - 2026-05-24: Đã implement tab Setup theo `01_setup_environment.png` bằng dữ liệu mock: danh sách WSL/tools, trạng thái OK/cảnh báo, cấu hình đường dẫn công cụ, gợi ý và log realtime mock.
  - GUI chưa gọi subprocess trực tiếp; chưa chạy kiểm tra WSL thật trong task này.
  - Reviewer notes: dừng tại Setup để review trước khi làm tab tiếp theo.

---

### TASK-0603 — Project tab

- Status: TODO
- Owner: Implementer
- File:
  - `gui/project_tab.py`
- Acceptance criteria:
  - Chọn ROM
  - Chọn project dir
  - Tạo project state

---

### TASK-0604 — Unpack tab

- Status: TODO
- Owner: Implementer
- File:
  - `gui/unpack_tab.py`
- Acceptance criteria:
  - Nút từng bước
  - Nút Run All

---

### TASK-0605 — Analyze tab

- Status: TODO
- Owner: Implementer
- File:
  - `gui/analyze_tab.py`
- Acceptance criteria:
  - Hiển thị RKFW/vbmeta/super/partition info

---

### TASK-0606 — Edit tab

- Status: TODO
- Owner: Implementer
- File:
  - `gui/edit_tab.py`
- Acceptance criteria:
  - Extract folder
  - Open folder
  - Scan diff
  - Show risk

---

### TASK-0607 — Apply/Rebuild/Repack/Verify tabs

- Status: TODO
- Owner: Implementer
- File:
  - `gui/rebuild_tab.py`
  - `gui/repack_tab.py`
  - `gui/verify_tab.py`
- Acceptance criteria:
  - Gọi core services
  - Không gọi subprocess trực tiếp

---

## Phase 7 — End-to-end MVP

### TASK-0701 — Dry-run full flow với command preview

- Status: TODO
- Owner: Tester
- Acceptance criteria:
  - Không cần ROM thật vẫn preview được commands
  - Không crash GUI

---

### TASK-0702 — Test với ROM RK3318 Android 11 thật

- Status: TODO
- Owner: Tester
- Acceptance criteria:
  - Unpack pass
  - Add APK pass
  - Rebuild super pass
  - Repack pass
  - Verify offline pass
- Notes:
  - Không claim boot nếu chưa flash

---

### TASK-0703 — Reviewer full audit

- Status: TODO
- Owner: Reviewer
- Checklist:
  - Kiến trúc đúng
  - Không hard-code
  - AVB cảnh báo đúng
  - RKFW MD5 đúng
  - Docs cập nhật
  - Test pass

---

### TASK-0704 — MVP checkpoint

- Status: TODO
- Owner: DocKeeper
- Output:
  - Update README
  - Update CHANGELOG
  - Update PROJECT_STATE
  - Ghi checkpoint message

---

## Backlog sau MVP

### BACKLOG-1001 — Android 7/8/9 non-super image

- Status: TODO
- Notes:
  - Hỗ trợ `system.img`/`vendor.img` riêng

### BACKLOG-1002 — AVB expert mode

- Status: TODO
- Notes:
  - Hỗ trợ disable verification hoặc regenerate vbmeta trong trường hợp hợp lệ

### BACKLOG-1003 — Flash integration

- Status: TODO
- Notes:
  - Chỉ làm sau MVP
  - Có cảnh báo brick
  - Có option dùng RKDevTool ngoài app

### BACKLOG-1004 — UART/ADB boot log helper

- Status: TODO
- Notes:
  - Thu log khi bootloop để debug

### BACKLOG-1005 — Profile chip/ROM

- Status: TODO
- Notes:
  - Profile RK3318/RK3328/RK3568...

### TASK-UI-0001 — Import UI reference

Status: TODO  
Owner: Architect / Implementer

Mục tiêu:
- Thêm thư mục `docs/design/screenshots/`
- Thêm `docs/design/UI_REFERENCE.md`
- Map từng ảnh với từng tab GUI

Acceptance criteria:
- Có đủ 9 ảnh reference
- `UI_REFERENCE.md` mô tả rõ từng màn
- `PRODUCT_SPEC.md` trỏ tới UI reference
- `AGENTS.md` bắt buộc AI đọc UI reference trước khi làm GUI
