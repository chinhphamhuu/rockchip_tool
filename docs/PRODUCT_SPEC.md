# PRODUCT_SPEC.md

# Rockchip Android ROM Repack GUI — Product Specification

## 1. Mục tiêu sản phẩm

**Rockchip Android ROM Repack GUI** là công cụ GUI chạy trên Windows, giúp người dùng unpack, chỉnh sửa và repack ROM Android TV box dùng chip Rockchip.

MVP tập trung vào:

- Chip mục tiêu ban đầu: **RK3318**
- Android mục tiêu ban đầu: **Android 11**
- ROM mục tiêu ban đầu: **Rockchip `update.img`**
- Cách xử lý chính: GUI Windows gọi lệnh Linux qua **WSL Ubuntu**
- Chức năng MVP quan trọng nhất: unpack ROM → cho người dùng chỉnh sửa thư mục ROM → apply thay đổi → rebuild `super.img` → repack `update.img` → fix RKFW header/MD5 → verify offline

Sau MVP, mở rộng cho:

- RK3328
- RK3228 / RK3229
- RK3568
- RK3399
- Android 7 / 8 / 9 dạng partition truyền thống
- Android 10 / 11 / 12 dạng `super.img` dynamic partitions

---

## 2. Vấn đề cần giải quyết

Người dùng thường muốn sửa ROM Android box Rockchip, ví dụ:

- Thêm APK vào `/product/app`
- Thêm APK vào `/product/priv-app`
- Xóa app rác trong ROM
- Sửa `build.prop`
- Thay `bootanimation.zip`
- Thay file cấu hình
- Chỉnh sửa file trong `product`, `system`, `vendor`, `odm`, `system_ext`

Với Android 7/8/9, nhiều ROM còn có `system.img`, `vendor.img` riêng, quy trình tương đối dễ.

Với Android 10/11/12, ROM thường dùng:

- `super.img`
- dynamic partitions
- `vbmeta.img`
- AVB / dm-verity
- system-as-root
- SELinux context
- Linux permission, owner/group
- symlink, xattr, file capabilities

Vì vậy Android 10/11/12 rất dễ bị:

- treo logo
- bootloop
- RKDevTool báo `Check Chip Fail`
- RKDevTool báo `Loading firmware failed`
- flash được nhưng không boot
- mount partition lỗi
- app không được scan
- system crash vì sai permission hoặc SELinux

Đặc biệt với Rockchip, lỗi có thể xảy ra dù **chưa chỉnh sửa gì**, chỉ unpack rồi repack.

---

## 3. Kiến thức kỹ thuật bắt buộc

### 3.1 Cấu trúc ROM Rockchip `update.img`

ROM Rockchip thường có nhiều lớp:

```text
update.img
└── RKFW wrapper
    ├── BOOT
    └── embedded-update.img
        └── RKAF package
            ├── package-file
            ├── Image/
            │   ├── super.img
            │   ├── vbmeta.img
            │   ├── boot.img
            │   ├── dtbo.img
            │   ├── recovery.img
            │   ├── uboot.img
            │   ├── trust.img
            │   ├── parameter.txt
            │   └── ...
            └── partition-metadata / metadata khác
```

MVP phải hiểu và xử lý đúng 2 lớp:

1. Lớp ngoài **RKFW**
2. Lớp trong **RKAF**

Không được coi `update.img` là file ZIP hoặc image thô.

---

### 3.2 RKFW header và MD5 tail

Trong case thực tế đã phân tích:

- ROM gốc RK3318 Android 11 có RKFW chip header tại offset `0x15`
- Header gốc là:

```text
H223
```

- Khi repack bằng `afptool-rs`, tool có thể tạo ra:

```text
H033
```

Hậu quả:

```text
RKDevTool: Check Chip Fail
```

Nếu sửa thủ công `H033` về `H223` nhưng không tính lại MD5 cuối file:

```text
RKDevTool: Loading firmware failed
```

Quy tắc bắt buộc:

- Đọc 4 byte header từ ROM gốc tại offset `0x15`
- Sau khi repack RKFW, ghi lại đúng 4 byte này vào ROM final
- RKFW có **32 byte ASCII MD5 cuối file**
- MD5 này là MD5 của toàn bộ file, trừ 32 byte cuối
- Sau mọi thay đổi ở ROM final, phải tính lại MD5 body và ghi vào 32 byte cuối

