#this code apply box filter to images in folder "noisy_image"
#save the result in "gaussian_filtered_folder" and "salt_pepper_filtered_folder"
import cv2
import os

# Paths
noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"
gaussian_filtered_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\box_filter\gaussian"
salt_pepper_filtered_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\box_filter\salt_pepper"

os.makedirs(gaussian_filtered_folder, exist_ok=True)
os.makedirs(salt_pepper_filtered_folder, exist_ok=True)

# List of kernel sizes to test
kernel_sizes = [3, 7, 11]


def apply_box_filter(noise_type, filtered_folder):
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

            for k in kernel_sizes:
                filtered_image = cv2.blur(image, (k, k))

                save_path = os.path.join(filtered_folder,
                                         f"sample_{img_idx}_intensity_{intensity_idx + 1}_box_k{k}.jpg")
                cv2.imwrite(save_path, filtered_image)

    print(f"Box filter applied")


apply_box_filter("gaussian", gaussian_filtered_folder)

apply_box_filter("salt_pepper", salt_pepper_filtered_folder)
