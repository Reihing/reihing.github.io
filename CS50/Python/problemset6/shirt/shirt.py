# In a file called shirt.py, implement a program that expects exactly two command-line arguments:

#     in sys.argv[1], the name (or path) of a JPEG or PNG to read (i.e., open) as input
#     in sys.argv[2], the name (or path) of a JPEG or PNG to write (i.e., save) as output

# The program should then overlay shirt.png (which has a transparent background) on the 
# input after resizing and cropping the input to be the same size, saving the result as its output.

# Open the input with Image.open, 
# resize and crop the input with ImageOps.fit, 
# using default values for method, bleed, and centering, overlay the shirt with Image.paste, 
# and save the result with Image.save, 

# The program should instead exit via sys.exit:

#     if the user does not specify exactly two command-line arguments,
#     if the input’s and output’s names do not end in .jpg, .jpeg, or .png, case-insensitively,
#     if the input’s name does not have the same extension as the output’s name, or
#     if the specified input does not exist.

import sys
import os
from PIL import Image, ImageOps


with Image.open("before1.png") as orig_pic, Image.open("shirt.png") as shirt:    
    shirt_size = shirt.size
    ImageOps.fit(orig_pic, shirt_size).save("resized_pic.png")
    resized_pic = Image.open("resized_pic.png")    
    resized_pic.paste(shirt, (0, 0), shirt)# fimage, pos, maskimage
    resized_pic.save("output.png")
    output = Image.open("output.png")
    output.show()



    