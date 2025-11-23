import qrcode   # pip install qrcode[pil]

def main():
    usr_text = input("Please enter your text for QR code: ")

    qr = qrcode.QRCode(
        version=1,        # розмір (1 = 21x21 модулів)
        box_size=10,      # розмір «квадратика» в пікселях
        border=4          # рамка навколо
    )

    qr.add_data(usr_text)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save("qrcode.png")
    print("QR saved as qrcode.png")

if __name__ == "__main__":
    main()
