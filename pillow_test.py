from PIL import Image, ImageShow
with Image.open("white.jpg") as im:
    px = im.load()
print(px[4, 4])
px[4, 4] = (0, 0, 0)

Image.new()

ImageShow.show

