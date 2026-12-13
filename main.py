# Good Morning

# Accepts input (source, mood)
# Target output is source manipulated into to have the color of mood
#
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
    # open the picture on path
    opened_image = img.open(file_path)

    # convert the picture to "RGB" format
    rgb_image = opened_image.convert("RGB")

    return rgb_image

def load_pixels(rgb_image):

    # turn the picture into a grid of numbers, stored as floats
    pixel_array = np.asarray(rgb_image, dtype=np.float64)

    # divide by 255 so all values are between 0-1
    scaled_pixels = pixel_array / 255.0   # this divide the entire array by 255, which is kinda crazy

    return scaled_pixels

def main():
    if len(sys.argv) != 2:
        print("Bad format! Usage: python main.py <image_file>")
        return

    image_path = sys.argv[1]
    my_image = load_image(image_path)
    pixels = load_pixels(my_image)

    print(f"Opened: {image_path}")
    print(f"Size: {my_image.width} x {my_image.height} px")
    print(f"Mode: {my_image.mode}")
    print(f"Shape: {pixels.shape}")
    print(f"Min value: {pixels.min()}")
    print(f"Max value: {pixels.max()}")


if __name__=="__main__":
    main()
