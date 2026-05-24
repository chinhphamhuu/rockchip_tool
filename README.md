# Rockchip Android ROM Repack GUI

GUI Windows cho việc unpack, chỉnh sửa và repack ROM Android box Rockchip.

MVP tập trung:

- RK3318 Android 11
- ROM Rockchip `update.img`
- Backend chạy qua WSL Ubuntu
- Xử lý `super.img` dynamic partition
- Cho user chỉnh folder ROM
- Apply diff vào image
- Rebuild `super.img`
- Repack ROM
- Fix RKFW header + MD5 tail
- Verify offline

## Cảnh báo

Tool này phục vụ chỉnh sửa ROM. Flash sai ROM có thể làm box treo logo hoặc brick.

MVP không tích hợp flash thiết bị. Sau khi tạo ROM final, người dùng tự flash bằng RKDevTool/AndroidTool.

Không được claim ROM boot OK nếu chưa flash và test boot thật.

## Tài liệu quan trọng

Đọc theo thứ tự:

1. `docs/PRODUCT_SPEC.md`
2. `docs/TASKS.md`
3. `docs/AGENTS.md`
4. `docs/PROJECT_STATE.md`
5. `docs/CHANGELOG.md`

## Stack

- Python 3.11+
- PySide6
- WSL Ubuntu
- afptool-rs
- simg2img/img2simg
- lpunpack/lpmake/lpdump
- debugfs/e2fsck/resize2fs
- avbtool.py

## Cài dependency Python

```bash
pip install -r requirements.txt
```

## Cài dependency Ubuntu WSL

```bash
sudo apt update
sudo apt install -y e2fsprogs android-sdk-libsparse-utils python3 file coreutils rsync
```

## Chạy app

```bash
python app.py
```

## Quy trình AI agents

Mọi AI session mới phải đọc docs trước khi code.

Không được bỏ qua:

- RKFW header offset `0x15`
- RKFW 32 byte MD5 tail
- `vbmeta` check
- `lpdump` parse
- `lpmake` không hard-code
- verify offline
