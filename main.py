import numpy as np
from PIL import Image

# Load image
image = Image.open("input/sample.jpg").convert("RGB")
image_array = np.array(image)

print("Image loaded successfully")
print("Image shape:", image_array.shape)
print("Image data type:", image_array.dtype)

# -------------------------
# 1. Grayscale Filter
# -------------------------
gray_array = np.mean(image_array, axis=2).astype(np.uint8)
gray_image = Image.fromarray(gray_array)
gray_image.save("output/grayscale.jpg")
print("✓ Grayscale image saved")

# -------------------------
# 2. Negative Filter
# -------------------------
negative_array = 255 - image_array
negative_image = Image.fromarray(negative_array.astype(np.uint8))
negative_image.save("output/negative.jpg")
print("✓ Negative image saved")

# -------------------------
# 3. Brightness Filter
# -------------------------
bright_array = np.clip(image_array + 50, 0, 255).astype(np.uint8)
bright_image = Image.fromarray(bright_array)
bright_image.save("output/brighter.jpg")
print("✓ Brighter image saved")

# -------------------------
# 4. Darker Filter
# -------------------------
dark_array = np.clip(image_array - 50, 0, 255).astype(np.uint8)
dark_image = Image.fromarray(dark_array)
dark_image.save("output/darker.jpg")
print("✓ Darker image saved")

# -------------------------
# 5. Horizontal Flip
# -------------------------
flip_array = image_array[:, ::-1]
flip_image = Image.fromarray(flip_array)
flip_image.save("output/flipped.jpg")
print("✓ Flipped image saved")

print("\nAll filters applied successfully!")

vertical_flip = image_array[::-1, :]
Image.fromarray(vertical_flip).save("output/vertical_flip.jpg")
print("✓ Vertical flip saved")

height, width, _ = image_array.shape

crop = image_array[
    height//4:3*height//4,
    width//4:3*width//4
]

Image.fromarray(crop).save("output/crop.jpg")
print("✓ Crop saved")

rotate = np.rot90(image_array)

Image.fromarray(rotate).save("output/rotate90.jpg")
print("✓ Rotated image saved")

kernel = np.ones((3,3))/9

pad = np.pad(image_array, ((1,1),(1,1),(0,0)), mode="edge")

blur = np.zeros_like(image_array)

for i in range(image_array.shape[0]):
    for j in range(image_array.shape[1]):
        for c in range(3):
            blur[i,j,c] = np.sum(
                pad[i:i+3,j:j+3,c]*kernel
            )

Image.fromarray(blur.astype(np.uint8)).save("output/blur.jpg")

print("✓ Blur saved")

def grayscale():
    ...

def negative():
    ...

def brightness():
    ...

choice = input("""
1 Grayscale
2 Negative
3 Brightness
4 Exit

Enter choice:
""")
