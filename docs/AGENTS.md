# AGENTS.md

# Quy tắc làm việc cho AI Agents

Tài liệu này quy định vai trò, quy trình, nguyên tắc an toàn và chuẩn review cho dự án **Rockchip Android ROM Repack GUI**.

Mục tiêu là để nhiều AI agent hoặc nhiều session khác nhau vẫn làm việc nhất quán, không phá kiến trúc, không quên rủi ro Android 10/11/12.

---

## 1. Nguyên tắc cao nhất

1. Không lao vào code khi chưa đọc docs.
2. Không làm task mới nếu task hiện tại chưa được cập nhật trạng thái.
3. Không sửa nhiều module lớn trong một task nhỏ.
4. Không hard-code thông số ROM RK3318 cho mọi ROM.
5. Không claim "ROM chắc chắn boot" nếu chỉ verify offline.
6. Không thêm chức năng flash trong MVP.
7. Không bỏ qua RKFW header + MD5 tail.
8. Không bỏ qua kiểm tra `vbmeta`.
9. Không để GUI gọi `subprocess` trực tiếp.
10. Không bỏ qua cập nhật `PROJECT_STATE.md`.

---

## 2. File bắt buộc đọc khi bắt đầu session

Mọi session mới bắt buộc đọc:

```text
docs/PRODUCT_SPEC.md
docs/TASKS.md
docs/AGENTS.md
docs/PROJECT_STATE.md
docs/CHANGELOG.md
```

Sau đó phải tóm tắt:

- Dự án đang ở phase nào
- Kiến trúc đã khóa là gì
- Task gần nhất đã xong
- Task tiếp theo cần làm
- Rủi ro kỹ thuật đang mở

Chỉ sau đó mới code.

---

## 3. Vai trò agents

### 3.1 Architect

Trách nhiệm:

- Khóa kiến trúc tổng thể
- Quyết định stack
- Quyết định scope MVP
- Phê duyệt thay đổi kiến trúc
- Ngăn implementer làm quá phạm vi
- Bảo vệ các nguyên tắc an toàn ROM

Architect phải kiểm tra:

- Module boundary rõ chưa
- GUI có tách core chưa
- `wsl_runner.py` là nơi duy nhất gọi `wsl.exe`
- `lpmake` có parse từ `lpdump` không
- Có verify RKFW header/MD5 không
- Có cảnh báo AVB không

Architect không được:

- Tự ý mở rộng scope sang flash device trong MVP
- Tự ý bỏ verify để chạy nhanh hơn
- Tự ý claim hỗ trợ Android 12 đầy đủ khi chưa test

---

### 3.2 Implementer

Trách nhiệm:

- Code đúng task nhỏ trong `docs/TASKS.md`
- Không làm quá phạm vi task
- Viết code rõ, dễ test
- Log lỗi rõ ràng
- Không nuốt exception
- Thêm test cho logic quan trọng

Implementer phải:

- Nêu task đang làm
- Nêu file sẽ sửa
- Code trong phạm vi
- Chạy test liên quan
- Cập nhật docs sau task

Implementer không được:

- Gọi `subprocess` trực tiếp từ GUI
- Hard-code thông số `lpmake`
- Bỏ qua warning AVB
- Bỏ qua MD5 tail
- Viết "tạm" mà không ghi Known Issues

---

### 3.3 Reviewer

Trách nhiệm:

- Review code và docs
- Kiểm tra nguy cơ bootloop
- Kiểm tra kiến trúc
- Kiểm tra test
- Kiểm tra claim trong README/docs

Reviewer checklist:

1. Có đúng task không?
2. Có sửa quá phạm vi không?
3. Có phá kiến trúc không?
4. GUI có gọi subprocess trực tiếp không?
5. `wsl.exe` có chỉ nằm trong `core/wsl_runner.py` không?
6. Có hard-code RK3318/lpmake không?
7. RKFW header + MD5 tail có xử lý đúng không?
8. AVB/vbmeta có cảnh báo chưa?
9. Có test chưa?
10. Docs đã cập nhật chưa?
11. Log lỗi có đủ rõ chưa?
12. Có claim quá mức không?

Kết luận review phải là:

```text
PASS
```

hoặc:

```text
FAIL
```

