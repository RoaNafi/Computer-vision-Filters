import cv2
import os

# Paths
noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"
bilateral_gaussian_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\bilateral_filter\gaussian"
bilateral_salt_pepper_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\bilateral_filter\salt_pepper"

os.makedirs(bilateral_gaussian_folder, exist_ok=True)
os.makedirs(bilateral_salt_pepper_folder, exist_ok=True)

d_values = [9, 15, 21]
sigma_colors = [50, 75, 100]
sigma_spaces = [50, 75, 100]

def apply_bilateral_filter(noise_type, filtered_folder):
    for img_idx in range(1, 4):
        image_paths = [
            os.path.join(noisy_img_folder, f"{noise_type}_low_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_medium_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_high_{img_idx}.jpg")
        ]

        for intensity_idx, image_path in enumerate(image_paths):
            image = cv2.imread(image_path)
            if image is None:
                print(f"Image not found: {image_path}")
                continue

            for d, sigma_color, sigma_space in zip(d_values, sigma_colors, sigma_spaces):
                filtered_image = cv2.bilateralFilter(image, d, sigma_color, sigma_space)

                save_path = os.path.join(filtered_folder, f"sample_{img_idx}_intensity_{intensity_idx + 1}_bilateral_d{d}_sc{sigma_color}_ss{sigma_space}.jpg")
                cv2.imwrite(save_path, filtered_image)

    print(f"Bilateral Filter applied to all")

apply_bilateral_filter("gaussian", bilateral_gaussian_folder)

apply_bilateral_filter("salt_pepper", bilateral_salt_pepper_folder)