Các hàm bắt buộc trong `core/rkfw.py`:

```text
read_chip_header(path)
write_chip_header(path, header)
compute_body_md5(path)
read_tail_md5(path)
verify_tail_md5(path)
fix_header_and_md5(original_rom, repacked_rom, output_rom)
```

---

### 3.3 Android 10/11/12 và `super.img`

Android 10 trở lên thường dùng dynamic partitions.

Bên trong `super.img` có thể có:

```text
system
vendor
product
odm
system_ext
```

hoặc với ROM A/B:

```text
system_a
vendor_a
product_a
odm_a
system_ext_a
```

MVP phải giữ nguyên tên partition gốc.

Ví dụ nếu ROM gốc có:

```text
product_a
system_a
vendor_a
odm_a
system_ext_a
```

thì khi build lại bằng `lpmake`, bắt buộc vẫn dùng đúng tên:

```text
product_a
system_a
vendor_a
odm_a
system_ext_a
```

Không được tự đổi thành:

```text
product
system
vendor
odm
system_ext
```

Sai tên partition có thể làm Android không mount được và treo logo.

---

### 3.4 `lpdump`, `lpunpack`, `lpmake`

Quy trình chuẩn:

```text
simg2img super.img super.raw.img
lpdump super.raw.img > lpdump_original.txt
lpunpack super.raw.img parts/
```

Sau khi sửa partition, build lại:

```text
lpmake \
  --metadata-size <từ lpdump> \
  --metadata-slots <từ lpdump> \
  --device-size <từ lpdump> \
  --block-size 4096 \
  --alignment <từ lpdump hoặc mặc định an toàn> \
  --group <group_name>:<group_size> \
  --partition <name>:readonly:<size>:<group_name> \
  --image <name>=<image_path> \
  --sparse \
  --output super.img
```

Nguyên tắc:

- Không hard-code thông số cho mọi ROM
- Bắt buộc parse từ `lpdump` gốc
- Bắt buộc kiểm tra tổng partition size không vượt group size
- Bắt buộc verify `super.img` sau khi build bằng `simg2img`, `lpdump`, `lpunpack`

---

### 3.5 AVB / vbmeta

Trước khi sửa ROM, phải chạy:

```bash
python3 avbtool.py info_image --image vbmeta.img
```

Trường hợp an toàn tương đối:

```text
Algorithm: NONE
Flags: 2
Descriptors: none
```

Nếu thấy:

```text
Hash descriptor
Hashtree descriptor
Partition Name: system/product/vendor...
```

thì ROM có AVB ràng buộc partition. MVP phải cảnh báo đỏ:

```text
ROM có AVB descriptors. Repack partition có thể bootloop nếu không xử lý AVB.
MVP chưa hỗ trợ ký lại AVB phức tạp.
```

MVP có thể cho expert tiếp tục, nhưng không được claim ROM sẽ boot.

---

### 3.6 Permission, owner, SELinux, xattr

Không được coi thư mục ROM là folder Windows bình thường.

File Android system cần:

- Linux permission
- owner/group
- SELinux context
- xattr
- symlink
- hardlink
- đôi khi có capabilities

Với file mới thêm thông thường:

```text
file: 0644
folder: 0755
owner: root:root
SELinux: u:object_r:system_file:s0
```

Với APK:

```text
/product_a/app/AppName/AppName.apk
/product_a/priv-app/AppName/AppName.apk
```

quy tắc mặc định:

```text
folder: 0755 root:root u:object_r:system_file:s0
apk:    0644 root:root u:object_r:system_file:s0
```

---

## 4. Stack kỹ thuật đã khóa

### 4.1 GUI

- Python 3.11+
- PySide6

### 4.2 Backend

- WSL Ubuntu qua `wsl.exe`
- Không xử lý ext4 trực tiếp bằng Windows API

### 4.3 Tools Linux

Bắt buộc hỗ trợ cấu hình đường dẫn cho:

