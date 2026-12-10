# Glassy Life — Google Play'ga chiqarish to'plami

Bu papkada Play Console'ga kerak bo'ladigan barcha matnlar, grafikalar va javoblar bor. Quyidagi tartibda bajaring.

| # | Qadam | Fayl | Kim qiladi |
| --- | --- | --- | --- |
| 1 | GitHub'ga 4 ta secret qo'shib, imzolangan `GlassyLife.aab` yig'ish | `03-signing-and-aab.md` | Siz (5 daqiqa) |
| 2 | Play Console hisobini ochish ($25, shaxsiy hujjat bilan tasdiqlash) | — | Siz |
| 3 | Ilova yaratish: nom, til (O'zbek), App, Free | `01-store-listing.md` | Siz |
| 4 | Store listing: matnlar, ikonka, feature graphic, 8 ta skrinshot | `01-store-listing.md`, `graphics/`, `screenshots/` | Nusxa ko'chirish |
| 5 | App content: maxfiylik, reklama, reyting, auditoriya, Data safety | `02-app-content.md` | Nusxa ko'chirish |
| 6 | Yopiq test: AAB yuklash, 12+ tester, 14 kun | `04-closed-test.md`, `05-release-notes.md` | Siz + testerlar |
| 7 | Production access arizasi va ommaga chiqarish | `04-closed-test.md` | Siz |

## Ilovada Play uchun nima o'zgardi (v1.2.0)
- Target API 36 (Android 16) — 2026-yil 31-avgustdan beri yangi ilovalar uchun majburiy.
- `QUERY_ALL_PACKAGES` olib tashlandi, o'rniga faqat launcher ilovalarini ko'radigan `<queries>`.
- Android 15+ edge-to-edge: kontent status va navigatsiya panellari ostida qolmaydi.
- Android 13+ predictive back.
- Adaptive ikonka (themed icon bilan) va splash screen.
- Birinchi ochilishda bo'sh holat va ism so'rash; namunaviy tangalar, seriya va nishonlar yo'q — hammasi haqiqiy harakatlardan hisoblanadi.
- Fokus taymeri vaqt belgisi bo'yicha sanaydi: ekran o'chib qolsa ham adashmaydi.
- Hali ishlamaydigan sozlamalar (push bildirishnomalar, taqvim, analitika) APK'da yashirilgan; Profil → Maxfiylik'da siyosat havolasi va "Barcha ma'lumotlarni o'chirish".
- Internet ruxsati yo'q: ilova to'liq oflayn.
