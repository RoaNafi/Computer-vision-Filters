#this code apply Gaussian filter to images in folder "noisy_image"
#save the result in "gaussian_filtered_folder" and "salt_pepper_filtered_folder"
import cv2
import os


noisy_img_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image"
gaussian_filtered_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\gaussian_filter\gaussian"
salt_pepper_filtered_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\gaussian_filter\salt_pepper"

os.makedirs(gaussian_filtered_folder, exist_ok=True)
os.makedirs(salt_pepper_filtered_folder, exist_ok=True)

kernel_sizes = [3, 7, 11]

def apply_gaussian_filter(noise_type, filtered_folder):
    for img_idx in range(1, 4):
        image_paths = [
            os.path.join(noisy_img_folder, f"{noise_type}_low_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_medium_{img_idx}.jpg"),
            os.path.join(noisy_img_folder, f"{noise_type}_high_{img_idx}.jpg")
        ]

        # Apply Gaussian filter
        for intensity_idx, image_path in enumerate(image_paths):
            image = cv2.imread(image_path)
            if image is None:
                print(f"Image not found: {image_path}")
                continue

            for k in kernel_sizes:
                filtered_image = cv2.GaussianBlur(image, (k, k), 0)
                save_path = os.path.join(filtered_folder,f"sample_{img_idx}_intensity_{intensity_idx + 1}_gaussian_k{k}.jpg")
                cv2.imwrite(save_path, filtered_image)

    print(f"Gaussian filter applied done")


# Apply Gaussian filter for Gaussian noise images
apply_gaussian_filter("gaussian", gaussian_filtered_folder)

# Apply Gaussian filter for Salt-and-Pepper noise images
apply_gaussian_filter("salt_pepper", salt_pepper_filtered_folder)
