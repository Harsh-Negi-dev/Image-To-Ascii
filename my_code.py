from PIL import Image

def asciiConverter(image_path, saveas="output.txt", scale=3):
    chars = "@%#*+=-:. "
    img = Image.open(image_path).convert("L")  # grayscale
    w, h = img.size
    img = img.resize((w // scale * 2, h // scale))  # maintain aspect ratio
    w, h = img.size

    pix = img.load()
    with open(saveas, "w") as f:
        for y in range(h):
            line = "".join(chars[pix[x, y] * (len(chars) - 1) // 255] for x in range(w))
            f.write(line + "\n")

if __name__ == '__main__':
    asciiConverter("my_image.png", "my_image.txt", 3)
