# Imzo kaliti va AAB

## Kalit haqida
- `glassy-life-upload.jks` — **upload kaliti**. Google Play'ga yangi versiya yuklashda ishlatiladi.
- Ilovaning asl imzo kalitini Google o'zi yaratadi va saqlaydi (**Play App Signing**, yangi ilovalar uchun avtomatik).
- Upload kaliti yo'qolsa, Play Console orqali yangisini so'rash mumkin, lekin bu bir necha kun oladi. Kalitni va parolni ikki joyda saqlang (masalan, Google Drive'ning shaxsiy papkasi va flesh-disk).
- Kalitni **hech qachon GitHub repoga qo'shmang** — repo ochiq.

Ma'lumotlar (`signing-secrets.txt` faylida ham bor):
| Nom | Qiymat |
| --- | --- |
| Alias | `glassy-upload` |
| Kalit turi | RSA 4096, 10 000 kun |
| Parol | `signing-secrets.txt` da |

## GitHub'ga 4 ta secret qo'shish
1. https://github.com/tohirxon02-lab/glassy-life/settings/secrets/actions sahifasini oching.
2. **New repository secret** tugmasini bosib, quyidagilarni birma-bir qo'shing:

| Name | Secret |
| --- | --- |
| `GL_KEYSTORE_BASE64` | `keystore-base64.txt` faylidagi butun matn |
| `GL_KEYSTORE_PASSWORD` | parol |
| `GL_KEY_ALIAS` | `glassy-upload` |
| `GL_KEY_PASSWORD` | parol (o'sha) |

3. **Actions → Build Glassy Life → Run workflow** ni bosing.
4. 3–4 daqiqadan keyin **Releases → v1.2.0** da ikkita fayl paydo bo'ladi:
   - `GlassyLife.aab` — Play Console'ga yuklanadi
   - `GlassyLife.apk` — o'sha kalit bilan imzolangan, telefonga to'g'ridan-to'g'ri o'rnatish uchun

Secret qo'shilmaguncha workflow faqat test (debug) APK yig'adi.

## Telefoningizdagi eski versiya
Hozirgi APK'lar vaqtinchalik debug kaliti bilan imzolangan. Yangi kalit bilan imzolangan APK ularning ustiga o'rnatilmaydi ("Ilova o'rnatilmadi" xatosi chiqadi). Eski Glassy Life'ni bir marta o'chirib, yangisini o'rnating. Bunda ilovadagi ma'lumotlar o'chadi, shundan keyingi yangilanishlar esa ma'lumotni saqlagan holda o'rnatiladi.

## Versiya raqami
Har bir yangi Play yuklamasida `app/build.gradle.kts` dagi `versionCode` 1 taga oshishi shart (hozir 3, `versionName` 1.2.0). Workflow'dagi `tag_name` ni ham yangilang.
