from PIL import Image, ImageDraw, ImageFont

# Create transparent canvas
width, height = 800, 200
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))

# Load font
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 100)
except:
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 100)
    except Exception as e:
        print(f"Could not load TrueType font: {e}")
        print("Using default font")
        font = ImageFont.load_default()

# Create a temporary image for the text
text = "PALMORA"
color = (0, 46, 83)  # Navy blue RGB (no alpha here)

# Create text on a separate layer
txt_layer = Image.new('RGBA', (width, height), (255, 255, 255, 0))
draw = ImageDraw.Draw(txt_layer)

# Get text bbox and center it
bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]
x = (width - text_width) // 2
y = (height - text_height) // 2 - bbox[1]

# Draw text with full opacity
draw.text((x, y), text, font=font, fill=color + (255,))

# Composite the text layer onto the transparent background
img = Image.alpha_composite(img, txt_layer)

# Save
output_path = 'assets/palmora-logo-transparent.png'
img.save(output_path, 'PNG')

print(f"✓ Logo saved: {output_path}")
print(f"✓ Mode: {img.mode}")
print(f"✓ Size: {img.size}")

# Verify
test_img = Image.open(output_path)
print(f"✓ Verified - Corner pixel: {test_img.getpixel((0, 0))}")
print(f"✓ Verified - Center pixel: {test_img.getpixel((400, 100))}")
