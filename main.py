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

# each COLUMN of eigenvectors is one eigenvector
def compute_eigen(covariance_matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(covariance_matrix)
    clipped_eigenvalues       = np.clip(eigenvalues, 1e-8, None)   # raise any eigenvalue lower than 1e-8 to 1e-8 to avoid division by 0
    return clipped_eigenvalues, eigenvectors

# 
def matrix_power(eigenvalues, eigenvectors, power):
    powered_eigenvalues = eigenvalues ** power
    diagonal_matrix = np.diag(powered_eigenvalues)
    result = eigenvectors @ diagonal_matrix @ eigenvectors.T
    return result

# do all the functions in one bundle
def analyze_cloud(pixels):
    # find the center of the cloud (average color of an image)
    center = compute_mean_color(pixels)

    # slide the cloud so its center sits at (0, 0, 0)
    centered_pixels = center_pixels(pixels, center)

    # measure the shape of the cloud
    covariance_matrix = compute_covariance_matrix(centered_pixels)

    # find the cloud's axes (eigenvectors) and stretch intensity (eigenvalues)
    eigenvalues, eigenvectors = compute_eigen(covariance_matrix)

    return center, eigenvalues, eigenvectors

def build_transformation_matrix(source_eigenvalues, source_eigenvectors, mood_eigenvalues, mood_eigenvectors):
    # this matrix squishes the cloud into a round ball
    flatten = matrix_power(source_eigenvalues, source_eigenvectors, -0.5)

    # this matrix stretches a round ball into the mood cloud
    reshape = matrix_power(mood_eigenvalues, mood_eigenvectors, 0.5)

    # combining the two creates T, that flatten it first before reshaping it into the mood's values
    transformer = reshape @ flatten

    return transformer

def apply_transformer(source_pixels, source_center, transformer, mood_center):
    centered_pixels = source_pixels - source_center
    transformed_pixels = centered_pixels @ transformer.T
    moved_pixels = transformed_pixels + mood_center
    result_pixels = np.clip(moved_pixels, 0.0, 1.0) # clip to squeeze any values outside of 0~1 range back 
    return result_pixels

def save_image(result_pixels, height, width, output_path):
    # returns the 2D list into a 3D one
    result_grid = result_pixels.reshape(height, width, 3)

    # multiply every entry by 255, the round any decimals into the nearest integer
    scaled_grid = result_grid * 255.0
    rounded_grid = np.rint(scaled_grid)

    # and then convert the entire list into unsigned integer
    byte_grid = rounded_grid.astype(np.uint8)

    # and save it as image!
    result_image = img.fromarray(byte_grid)
    result_image.save(output_path)

def process_images(source_path, mood_path, output_path=""):
    source_grid = load_pixels(load_image(source_path))
    height, width, _ = source_grid.shape
    source_pixels = flatten_pixels(source_grid)

    mood_pixels = flatten_pixels(load_pixels(load_image(mood_path)))

    source_center, source_eigenvalues, source_eigenvectors = analyze_cloud(source_pixels)
    mood_center, mood_eigenvalues, mood_eigenvectors = analyze_cloud(mood_pixels)

    transformation = build_transformation_matrix(source_eigenvalues, source_eigenvectors, mood_eigenvalues, mood_eigenvectors)
    result_pixels = apply_transformer(source_pixels, source_center, transformation, mood_center)
    save_image(result_pixels, height, width, output_path)

def data_test(image_path):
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

    eigenvalues, eigenvectors = compute_eigen(covariance)
    print(f"Eigenvalues: {eigenvalues}")

    for i in range(3):
        print(f"Eigenvector {i + 1} (for eigenvalue {eigenvalues[i]}): {eigenvectors[:, i]}")

def main():
    if len(sys.argv) != 3 | len(sys.argv) != 4:
        print("\x1B[1m\x1B[38;5;196m"
            "Bad format! Usage: python main.py <source_image> <mood_image> <output_image>"
        "\x1B[0m\x1B[0m")
        
        return

    source_path = sys.argv[1]
    mood_path = sys.argv[2]
    output_path = sys.argv[3] if len(sys.argv) == 4 else "output.jpg"

    process_images(source_path, mood_path, output_path)


if __name__=="__main__":
    main()
