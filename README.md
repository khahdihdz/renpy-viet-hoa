# Ren'Py Việt Hóa AI + Menu Cheat

Trang web tự động việt hóa game Ren'Py bằng AI và sinh menu cheat, kèm quy trình biên dịch `.rpy` → `.rpyc`.

## Nội dung
- `index.html` — công cụ web (trích chuỗi → AI dịch → nhận diện tài nguyên → sinh file dịch + menu cheat → nhúng APK).
- `compile/` — các file `.rpy` của bản mod Evermore (dịch + menu cheat + kích hoạt ngôn ngữ).
- `.github/workflows/compile.yml` — GitHub Actions dùng Ren'Py SDK 8.1.3 để biên dịch `.rpy` thành `.rpyc` (bản release của game chỉ nạp `.rpyc`).

## Deploy web lên Vercel
Import repo này vào Vercel (Import Git Repository), Vercel sẽ tự nhận `index.html` là trang tĩnh.
