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

def main():
    if len(sys.argv) != 2:
        print("Bad format! Usage: python main.py <image_file>")
        return

    image_path = sys.argv[1]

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
    print(f"First 10 pixels: {flattened_pixel_array[:10]}")

if __name__=="__main__":
    main()
