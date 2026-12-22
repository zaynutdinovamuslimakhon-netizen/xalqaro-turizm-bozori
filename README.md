# Xalqaro turizm bozori — interaktiv platforma

## Tarkib
- `index.html` — 10 bobli, mobil qurilmalarga mos, ochiq interaktiv sayt.
- `generate_qr.py` — sayt GitHub Pages yoki boshqa HTTPS manzilga joylashtirilgach, 10 ta bob uchun QR-kod yaratish skripti.

## Hozirgi funksiyalar
- 10 ta bob moduli
- Har bobda 5 savolli avtomatik tekshiriladigan test
- Har bobda tushunchalarni moslashtirish mashqi
- Har bobda keys-stadi va tahlil mezonlari
- Natijani foiz va ball ko‘rinishida chiqarish
- Ro‘yxatdan o‘tishsiz foydalanish
- iOS Safari, iPhone/iPad Camera va Android brauzerlariga mos responsive dizayn

## Muhim metodik izoh
Ushbu dastlabki versiya foydalanuvchi taqdim etgan mundarija va bob nomlari asosida tuzildi. To‘liq bob matnlari asosida ilmiy tahrir va faktik tekshiruvdan o‘tkazish tavsiya etiladi.

## Joylashtirish (GitHub Pages)
1. GitHub hisobiga kiring: https://github.com/
2. `New repository` orqali yangi repository yarating. Masalan: `xalqaro-turizm-bozori`.
3. Repository'ni `Public` qiling (GitHub Pages bepul rejasi uchun).
4. `index.html` faylini repository'ning asosiy (`root`) qismiga yuklang.
5. Repository → Settings → Pages bo‘limiga kiring.
6. `Deploy from a branch` ni tanlang, branch sifatida `main`, papka sifatida `/ (root)` ni belgilang va Save bosing.
7. GitHub sizga `https://USERNAME.github.io/xalqaro-turizm-bozori/` ko‘rinishidagi ommaviy HTTPS manzil beradi.
8. Saytni iPhone va Android qurilmada tekshiring.

## QR-kodlar
QR-kodlarni saytning haqiqiy HTTPS manzili ma’lum bo‘lgandan keyin yarating. Hozircha manzil belgilanmagani sababli ishlaydigan QR-kod tayyorlab bo‘lmaydi — aks holda QR ichidagi havola noto‘g‘ri bo‘ladi.

QR yaratish:
- Python muhitida `pip install qrcode[pil]` o‘rnating.
- `generate_qr.py` faylida `BASE_URL` qiymatini GitHub Pages saytingiz manziliga almashtiring.
- `python generate_qr.py` buyrug‘ini bajaring.
- `qr_codes` papkasida 10 ta PNG QR-kod hosil bo‘ladi.

## Maxfiylik va natijalar
Test natijalari faqat foydalanuvchining joriy brauzerida hisoblanadi. Ular serverga yuborilmaydi va o‘qituvchi markazlashgan tarzda ko‘ra olmaydi. Bu versiyada login, foydalanuvchi profili yoki natijalar bazasi mavjud emas.
