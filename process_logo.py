"""
Logo processor: remove dark background, make icon/text white on transparent PNG.
"""
from PIL import Image
import numpy as np
import sys

INPUT  = r"C:\Users\Hellen\.gemini\antigravity\brain\eacd0f4d-d516-477c-83f9-b5fecaa64e77\media__1776985376975.png"
OUTPUT = r"C:\Users\Hellen\.gemini\antigravity\scratch\portrip-site\logo_portrip.png"

img = Image.open(INPUT).convert("RGBA")
data = np.array(img, dtype=np.float32)

R, G, B, A = data[...,0], data[...,1], data[...,2], data[...,3]

# Perceived brightness
brightness = 0.299*R + 0.587*G + 0.114*B

# ── Saturation (to detect "sky blue" background areas vs white text) ──
maxC = np.maximum(np.maximum(R, G), B)
minC = np.minimum(np.minimum(R, G), B)
sat  = np.where(maxC > 0, (maxC - minC) / maxC, 0)

# ── Classify pixels ──
# 1. Very dark → fully transparent
dark_mask = brightness < 55
# 2. Dark-blue/saturated midtones (background ocean/sky gradient) → transparent
# These have moderate brightness but are clearly blue-ish background
blue_bg = (brightness >= 55) & (brightness < 130) & (B > R + 10) & (B > G - 20)
# Also catch brownish/grey dark areas
grey_dark = (brightness >= 55) & (brightness < 110) & (sat < 0.25)
# 3. Transparent for all background
bg_mask = dark_mask | blue_bg | grey_dark

# 4. Semi-transparent transition band
trans_mask = ~bg_mask & (brightness < 160) & (brightness >= 110)

# 5. Foreground (white/light text and icon) → pure white
fg_mask = ~bg_mask & ~trans_mask

out = np.zeros_like(data)

# Background → transparent
out[bg_mask] = [0, 0, 0, 0]

# Transition → fade from transparent to white
alpha_trans = ((brightness[trans_mask] - 110) / 50 * 255).clip(0, 255)
out[trans_mask, 0] = 255
out[trans_mask, 1] = 255
out[trans_mask, 2] = 255
out[trans_mask, 3] = alpha_trans

# Foreground → solid white
out[fg_mask, 0] = 255
out[fg_mask, 1] = 255
out[fg_mask, 2] = 255
out[fg_mask, 3] = 255

result = Image.fromarray(out.astype(np.uint8), "RGBA")

# Slight cleanup: trim transparent border
bbox = result.getbbox()
if bbox:
    result = result.crop(bbox)

# Add small padding
padded = Image.new("RGBA", (result.width + 20, result.height + 20), (0,0,0,0))
padded.paste(result, (10, 10))
padded.save(OUTPUT, "PNG")

print(f"✅ Logo saved to: {OUTPUT}")
print(f"   Size: {padded.width}x{padded.height}px")
