
# X-ray Image Enhancer
# Tries a few basic ways of improving an X-ray and shows them side by side.

import sys
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageFilter, ImageOps

# --- Set your image path here ---
IMAGE_PATH = "/content/330px-Chest_Xray_PA_3-8-2010.png"

def stretch_contrast(image):
    pixels = np.array(image, dtype=float)

    # use the 2nd and 98th percentiles so a few extreme pixels
    # (like a bright side marker) don't control the result
    low = np.percentile(pixels, 2)
    high = np.percentile(pixels, 98)

    if high == low:
        return image  # flat image, nothing to stretch

    stretched = (pixels - low) / (high - low) * 255
    stretched = np.clip(stretched, 0, 255)
    return Image.fromarray(stretched.astype(np.uint8))

try:
    # "L" means grayscale
    original = Image.open(IMAGE_PATH).convert("L")
except OSError:
    print(f"Could not open the image at: {IMAGE_PATH}. Please make sure you have uploaded the file and the path is correct.")
    original = None

if original is not None:
    results = {
        "Original": original,
        "Contrast stretch": stretch_contrast(original),
        "Histogram equalisation": ImageOps.equalize(original),
        "Median filter (less noise)": original.filter(ImageFilter.MedianFilter(3)),
        "Sharpened": original.filter(ImageFilter.UnsharpMask(radius=2, percent=150)),
        "Inverted": ImageOps.invert(original),
    }

    plt.figure(figsize=(12, 8))

    position = 1
    for title, image in results.items():
        plt.subplot(2, 3, position)
        # fix the range so matplotlib doesn't adjust the contrast by itself
        plt.imshow(image, cmap="gray", vmin=0, vmax=255)
        plt.title(title)
        plt.axis("off")
        position = position + 1

    plt.tight_layout()
    plt.savefig("comparison.png", dpi=150)
    print("Saved comparison.png")
    plt.show()
