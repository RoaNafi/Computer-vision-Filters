#this code apply salt and pepper noise in one image at a time with path in line 41
# and save it in noisy_img_folder
import numpy as np
from PIL import Image
import os


def add_salt_and_pepper_noise(image, salt_prob, pepper_prob):
    image_np = np.array(image)

    salt_noise = np.random.rand(*image_np.shape[:2])
    image_np[salt_noise < salt_prob] = 255

    pepper_noise = np.random.rand(*image_np.shape[:2])
    image_np[pepper_noise < pepper_prob] = 0

    return Image.fromarray(image_np)


original_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\original_image"
noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"

os.makedirs(noisy_img_folder, exist_ok=True)

# noise intensity
noise_levels = {
    'low': (0.03, 0.03),
    'medium': (0.06, 0.06),
    'high': (0.12, 0.12)
}


img_idx = 3
image_path = os.path.join(original_img_folder, f"sample_{img_idx}.jpg")

image = Image.open(image_path)

for level, (salt_prob, pepper_prob) in noise_levels.items():
    noisy_image = add_salt_and_pepper_noise(image, salt_prob, pepper_prob)

    noisy_image.save(os.path.join(noisy_img_folder, f"salt_pepper_{level}_{img_idx}.jpg"))

print("Salt and Pepper noisy images")
