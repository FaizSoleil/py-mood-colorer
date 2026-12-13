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
import PIL.Image # Python Imaging Library, to process images

# aside from opening a picture, this func also converts a non-RGB formatted image (eg. RGBA) into RGB so we can actually run the calculations
def load_image(file_path):
    # open the picture on path
    opened_image = PIL.Image.open(file_path)

    # convert the picture to "RGB" format
    # rgb_image = opened_image.convert("RGB")

    return opened_image


def main():
    
    print("Hello World!")

    if len(sys.argv) != 2:
        print("Bad format! Usage: python main.py <image_file>")
        return

    image_path = sys.argv[1]

    my_image = load_image(image_path)

    print(f"Opened: {image_path}")
    print(f"Size: {my_image.width} x {my_image.height} px")
    print(f"Mode: {my_image.mode}")


if __name__=="__main__":
    main()
