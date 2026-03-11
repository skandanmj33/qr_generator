import qrcode
import os

# Source file containing links (one per line)
source_file = r"C:\Users\Lenovo\Downloads\QR_CODE_GENERATION-main\QR_CODE_GENERATION-main\links.txt"

# Destination folder to store QR codes
dest_folder = r"C:\Users\Lenovo\Downloads\QR_CODE_GENERATION-main\QR_CODE_GENERATION-main\QR_Codes"

# Create destination folder if it doesn't exist
os.makedirs(dest_folder, exist_ok=True)

with open(source_file, "r") as file:
    for index, line in enumerate(file):
        link = line.strip()

        if link:  # skip empty lines
            qr = qrcode.make(link)

            # create filename
            filename = f"qr_{index+1}.png" # change name as per requirement

            # full path
            filepath = os.path.join(dest_folder, filename)

            # save QR code
            qr.save(filepath)

            print(f"Saved: {filepath}")

print("All QR codes generated successfully!")