# Glassy Life

O'zbek tilidagi shaxsiy samaradorlik va raqamli farovonlik ilovasi: kunlik reja, Pomodoro fokus rejimi, eslatmalar, odatlar, tangalar va mukofotlar do'koni, ekran vaqti statistikasi va qaydlar.

## APK ni yuklab olish

**[GlassyLife.apk — so'nggi versiya](https://github.com/tohirxon02-lab/glassy-life/releases/latest/download/GlassyLife.apk)**

1. Telefonda yuqoridagi havolani oching va faylni yuklab oling.
2. Faylni oching. Android "noma'lum manbalardan o'rnatish"ga ruxsat so'rasa, ruxsat bering.
3. Ilovada **Statistika → Ruxsat berish** ni bosing va ro'yxatdan Glassy Life uchun "Foydalanish ma'lumotlariga kirish"ni yoqing. Shundan keyin ekran vaqti, ochilishlar va ilovalar telefoningizdan olinadi.

## iPhone (PWA)

Safari'da **https://tohirxon02-lab.github.io/glassy-life/** ni oching → **Ulashish → Bosh ekranga qo'shish**. Ilova ikonka bilan, to'liq ekranda va internetsiz ishlaydi. iOS veb-ilovalarga ekran vaqti statistikasini bermaydi, shuning uchun bu bo'lim iPhone versiyasida yo'q.

## Tuzilishi

- `app/src/main/assets/index.html` — ilova interfeysi (WebView ichida ishlaydi, shriftlar ichida, internet shart emas)
- `app/src/main/java/.../MainActivity.kt` — Android qismi va `UsageStatsManager` orqali statistika
- `web/index.html` — asosiy manba (brauzer versiyasi, namunaviy statistika bilan)
- `docs/` — iPhone uchun PWA (GitHub Pages), `tools/build_pwa.py` bilan yig'iladi
- `.github/workflows/build.yml` — har push'da APK ni GitHub Actions yig'adi va Releases'ga joylaydi

Ma'lumotlar faqat telefoningizda saqlanadi.
