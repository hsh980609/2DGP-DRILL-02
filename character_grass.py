import math
from pico2d import *

open_canvas()
grass = load_image("grass.png")
character = load_image("character.png")

x = 0
y = 90
ref = 0
while True:
    while (x < 400):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.01)

    if(ref != 0):
        # 원의 중심 : (400, 345)
        center_x = 400
        center_y = 345 # 캐릭터의 위치 90 + 255(반지름) = 345
        r = 255  # 반지름 (600-90)/2 한 값

        for degree in range(270, 631):
            x = center_x + r * math.cos(degree / 360 * 2 * math.pi)
            y = center_y - r * math.sin(degree / 360 * 2 * math.pi)

            clear_canvas_now()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            delay(0.01)

    y=90 # y값 초기화

    while (x < 780):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.01)

    ref = ref + 1

    while (y < 560):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y + 2
        delay(0.01)

    while(x > 20):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x - 2
        delay(0.01)

    while (y > 90):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y - 2
        delay(0.01)


close_canvas()
