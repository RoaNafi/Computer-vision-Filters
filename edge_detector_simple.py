import cv2
import os

original_images_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\original_image"
filters_folder = {
    "box": r"D:\Work spaces\pycharm workspase\vision_assig_1\box_filter",
    "gaussian": r"D:\Work spaces\pycharm workspase\vision_assig_1\gaussian_filter",
    "median": r"D:\Work spaces\pycharm workspase\vision_assig_1\median_filter"
}

output_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\edge"
os.makedirs(output_folder, exist_ok=True)

noise_types = ["gaussian", "salt_pepper"]

def save_edge_detection(image_path, output_path, label):
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    # Canny edge detection
    edges = cv2.Canny(image, 100, 200)

    edge_output_path = os.path.join(output_path, f"{label}.jpg")
    cv2.imwrite(edge_output_path, edges)

# Iterate through samples and filters
for sample_num in range(1, 4):  # for 3 sample
    original_image_path = os.path.join(original_images_folder, f"sample_{sample_num}.jpg")

    # Perform edge detection on the original image
    save_edge_detection(original_image_path, output_folder, f"sample_{sample_num}_original")

    for filter_type, filter_path in filters_folder.items():
        for noise_type in noise_types:

            for intensity_level in range(1, 4):  # Intensity levels: 1, 2, 3
                for kernel_size in [3, 7, 11]:  # Kernel sizes: 3, 7, 11
                    filtered_image_name = f"sample_{sample_num}_intensity_{intensity_level}_{filter_type}_k{kernel_size}.jpg"
                    filtered_image_path = os.path.join(filter_path, noise_type, filtered_image_name)

                    # Check if the filtered image exists
                    if os.path.exists(filtered_image_path):
                        # Generate the label for the output image
                        label = f"sample_{sample_num}_intensity_{intensity_level}_{filter_type}_k{kernel_size}_{noise_type}"

                        # Perform edge detection on the filtered image
                        save_edge_detection(filtered_image_path, output_folder, label)

print("Edge detection results")
