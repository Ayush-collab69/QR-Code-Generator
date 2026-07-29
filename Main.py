

import qrcode
import os

print("=" * 50)
print("        QR CODE GENERATOR")
print("=" * 50)

# Take input from the user
data = input("Enter text or URL: ").strip()

# Check if input is empty
if data == "":
    print("Error: Input cannot be empty!")
    exit()

# Ask for file name
filename = input("Enter file name (without .png): ").strip()

if filename == "":
    filename = "qr_code"

# Create output folder if it doesn't exist
if not os.path.exists("output"):
    os.makedirs("output")

# Create QR Code object
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# Add data
qr.add_data(data)
qr.make(fit=True)

# Generate image
img = qr.make_image(fill_color="black", back_color="white")

# Save image
filepath = f"{filename}.png"
img.save(filepath)

print("\nQR Code generated successfully!")
print("Saved at:", filepath)