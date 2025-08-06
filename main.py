from PIL import Image
import os
import argparse

parser = argparse.ArgumentParser()
print("parser starting")
#input path
#to what format
#output path
parser.add_argument("-o","--output",help="the path of output file")


parser.add_argument("input",help="the path of input file")


parser.add_argument("to",help="the format to convert input image")

args = parser.parse_args()

if args.to.lower() not in ["png","jpeg","jpg"]:
    print("give a format from png , jpeg or jpg")
    exit(1)

input_ = args.input
output = args.output if args.output else f"{os.path.basename(input_)}.{args.to.lower()}"

if os.path.exists(input_) and (os.path.splitext(input_))[1] in [".png",".jpeg",".jpg"]:
    print("start converting...")
    im = Image.open(input_).convert("RGB")
    im.save(output, args.to.lower())
    print(f"file {output} saved correctly!")

