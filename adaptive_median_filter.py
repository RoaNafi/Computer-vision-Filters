import cv2
import os
import numpy as np

# Paths
noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"
adaptive_median_gaussian_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\adaptive_median_filter\gaussian"
adaptive_median_salt_pepper_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\adaptive_median_filter\salt_pepper"

os.makedirs(adaptive_median_gaussian_folder, exist_ok=True)
os.makedirs(adaptive_median_salt_pepper_folder, exist_ok=True)

kernel_sizes = [3, 5, 7]

def apply_adaptive_median_filter(noise_type, filtered_folder):
    for img_idx in range(1, 4): # for three sample image

        # same sample image with 3 different noise intensity
        image_paths = [
            os.path.join(noisy_img_folder, f"{noise_type}_low_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_medium_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_high_{img_idx}.jpg")
        ]

        for intensity_idx, image_path in enumerate(image_paths):
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if image is None:
                print(f"Image not found: {image_path}")
                continue

            for k in kernel_sizes:
                pad_size = k // 2
                padded_image = np.pad(image, pad_width=pad_size, mode='constant', constant_values=0)

                filtered_image = np.zeros_like(image)

                for i in range(image.shape[0]):
                    for j in range(image.shape[1]):
                        local_region = padded_image[i:i + k, j:j + k]
                        filtered_image[i, j] = np.median(local_region)

                save_path = os.path.join(filtered_folder, f"sample_{img_idx}_intensity_{intensity_idx + 1}_adaptive_median_k{k}.jpg")
                cv2.imwrite(save_path, filtered_image)

    print(f"Adaptive Median Filter done")

apply_adaptive_median_filter("gaussian", adaptive_median_gaussian_folder)

apply_adaptive_median_filter("salt_pepper", adaptive_median_salt_pepper_folder)
