import cv2
import os

# Paths to adaptive mean and median filter images
adaptive_filter_folders = {
    "adaptive_mean": r"D:\Work spaces\pycharm workspase\vision_assig_1\adaptive_mean_filter",
    "adaptive_median": r"D:\Work spaces\pycharm workspase\vision_assig_1\adaptive_median_filter"
}
bilateral_filter_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\bilateral_filter"


output_folder = r"D:\Work spaces\pycharm workspase\vision_assig_1\edge2"
os.makedirs(output_folder, exist_ok=True)

noise_types = ["gaussian", "salt_pepper"]

def save_edge_detection(image_path, output_path, label):
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    # Apply Canny edge detection
    edges = cv2.Canny(image, 100, 200)

    edge_output_path = os.path.join(output_path, f"{label}.jpg")
    cv2.imwrite(edge_output_path, edges)

# Process adaptive mean and median filter images
for filter_type, filter_folder in adaptive_filter_folders.items():
    for noise_type in noise_types:
        filter_noise_folder = os.path.join(filter_folder, noise_type)
        noise_output_folder = os.path.join(output_folder, filter_type, noise_type)
        os.makedirs(noise_output_folder, exist_ok=True)

        # Iterate over all images in the folder
        for image_name in os.listdir(filter_noise_folder):

                # Parse image name to extract variables
            parts = image_name.split("_")
            sample_number = parts[1]
            intensity_level = parts[3]
            kernel_size = parts[6].split("k")[1].replace(".jpg", "")

                # Create label for the output file
            label = f"sample_{sample_number}_intensity_{intensity_level}_{filter_type}_k{kernel_size}_{noise_type}"

                # Perform edge detection
            image_path = os.path.join(filter_noise_folder, image_name)
            save_edge_detection(image_path, noise_output_folder, label)





# Process bilateral filter images
for noise_type in noise_types:
    filter_noise_folder = os.path.join(bilateral_filter_folder, noise_type)
    noise_output_folder = os.path.join(output_folder, "bilateral", noise_type)
    os.makedirs(noise_output_folder, exist_ok=True)

    # Iterate over all images in the folder
    for image_name in os.listdir(filter_noise_folder):
        # Parse image name to extract variables
        parts = image_name.split("_")
        sample_number = parts[1]
        intensity_level = parts[3]
        diameter = parts[5].split("d")[1]

        # Create label for the output file
        label = f"sample_{sample_number}_intensity_{intensity_level}_bilateral_d{diameter}_{noise_type}"

        # Perform edge detection
        image_path = os.path.join(filter_noise_folder, image_name)
        save_edge_detection(image_path, noise_output_folder, label)

print("Edge detection results done")
