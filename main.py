from PIL import Image, ImageDraw, ImageFont
import qrcode
from datetime import datetime

# ====== Nội dung xin lỗi ======
message = """Bảo Trân à,

Mình thật sự xin lỗi bạn...
Mình biết mình đã làm bạn buồn và khiến bạn thất vọng.

Mình không mong bạn bỏ qua ngay,
chỉ mong có một cơ hội để sửa sai.

Bạn rất quan trọng với mình 💗

- Người luôn trân trọng bạn -"""

# ====== Tạo QR ======
qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H
)
qr.add_data(message)
qr.make()

qr_img = qr.make_image(fill_color="#ff4da6", back_color="white").convert("RGB")

# ====== Tạo thư ======
width, height = 1000, 600
img = Image.new("RGB", (width, height), "#ffc0cb")
draw = ImageDraw.Draw(img)

# Font (nếu lỗi thì sẽ fallback)
try:
    title_font = ImageFont.truetype("arial.ttf", 60)
    text_font = ImageFont.truetype("arial.ttf", 28)
except:
    title_font = ImageFont.load_default()
    text_font = ImageFont.load_default()

# Tiêu đề
draw.text((300, 50), "BẢO TRÂN", fill="#cc0066", font=title_font)

# Nội dung thư
draw.multiline_text(
    (120, 170),
    message,
    fill="#99004d",
    font=text_font,
    spacing=8
)

# ====== Dán QR ======
qr_img = qr_img.resize((220, 220))
img.paste(qr_img, (750, 350))

# ====== Vẽ hoa 🌸 ======
draw.ellipse((700, 80, 770, 150), fill="#ff4da6")  # nhụy

petals = [
    (670, 60, 740, 130),
    (730, 60, 800, 130),
    (670, 120, 740, 190),
    (730, 120, 800, 190),
    (700, 40, 770, 110),
    (700, 140, 770, 210),
]
for p in petals:
    draw.ellipse(p, fill="#ff99cc")

# ====== Lưu file theo ngày ======
filename = f"thu_xin_loi_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
img.save(filename)

# ====== Mở ảnh ======
img.show()

print("Đã tạo xong:", filename)
