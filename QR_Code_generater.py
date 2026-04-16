import qrcode

name = input("Enter website name: ")

data = f"https://{name}.com"

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")

img.save(f"{name}.png")

print(f"{name} QR Code  is Generated ✅")