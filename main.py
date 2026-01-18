from PIL import Image, ImageDraw, ImageFont


def code_to_image(code_path):
    # load code file
    code_file = open(code_path, 'r')
    liens = code_file.readlines()
    # create image
    img = Image.new(mode='RGB', size=(200, 200), color=(0, 0, 0))

    # load font
    font = ImageFont.load_default(size=25)

    # draw code
    draw = ImageDraw.Draw(im = img)
    for i in range(len(liens)):
        draw.text((5, i * 15), text = str(i + 1), color = 'white')
        draw.text((15, i * 15), text=liens[i], color = 'white')

    img.save('test.jpg')


code_to_image(code_path='test.py')