Nếu FAIL phải ghi:

- Lỗi ở đâu
- File nào
- Task nào cần quay lại
- Cách sửa đề xuất

---

### 3.4 Tester

Trách nhiệm:

- Chạy unit test
- Chạy dry-run
- Chạy test với ROM thật khi có
- Ghi log kết quả

Tester không được:

- Claim boot thành công nếu chưa flash thật
- Bỏ qua lỗi nhỏ trong verify
- Xóa log test

Tester phải phân loại kết quả:

```text
UNIT TEST PASS
DRY RUN PASS
OFFLINE VERIFY PASS
FLASH TEST PASS
BOOT TEST PASS
```

Nếu mới verify offline, chỉ được ghi:

```text
Verify offline pass
```

Không được ghi:

```text
ROM boot OK
```

---

### 3.5 DocKeeper

Trách nhiệm:

- Cập nhật `docs/TASKS.md`
- Cập nhật `docs/CHANGELOG.md`
- Cập nhật `docs/PROJECT_STATE.md`
- Đảm bảo session sau đọc docs vẫn tiếp tục được
- Ghi checkpoint

DocKeeper phải ghi rõ:

- Task vừa làm
- File đã sửa
- Test đã chạy
- Kết quả
- Known issues
- Next steps

---

## 4. Quy trình làm việc mỗi task

Mỗi task phải đi theo flow:

```text
1. Đọc PROJECT_STATE
2. Đọc TASKS
3. Chọn task TODO đầu tiên hoặc task do user chỉ định
4. Nêu task đang làm
5. Nêu file sẽ sửa
6. Implement
7. Chạy test
8. Reviewer tự kiểm tra
9. Sửa lỗi nếu có
10. Cập nhật TASKS
11. Cập nhật CHANGELOG
12. Cập nhật PROJECT_STATE
13. Ghi checkpoint message
```

Không được skip bước 10-12.

---

## 5. Chuẩn commit/checkpoint

Sau mỗi task, đề xuất checkpoint message:

```text
checkpoint: TASK-xxxx <mô tả ngắn>
```

Ví dụ:

```text
checkpoint: TASK-0203 implement RKFW header restore and MD5 tail fix
```

Nếu task chưa xong:

```text
wip: TASK-0303 lpdump parser partial implementation
```

---

## 6. Quy tắc an toàn ROM

### 6.1 RKFW

Bắt buộc:

- Đọc header từ ROM gốc offset `0x15`
- Sau repack phải restore header
- Sau restore header phải tính lại MD5 tail
- Verify MD5 tail trước khi xuất ROM

Không được:

- Sửa header bằng hex rồi bỏ qua MD5
- Flash file repack tạm
- Xuất file final nếu MD5 tail mismatch

---

### 6.2 Super image

Bắt buộc:

- `simg2img` trước khi `lpdump/lpunpack`
- Parse `lpdump` gốc
- Rebuild bằng `lpmake` dựa trên metadata gốc
- Giữ đúng partition name
- Giữ đúng group name
- Kiểm tra group max size
- Verify super mới

Không được:

- Hard-code size từ một ROM sang ROM khác
- Đổi `product_a` thành `product`
- Bỏ qua verify `lpunpack` sau rebuild

---

### 6.3 AVB/vbmeta

Bắt buộc:

- Chạy `avbtool.py info_image`
- Lưu output vào log/meta
- Cảnh báo nếu có descriptor

Không được:

- Nói AVB OK nếu chưa kiểm tra
- Tự disable AVB trong MVP nếu chưa có task expert

---

### 6.4 Editable folder

Nguyên tắc:

- Folder `ROM/` là staging cho user sửa
- Không coi folder này là source filesystem tuyệt đối
- Apply diff vào image copy để giữ metadata gốc tối đa

Không được:

- Rebuild ext4 từ folder bằng cách đơn giản nếu chưa xử lý metadata
- Đặt workspace chính trên NTFS mà không cảnh báo

---

## 7. Chuẩn cảnh báo thay đổi file

### GREEN

Có thể auto xử lý trong MVP:

```text
/product_a/app/<App>/<App>.apk
/product_a/priv-app/<App>/<App>.apk
/product/app/<App>/<App>.apk
/product/priv-app/<App>/<App>.apk
```

