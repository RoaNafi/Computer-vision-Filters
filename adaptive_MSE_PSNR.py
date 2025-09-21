import cv2
import numpy as np
import os
import pandas as pd


original_images_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\original_image"
filters = ["adaptive_mean_filter", "adaptive_median_filter", "bilateral_filter"]

noise_types = ["gaussian", "salt_pepper"]
noise_levels = ["low", "medium", "high"]
kernel_sizes = [3, 7, 11]  # Use as placeholders for filters that involve kernel sizes

def calculate_mse(original, filtered):
    return np.mean((original - filtered) ** 2)

def calculate_psnr(original, mse):
    if mse == 0:
        return float('inf')
    max_pixel = 255.0
    return 20 * np.log10(max_pixel / np.sqrt(mse))

results = []

for filter_name in filters:
    filtered_images_folder = os.path.join(r"D:\Work spaces\pycharm workspase\vision_assig_1", filter_name)

    for noise_type in noise_types:
        for noise_level in noise_levels:
            for kernel_size in kernel_sizes:
                for sample_idx in range(1, 4):

                    original_image_path = os.path.join(original_images_folder, f"sample_{sample_idx}.jpg")
                    original_image = cv2.imread(original_image_path, cv2.IMREAD_GRAYSCALE)

                    filtered_image_path = os.path.join(
                        filtered_images_folder,
                        noise_type,
                        f"sample_{sample_idx}_intensity_{noise_levels.index(noise_level) + 1}_{filter_name.split('_')[0]}_k{kernel_size}.jpg",
                    )
                    filtered_image = cv2.imread(filtered_image_path, cv2.IMREAD_GRAYSCALE)

                    if original_image is None or filtered_image is None:
                        print(f"Missing image: {filtered_image_path}")
                        continue

                    # Calculate MSE and PSNR
                    mse = calculate_mse(original_image, filtered_image)
                    psnr = calculate_psnr(original_image, mse)

                    # Append results
                    results.append({
                        "Sample": sample_idx,
                        "Filter": filter_name.replace("_filter", " Filter"),
                        "Noise Type": noise_type,
                        "Noise Level": noise_level,
                        "Kernel Size": kernel_size,
                        "MSE": mse,
                        "PSNR": psnr,
                    })

results_df = pd.DataFrame(results)

# Save the results to a CSV file
results_df.to_csv("adaptive_filters_mse_psnr_results.csv", index=False)

