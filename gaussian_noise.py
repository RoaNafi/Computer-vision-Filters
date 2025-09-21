#this code apply gaussian noise in one image at a time with path in line 32
# and save it in noisy_img_folder
import numpy as np
from PIL import Image
import os



#  add Gaussian noise
def add_gaussian_noise(image, sigma):
    image_np = np.array(image)
    noise = np.random.normal(0, sigma, image_np.shape)
    noisy_image = image_np + noise
    noisy_image = np.clip(noisy_image, 0, 255).astype(np.uint8)
    return Image.fromarray(noisy_image)


# Paths
original_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\original_image"
noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"
os.makedirs(noisy_img_folder, exist_ok=True)

#  sigma values
intensity_levels = {
    'low': 20,
    'medium': 55,
    'high': 100
}


img_idx = 3 #  = 1 or 2 or 3
image_paths = [
    os.path.join(original_img_folder, f"sample_{img_idx}.jpg")
]

# Process each image
for idx, image_path in enumerate(image_paths):
    image = Image.open(image_path)

    for i, (intensity, sigma) in enumerate(intensity_levels.items()):
        # Apply Gaussian noise
        noisy_image = add_gaussian_noise(image, sigma)

        noisy_image.save(os.path.join(noisy_img_folder, f"gaussian_{intensity}_{img_idx}.jpg"))


print("Noisy images done")