```text
afptool-rs
simg2img
img2simg
lpunpack
lpmake
lpdump
debugfs
e2fsck
resize2fs
dumpe2fs
avbtool.py
python3
file
sha256sum
md5sum
rsync
mount
umount
```

Package Ubuntu gợi ý:

```bash
sudo apt update
sudo apt install -y e2fsprogs android-sdk-libsparse-utils python3 file coreutils rsync
```

### 4.4 Workspace

Ưu tiên workspace nằm trong filesystem Linux WSL:

```text
~/rockchip_rom_gui/projects/<project_name>/
```

GUI Windows mở Explorer tới:

```text
\\wsl$\Ubuntu-24.04\home\<user>\rockchip_rom_gui\projects\<project_name>\ROM
```

Không nên dùng ổ NTFS như `D:\` hoặc `G:\` làm workspace chính cho filesystem Android, vì dễ mất metadata Linux.

---

## 5. Kiến trúc module đã khóa

Cấu trúc project:

```text
rockchip-rom-repack-gui/
├── app.py
├── requirements.txt
├── README.md
├── config.example.json
├── docs/
│   ├── PRODUCT_SPEC.md
│   ├── TASKS.md
│   ├── AGENTS.md
│   ├── CHANGELOG.md
│   └── PROJECT_STATE.md
├── gui/
│   ├── main_window.py
│   ├── setup_tab.py
│   ├── project_tab.py
│   ├── unpack_tab.py
│   ├── analyze_tab.py
│   ├── edit_tab.py
│   ├── rebuild_tab.py
│   ├── repack_tab.py
│   ├── verify_tab.py
│   └── widgets/
├── core/
│   ├── wsl_runner.py
│   ├── path_utils.py
│   ├── project_state.py
│   ├── tool_config.py
│   ├── rkfw.py
│   ├── rkaf.py
│   ├── super_image.py
│   ├── ext4_image.py
│   ├── diff_scanner.py
│   ├── avb.py
│   ├── verifier.py
│   └── logger.py
├── scripts/
│   ├── fix_rkfw_header_md5.py
│   ├── verify_rkfw_image.py
│   ├── parse_lpdump.py
│   └── debugfs_apply_diff.py
└── tests/
    ├── test_path_utils.py
    ├── test_rkfw_md5.py
    ├── test_lpdump_parser.py
    └── test_command_builder.py