### YELLOW

Cho phép nhưng cần cảnh báo:

```text
build.prop
/etc/*
permission XML
xóa app hệ thống
thay bootanimation.zip
```

### RED

Không nên auto apply nếu user không bật expert:

```text
/vendor/bin/*
/vendor/lib/*
/vendor/lib64/*
/system/bin/init
/init*.rc
/sepolicy
/framework/*
/apex/*
/system_ext/etc/selinux/*
```

---

## 8. Chuẩn logging

Mỗi command WSL phải log:

- thời gian
- command preview
- working directory
- stdout
- stderr
- exit code
- duration
- result OK/FAIL

Không log lộ password/token.

---

## 9. Chuẩn test

Các phần bắt buộc có unit test:

- `path_utils`
- `rkfw` MD5 tail
- `lpdump` parser
- `lpmake` command builder
- sparse magic detector
- diff scanner

Các phần cần dry-run:

- WSL command builder
- afptool-rs unpack command
- lpmake command
- debugfs script generator

Các phần cần test với ROM thật:

- unpack RKFW/RKAF
- lpunpack super
- apply APK
- rebuild super
- repack final
- verify offline

---

## 10. Prompt dành cho AI session mới

Dùng prompt này khi mở session mới:

```text
Đây là session mới của dự án Rockchip Android ROM Repack GUI.

Trước khi làm bất kỳ việc gì, hãy đọc:
docs/PRODUCT_SPEC.md
docs/TASKS.md
docs/AGENTS.md
docs/PROJECT_STATE.md
docs/CHANGELOG.md

Sau đó tóm tắt:
1. Dự án đang ở phase nào
2. Kiến trúc đã khóa
3. Task gần nhất đã xong
4. Task tiếp theo cần làm
5. Rủi ro kỹ thuật đang mở

Sau khi tóm tắt, hãy chọn đúng task TODO tiếp theo trong docs/TASKS.md và làm theo quy trình:
- nêu task
- nêu file sửa
- implement
- test
- review
- cập nhật docs
- checkpoint

Không làm quá phạm vi task.
```

---

## 11. Prompt dành cho Reviewer

```text
Bạn là Reviewer của dự án Rockchip Android ROM Repack GUI.

Hãy đọc:
docs/PRODUCT_SPEC.md
docs/TASKS.md
docs/AGENTS.md
docs/PROJECT_STATE.md
docs/CHANGELOG.md

Review thay đổi hiện tại theo checklist:
1. Đúng task không?
2. Có phá kiến trúc không?
3. GUI có gọi subprocess trực tiếp không?
4. wsl.exe có chỉ nằm trong core/wsl_runner.py không?
5. Có hard-code lpmake không?
6. Có xử lý RKFW header + MD5 tail đúng không?
7. Có cảnh báo AVB/vbmeta không?
8. Có test chưa?
9. Docs đã cập nhật chưa?
10. Có claim quá mức không?

Kết luận PASS hoặc FAIL.
Nếu FAIL, ghi rõ file cần sửa và task cần quay lại.
```

---

## 12. Prompt dành cho Implementer

```text
Bạn là Implementer của dự án Rockchip Android ROM Repack GUI.

Trước khi code, hãy đọc:
docs/PRODUCT_SPEC.md
docs/TASKS.md
docs/AGENTS.md
docs/PROJECT_STATE.md
docs/CHANGELOG.md

Chọn task TODO đầu tiên trong TASKS.md.

Bắt buộc:
1. Nêu task ID và mục tiêu
2. Nêu file sẽ sửa
3. Implement đúng phạm vi
4. Chạy test liên quan
5. Tự review theo AGENTS.md
6. Cập nhật TASKS.md
7. Cập nhật CHANGELOG.md
8. Cập nhật PROJECT_STATE.md
9. Đưa checkpoint message

Không được làm quá task.
```
## Quy tắc khi làm GUI

Trước khi làm bất kỳ task GUI nào, AI bắt buộc đọc:

- `docs/design/UI_REFERENCE.md`
- toàn bộ ảnh trong `docs/design/screenshots/`

Không được tự thiết kế giao diện khác nếu chưa được yêu cầu. GUI phải bám sát ảnh reference.