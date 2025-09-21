#apply all filter in one sample and measure the time
import cv2
import time
import pandas as pd

image_path = r"D:\Work spaces\pycharm workspase\vision_assig_1\noisy_image\gaussian_high_1.jpg"

image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Kernel sizes and diameters
kernel_sizes = [3, 7, 11]
diameters = [9, 15, 21]

results = []

#  measure the execution time
def measure_time(filter_function, *args):
    start_time = time.time()
    filter_function(*args)
    end_time = time.time()
    return end_time - start_time

# Gaussian Filter
for k in kernel_sizes:
    time_taken = measure_time(cv2.GaussianBlur, image, (k, k), 0)
    results.append(["Gaussian", k, time_taken])

# Median Filter
for k in kernel_sizes:
    time_taken = measure_time(cv2.medianBlur, image, k)
    results.append(["Median", k, time_taken])

# Box Filter
for k in kernel_sizes:
    time_taken = measure_time(cv2.blur, image, (k, k))
    results.append(["Box", k, time_taken])

# Bilateral Filter
for d in diameters:
    time_taken = measure_time(cv2.bilateralFilter, image, d, 75, 75)
    results.append(["Bilateral", d, time_taken])

# Adaptive Mean Filter
for k in kernel_sizes:
    time_taken = measure_time(cv2.adaptiveThreshold, image, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, k, 10)
    results.append(["Adaptive Mean", k, time_taken])

# Adaptive Median Filter
for k in kernel_sizes:
    def adaptive_median_filter(img, k):
        return cv2.medianBlur(img, k)

    time_taken = measure_time(adaptive_median_filter, image, k)
    results.append(["Adaptive Median", k, time_taken])

# Save results to a CSV file
output_csv_path = r"D:\Work spaces\pycharm workspase\vision_assig_1\filter_time_comparison.csv"
results_df = pd.DataFrame(results, columns=["Filter", "Kernel Size or Diameter", "Time (s)"])
results_df.to_csv(output_csv_path, index=False)

print(f"done with measure")