```

Quy tắc kiến trúc:

- GUI không gọi `subprocess` trực tiếp
- `wsl.exe` chỉ được gọi trong `core/wsl_runner.py`
- GUI chỉ gọi service trong `core/`
- Mọi thao tác nguy hiểm phải có verify
- Mọi task code phải có test hoặc dry-run
- Không hard-code thông số `lpmake` cho mọi ROM
- Không tích hợp flash thiết bị trong MVP

---

## 6. Luồng xử lý MVP chi tiết

### 6.1 Tạo project

Input:

```text
ROM gốc update.img
Tên project
Output name
Đường dẫn tools
WSL distro
```

App tạo:

```text
project/
├── input/
│   └── original.img
├── outer/
├── update/
├── super/
│   ├── super.raw.img
│   └── parts/
├── ROM/
│   ├── product_a/
│   ├── system_a/
│   ├── vendor_a/
│   ├── odm_a/
│   └── system_ext_a/
├── modified/
├── final/
├── logs/
└── meta/
```

Lưu:

```text
meta/project_state.json
meta/original_hashes.sha256
```

---

### 6.2 Unpack

Lệnh logic:

```bash
afptool-rs unpack input/original.img outer/
afptool-rs unpack outer/embedded-update.img update/
simg2img update/Image/super.img super/super.raw.img
lpdump super/super.raw.img > meta/lpdump_original.txt
lpunpack super/super.raw.img super/parts/
```

---

### 6.3 Analyze

App phân tích:

- RKFW magic
- RKFW chip header tại offset `0x15`
- RKFW MD5 tail
- RKAF package
- `vbmeta.img`
- `super.img` sparse/raw
- dynamic partition list
- group name/group size
- partition sizes
- ext4 free space từng partition

---

### 6.4 Extract editable ROM folder

MVP khuyến nghị:

- Thư mục `ROM/` chỉ là staging cho user sửa
- Image gốc trong `super/parts/*.img` vẫn được giữ
- Sau khi user sửa folder, app scan diff rồi apply diff vào image copy

Extract bằng mount read-only + rsync nếu có quyền sudo:

```bash
sudo mount -o loop,ro super/parts/product_a.img mount/product_a
sudo rsync -aHAX --numeric-ids mount/product_a/ ROM/product_a/
sudo umount mount/product_a
```

Fallback nếu mount khó trong WSL:

- dùng `debugfs dump`
- hoặc helper script đọc file từ ext4 image
- ghi rõ trong docs nếu fallback còn hạn chế

---

### 6.5 User chỉnh sửa

GUI có nút:

```text
Mở thư mục ROM
```

Mở:

```text
\\wsl$\<Distro>\home\<user>\rockchip_rom_gui\projects\<project>\ROM
```

User có thể:

- thêm APK
- xóa APK
- sửa file text
- thay bootanimation
- chỉnh file trong product/system/vendor

---

### 6.6 Scan diff

App tạo manifest trước và sau.

Diff categories:

```text
ADDED
DELETED
MODIFIED
TYPE_CHANGED
SYMLINK_CHANGED
PERMISSION_CHANGED
```

Hiển thị mức rủi ro:

```text
GREEN: thêm APK vào product_a/app hoặc product_a/priv-app
YELLOW: sửa build.prop, sửa /etc, xóa app hệ thống
RED: sửa vendor/bin, vendor/lib, init, sepolicy, framework, apex
```

---

### 6.7 Apply changes

MVP dùng hướng an toàn:

```text
folder ROM là staging
apply diff vào image copy bằng debugfs
```

Quy trình:

1. Copy partition image gốc sang `modified/parts/`
2. Tính dung lượng cần thêm
3. Resize image nếu cần:

```bash
truncate -s <new_size> modified/parts/product_a.img
resize2fs modified/parts/product_a.img
```

4. Dùng `debugfs -w` để:

- mkdir
- write file
- rm file
- set mode
- set SELinux xattr

5. Chạy:

```bash
e2fsck -fy modified/parts/product_a.img
```

---

### 6.8 Rebuild `super.img`

Build command từ `lpdump_original.txt`.

Bắt buộc:

- giữ đúng partition name
- giữ đúng group name
- giữ đúng metadata size
- giữ đúng metadata slots
- giữ đúng device size
- update size partition đã resize
- kiểm tra tổng size <= group max size

Sau build:

```bash
simg2img modified/Image/super.img modified/super.raw.img
lpdump modified/super.raw.img > meta/lpdump_modified.txt
lpunpack modified/super.raw.img modified/super_check/
```

Verify file user thêm còn tồn tại trong partition check.

---

### 6.9 Repack RKAF/RKFW

Repack RKAF:

```bash
afptool-rs pack-rkaf modified/update modified/embedded-update.img --model <model> --manufacturer <manufacturer>
```

Repack RKFW:

```bash
afptool-rs pack-rkfw modified/outer modified/tmp.img --chip <chip_family> --version <version> --timestamp <timestamp> --code <code>
```

Sau đó bắt buộc:

```text
fix_header_and_md5(original.img, tmp.img, final.img)
```

---

### 6.10 Verify final

Verify bắt buộc:

- RKFW header giống ROM gốc
- RKFW MD5 tail match
- unpack lại RKFW được
- unpack lại RKAF được
- `super.img` unpack lại được
- file thay đổi còn tồn tại
- `vbmeta.img` không đổi ngoài ý muốn
- SHA256 final được ghi log

Chỉ khi pass mới hiển thị:

```text
Verify offline pass. ROM final có thể thử flash bằng RKDevTool.
```

Không được hiển thị:

```text
ROM chắc chắn boot thành công
```

nếu chưa flash thật.

---

## 7. GUI MVP

Tabs:

1. **Setup**
2. **Project**
3. **Unpack**
4. **Analyze**
5. **Edit ROM Folder**
6. **Apply Changes / Resize**
7. **Rebuild Super**
8. **Repack**
9. **Verify**

Yêu cầu GUI:

- Log realtime
- Mỗi bước có nút riêng
- Có nút `Run All` cho từng phase
- Có status OK/FAIL/WARN
- Có hộp hiển thị lệnh sẽ chạy
- Có cảnh báo trước thao tác nguy hiểm
- Có lưu project state

---

## 8. Scope MVP

MVP phải làm được:

- Chạy GUI bằng `python app.py`
- Kiểm tra WSL/tools
- Tạo project
- Unpack RKFW/RKAF
- Convert/unpack `super.img`
- Analyze `vbmeta`
- Extract editable folder
- User thêm APK vào `product_a/app` hoặc `product/app`
- Scan diff
- Apply diff vào image bằng debugfs
- Resize partition nếu thiếu dung lượng
- Rebuild `super.img`
- Repack RKAF/RKFW
- Fix RKFW header + MD5 tail
- Verify final ROM offline

---

## 9. Out of scope MVP

Không làm trong MVP:

- Flash thiết bị
- Tự vào Maskrom/Loader
- Tự chọn ROM đúng theo board
- Ký lại AVB phức tạp
- Patch boot.img Magisk
- Sửa kernel/dtb
- Tự deodex framework
- Tự sửa SELinux policy
- Cam kết ROM boot 100%
- Hỗ trợ đầy đủ mọi chip/Android ngay bản đầu

---

## 10. Rủi ro kỹ thuật

Rủi ro cao:

- Sai `lpmake` làm treo logo
- Sai `vbmeta` làm bootloop
- Sai header RKFW làm RKDevTool báo `Check Chip Fail`
- Sai MD5 tail làm `Loading firmware failed`
- Mất SELinux/xattr làm Android không mount hoặc app không chạy
- User xóa nhầm file boot-critical
- ROM không đúng phần cứng box
- Partition group không đủ dung lượng để resize

Cách giảm rủi ro:

- Verify offline nhiều lớp
- Không hard-code
- Cảnh báo AVB
- Cảnh báo thay đổi đỏ
- Không flash trong MVP
- Giữ backup ROM gốc
- Log mọi lệnh
- Cho reviewer kiểm tra trước khi claim DONE

---

## 11. Definition of Done cho sản phẩm MVP

MVP hoàn thành khi:

- App chạy trên Windows
- WSL runner hoạt động
- Setup kiểm tra được tools
- Project tạo được workspace
- Unpack ROM được đến partitions
- Analyze hiển thị RKFW/vbmeta/super info
- Extract folder cho user sửa
- Scan diff được file user thêm
- Apply diff vào `product_a.img` hoặc `product.img`
- Resize nếu thiếu dung lượng
- Rebuild `super.img`
- Repack ROM final
- Fix header + MD5 tail
- Verify offline pass
- Docs cập nhật đầy đủ
- Unit tests quan trọng pass

---

## 12. Roadmap

### MVP 1
- RK3318 Android 11
- Thêm APK vào product
- Repack/verify offline

### MVP 2
- Xóa app product
- Sửa `build.prop`
- Thay `bootanimation.zip`
- UI diff tốt hơn

### MVP 3
- Hỗ trợ Android 7/8/9 partition truyền thống
- Hỗ trợ ROM không A/B

### MVP 4
- Expert mode AVB
- Cảnh báo file_contexts/fs_config
- Tích hợp report log boot từ UART/ADB

### MVP 5
- Hỗ trợ nhiều chip Rockchip hơn
- Template profile theo chip/ROM

## UI Reference

Toàn bộ giao diện MVP phải bám theo tài liệu:

- `docs/design/UI_REFERENCE.md`
- `docs/design/screenshots/01_setup_environment.png`
- `docs/design/screenshots/02_project_create.png`
- `docs/design/screenshots/03_unpack_rom.png`
- `docs/design/screenshots/04_analyze_rom.png`
- `docs/design/screenshots/05_edit_rom_folder.png`
- `docs/design/screenshots/06_apply_changes_resize.png`
- `docs/design/screenshots/07_rebuild_super.png`
- `docs/design/screenshots/08_repack_rom.png`
- `docs/design/screenshots/09_verify_final.png`

Ảnh là chuẩn về bố cục, màu, thứ tự tab, cách hiển thị trạng thái, log realtime và luồng thao tác. Không cần copy pixel 100%, nhưng UX phải bám sát.