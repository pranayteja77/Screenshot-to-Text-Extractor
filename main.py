import pytesseract
from PIL import ImageGrab
import datetime

# 1️ Take Screenshot
screenshot = ImageGrab.grab()

# 2️ Save Screenshot
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
image_file = f"screenshot_{timestamp}.png"
screenshot.save(image_file)
print(f"📸 Screenshot saved as {image_file}")

# 3️ Extract Text
text = pytesseract.image_to_string(screenshot)

# 4️ Save Extracted Text
text_file = f"screenshot_text_{timestamp}.txt"
with open(text_file, "w", encoding="utf-8") as f:
    f.write(text)

print(f" Extracted text saved in {text_file}")
