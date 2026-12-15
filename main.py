# STEP:
#   input source, mood
#   build(?) a space of vector (vectorspace) wherein each vector is an RGB color (R, G, B)
#   from mood's eigenvectors(?), create a matrix T that linearly transform source so that its color distribution would be the same as mood
#   outputs target

import sys
import numpy as np
import PIL.Image as img # Python Imaging Library, to process images

# aside from opening a picture, this func also converts a non-RGB formatted image (eg. RGBA) into RGB so we can actually run the calculations all kinds of image formats
def load_image(file_path):
    opened_image = img.open(file_path)
    rgb_image = opened_image.convert("RGB")
    return rgb_image

# turn the image into an 3D array that's shaped like so: [row][pixel][color]
def load_pixels(rgb_image):
    pixel_array = np.asarray(rgb_image, dtype=np.float64)
    scaled_pixels = pixel_array / 255.0
    return scaled_pixels

# turn the 3D array into a 2D list [pixel][color]
def flatten_pixels(pixel_array):
    height, width, _ = pixel_array.shape
    pixel_count = height * width
    flat_pixels = pixel_array.reshape(pixel_count, 3)
    return flat_pixels

# average all the rows' colors, return the [average red, average green, average blue]
def compute_mean_color(flat_pixels):
    mean_color = flat_pixels.mean(axis=0)
    return mean_color

# subtract the mean color from every pixel
def center_pixels(flat_pixels, mean_color):
    centered_pixels = flat_pixels - mean_color
    return centered_pixels

# return a 3 x 3 matrix where the entries are [Red, Green, Blue] x [Red, Green, Blue] 
def compute_covariance_matrix(centered_pixels):
    pixel_count       = centered_pixels.shape[0]              # get size of the list
    transposed_pixel  = centered_pixels.T                   # transpose list
    sum_product       = transposed_pixel @ centered_pixels  # op for matrix multiplication
    covariance_matrix = sum_product / pixel_count           # divide all index by pixel count 
    return covariance_matrix

def print_data(image_path):
    my_image = load_image(image_path)
    print(f"Opened: {image_path}")
    print(f"Size: {my_image.width} x {my_image.height} px")
    print(f"Mode: {my_image.mode}")

    pixel_array = load_pixels(my_image)
    print(f"Shape: {pixel_array.shape}")
    print(f"Min value: {pixel_array.min()}")
    print(f"Max value: {pixel_array.max()}")

    flattened_pixel_array = flatten_pixels(pixel_array)
    print(f"Flat shape: {flattened_pixel_array.shape}")
    print(f"First 10 pixels: \n{flattened_pixel_array[:10]}")

    mean_color = compute_mean_color(flattened_pixel_array)
    print(f"Center RGB values: {mean_color}")

    centered_pixels = center_pixels(flattened_pixel_array, mean_color)
    new_mean_color = compute_mean_color(centered_pixels)
    print(f"Center after subtracting mean from array: {new_mean_color}")

    covariance = compute_covariance_matrix(centered_pixels)
    print(f"Covariance matrix: \n{covariance}")


def main():
    if len(sys.argv) != 2:
        print("Bad format! Usage: python main.py <image_file>")
        return

    image_path = sys.argv[1]
    print_data(image_path)

if __name__=="__main__":
    main()
