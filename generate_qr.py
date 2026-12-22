# Install: pip install "qrcode[pil]"
import os
import qrcode

# Replace this with the real published HTTPS URL after deployment.
BASE_URL = "https://YOUR-USERNAME.github.io/xalqaro-turizm-bozori"

os.makedirs("qr_codes", exist_ok=True)
for i in range(1, 11):
    url = f"{BASE_URL}/#bob-{i:02d}"
    img = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H,
                        box_size=12, border=4)
    img.add_data(url)
    img.make(fit=True)
    image = img.make_image(fill_color="black", back_color="white")
    image.save(f"qr_codes/bob-{i:02d}.png")
print("10 ta QR-kod qr_codes papkasida yaratildi.")
