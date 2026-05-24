# UI Reference - Rockchip Android ROM Repack GUI

Các ảnh trong thư mục `docs/design/screenshots/` là chuẩn giao diện cho MVP. AI agent phải đọc file này trước khi làm bất kỳ task GUI nào.

## Quy tắc chung

- Giữ style Windows 11: nền sáng, sidebar trái, card bo góc, màu chủ đạo xanh dương, trạng thái OK màu xanh lá, cảnh báo màu vàng/cam, lỗi màu đỏ.
- Layout cố định: sidebar trái + vùng nội dung chính + log realtime ở dưới.
- GUI dùng PySide6. Không gọi subprocess trực tiếp trong GUI. Mọi lệnh WSL đi qua `core/wsl_runner.py`.
- Text giao diện bằng tiếng Việt. Tên module/code bằng tiếng Anh.
- Ảnh là reference về bố cục và UX, không phải ảnh để copy pixel 100%. Nhưng vị trí tab, chức năng, trạng thái, màu, luồng thao tác phải bám sát.

## Mapping ảnh theo tab

| File | Tab | Mục tiêu màn hình |
|---|---|---|
| `01_setup_environment.png` | Setup | Kiểm tra WSL, Ubuntu, tools và cấu hình đường dẫn |
| `02_project_create.png` | Project | Chọn ROM gốc, workspace, output, tạo project và backup |
| `03_unpack_rom.png` | Unpack | Luồng unpack RKFW/RKAF/super/lpunpack theo từng bước |
| `04_analyze_rom.png` | Analyze | Dashboard phân tích header, MD5 tail, vbmeta, super, partition |
| `05_edit_rom_folder.png` | Edit ROM Folder | Mở thư mục editable/staging và scan thay đổi |
| `06_apply_changes_resize.png` | Apply Changes | Xem diff, auto permission/SELinux, resize, e2fsck |
| `07_rebuild_super.png` | Rebuild Super | Parse lpdump, tạo lệnh lpmake, rebuild và verify super.img |
| `08_repack_rom.png` | Repack | Pack RKAF/RKFW, restore H223, tính lại MD5 tail |
| `09_verify_final.png` | Verify | Verify offline ROM final, xuất báo cáo và mở output |

## Sidebar bắt buộc

Thứ tự tab cố định:

1. Setup
2. Project
3. Unpack
4. Analyze
5. Edit ROM Folder
6. Apply Changes
7. Rebuild Super
8. Repack
9. Verify

## Khu vực log realtime

Mỗi tab phải có vùng log dưới cùng hoặc dùng shared log widget. Log cần hiển thị:

- timestamp
- bước đang chạy
- command ngắn gọn
- trạng thái OK/WARN/ERROR
- lỗi stderr nếu có

## Trạng thái màu

- OK / Đã xong: xanh lá
- Đang chạy: xanh dương
- Chờ: xám
- Cảnh báo / Chưa cấu hình: vàng/cam
- Lỗi: đỏ

## Ghi chú quan trọng

- Không tích hợp flash thiết bị trong MVP.
- Verify final chỉ được ghi là `verify offline pass`, không claim boot thành công.
- Bước Repack bắt buộc hiển thị rõ: Header gốc H223, Header repack H033, Header sau khi fix H223, MD5 tail khớp.
- Bước Analyze bắt buộc có vbmeta info và cảnh báo AVB.
- Bước Rebuild Super bắt buộc parse `lpdump`, không hard-code thông số lpmake.
