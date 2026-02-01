"""
QR Code Generator Application
Author: Asha Kilaru
Organization: Biox Systems
Description:
This program generates a QR code for a given URL using Python.
"""

import qrcode

def generate_qr_code(url):
    """
    Generates a QR code for the provided URL
    and saves it as an image file.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image.save("qrcode_output.png")

    print("QR Code generated successfully!")

if __name__ == "__main__":
    website_url = input("Enter the URL to generate QR code: ")
    generate_qr_code(website_url)
