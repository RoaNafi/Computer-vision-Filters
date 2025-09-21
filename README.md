# Computer-vision-Filters
This project showcases fundamental image filtering techniques in computer vision, including **Adaptive Median**, **Bilateral**, and **Gaussian** filters. It demonstrates how to process images, reduce noise, and detect edges. The repository also includes **PSNR** and **MSE** calculations for objective performance evaluation.


# Vision Assignment 1 - Image Filtering Techniques

This project is a comprehensive collection of fundamental image filtering techniques implemented in Python. It's designed to demonstrate how various filters can be used to manipulate images, reduce different types of noise, and highlight specific features.

The repository includes a variety of scripts, each focusing on a specific filtering method. The project also includes scripts for **PSNR** and **MSE** calculations to quantitatively evaluate the performance of each filter.

## Implemented Filters

* **Adaptive Median Filter:** An advanced non-linear filter effective at removing "salt-and-pepper" noise while preserving fine details.
* **Bilateral Filter:** A powerful edge-preserving smoothing filter that averages pixels based on both spatial distance and intensity difference.
* **Box Filter:** A simple linear filter that performs a basic blurring operation by averaging pixel values within a kernel.
* **Gaussian Filter:** A widely used linear smoothing filter that reduces noise and image detail, producing a soft, blurred effect.
* **Median Filter:** A classic non-linear filter ideal for removing impulse noise without significantly blurring edges.

## Getting Started

To set up and run this project locally, follow these steps.

### Prerequisites

You need Python installed on your system. It's recommended to use a virtual environment.

### Installation

1.  Clone the repository to your local machine:
    ```bash
    git clone [https://github.com/RoaNafi/Computer-vision-Filters.git](https://github.com/RoaNafi/Computer-vision-Filters.git)
    ```
2.  Navigate to the project directory:
    ```bash
    cd Computer-vision-Filters
    ```
3.  Create a virtual environment (optional but recommended):
    ```bash
    python -m venv .venv
    ```
4.  Activate the virtual environment:
    * **On Windows:** `.\.venv\Scripts\activate`
    * **On macOS/Linux:** `source ./.venv/bin/activate`
5.  Install the required packages from `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

### How to Run

To run the main scripts (e.g., to apply a filter or calculate performance metrics), execute the Python file directly:

```bash
python your_script_name.py
