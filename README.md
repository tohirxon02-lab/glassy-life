# Glassy Life

O'zbek tilidagi shaxsiy samaradorlik va raqamli farovonlik ilovasi: kunlik reja, Pomodoro fokus rejimi, eslatmalar, odatlar, tangalar va mukofotlar do'koni, ekran vaqti statistikasi va qaydlar.

## APK ni yuklab olish

**[GlassyLife.apk — so'nggi versiya](https://github.com/tohirxon02-lab/glassy-life/releases/latest/download/GlassyLife.apk)**

1. Telefonda yuqoridagi havolani oching va faylni yuklab oling.
2. Faylni oching. Android "noma'lum manbalardan o'rnatish"ga ruxsat so'rasa, ruxsat bering.
3. Ilovada **Statistika → Ruxsat berish** ni bosing va ro'yxatdan Glassy Life uchun "Foydalanish ma'lumotlariga kirish"ni yoqing. Shundan keyin ekran vaqti, ochilishlar va ilovalar telefoningizdan olinadi.

## Tuzilishi

- `app/src/main/assets/index.html` — ilova interfeysi (WebView ichida ishlaydi, shriftlar ichida, internet shart emas)
- `app/src/main/java/.../MainActivity.kt` — Android qismi va `UsageStatsManager` orqali statistika
- `web/index.html` — brauzer versiyasi (namunaviy statistika bilan)
- `.github/workflows/build.yml` — har push'da APK ni GitHub Actions yig'adi va Releases'ga joylaydi

Ma'lumotlar faqat telefoningizda saqlanadi.
