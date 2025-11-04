import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

"""图片模糊化处理
im = Image.open('test.png')
# BLUR：模糊  还有：CONTOUR DETAIL等等
im2 = im.filter(ImageFilter.BLUR)
im2.show()
"""


# 返回随机的RGB数字
def random_color():
    return random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)


def get_code():

    # 第一步：生成一张图片(画布)
    # 创建一个随机颜色的图片对象
    # 参数：颜色模式，图片大小，图片颜色
    img_obj = Image.new('RGB', (250, 50), random_color())

    # 第二步：在该图片对象上生成一个画笔对象
    draw_obj = ImageDraw.Draw(img_obj)

    # 使用什么字体，字体大小,kumo.ttf是我本地下载好的字体文件(sc.chinaz.com)可下载
    font_obj = ImageFont.truetype('web1/QingNiaoHuaGuangJianMeiHei-2.ttf', 28)

    # 生成验证码
    code = ''
    for i in range(6):
        num = str(random.randint(0, 9))  # 数字
        lower = chr(random.randint(97, 122))  # 小写字母
        upper = chr(random.randint(65, 90))  # 大写字母
        c = random.choice([num, lower, upper])  # 随机选取一个
        code += str(c)

        # 用画笔把验证码画到图片上
        # 参数：xy:坐标，画在哪个位置；text:画的内容；fill:画什么颜色；font:字体格式
        draw_obj.text((35 + i * 30, 0), c, fill='black', font=font_obj)
    # 保存图片并模糊化
    image = img_obj
    return code, image