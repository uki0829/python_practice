from PIL import Image
import os

# Open the PNG image
img = Image.open("项目/alien-1295485_1920.png")

os.makedirs("images", exist_ok=True)
# Save it as BMP
img.save("项目/images/alien.bmp")
