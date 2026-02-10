import arcade
import requests
import sys
import os

API_KEY_STATIC = 'f3a0fe3a-b07e-4840-a1da-06f18b2ddf13'
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "MAP"
MAP_FILE = "map.png"


class GameView(arcade.Window):
    def __init__(self, width, height, title, ll_spn=None, add_params=None):
        super().__init__(width, height, title)
        self.ll_spn = ll_spn
        self.add_params = add_params
        self.background = None
        self.a = False
        self.s = False
        self.d = False
        self.w = False
        self.V = 1

    def setup(self):
        self.get_image()

    def on_draw(self):
        self.clear()

        if self.a or self.s or self.w or self.d:
            ll_str, spn_str = self.ll_spn.split('&')
            ll = ll_str[3:].split(',')
            ll = [float(ll[0]), float(ll[1])]
            if self.a:
                if -180 < ll[0] - self.V:
                    ll[0] -= self.V
                else:
                    ll[0] += 360
            if self.d:
                if ll[0] + self.V:
                    ll[0] += self.V
                else:
                    ll[0] -= 360
            if self.w:
                if ll[1] + self.V < 90:
                    ll[1] += self.V
                else:
                    ll[1] -= 90
            if self.s:
                if -90 < ll[0] - self.V:
                    ll[1] -= self.V
                else:
                    ll[1] += 90
            self.ll_spn = f'll={ll[0]},{ll[1]}&{spn_str}'
            self.get_image()


        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(
                (self.width - self.background.width) // 2,
                (self.height - self.background.height) // 2,
                self.background.width,
                self.background.height
            ),
        )

    def on_key_press(self, symbol: int, modifiers: int) :
        if arcade.key.W == symbol:
            self.w = True
        if arcade.key.S == symbol:
            self.s = True
        if arcade.key.A == symbol:
            self.a = True
        if arcade.key.D == symbol:
            self.d = True

    def on_key_release(self, symbol: int, modifiers: int):
        if arcade.key.W == symbol:
            self.w = False
        if arcade.key.S == symbol:
            self.s = False
        if arcade.key.A == symbol:
            self.a = False
        if arcade.key.D == symbol:
            self.d = False


    def get_image(self):
        if self.ll_spn:
            map_request = f"https://static-maps.yandex.ru/v1?apikey={API_KEY_STATIC}&{self.ll_spn}"
        else:
            map_request = f"https://static-maps.yandex.ru/v1?apikey={API_KEY_STATIC}&"

        if self.add_params:
            map_request += "&" + self.add_params
        response = requests.get(map_request)

        if not response:
            print("Ошибка выполнения запроса:")
            print(map_request)
            print("Http статус:", response.status_code, "(", response.reason, ")")
            sys.exit(1)

        # Запишем полученное изображение в файл.
        try:
            with open(MAP_FILE, "wb") as file:
                file.write(response.content)
        except IOError as ex:
            print("Ошибка записи временного файла:", ex)
            sys.exit(2)

        self.background = arcade.load_texture(MAP_FILE)


def show_map(ll_spn=None, add_params=None):
    main(ll_spn, add_params)


def main(ll_spn=None, add_params=None):
    gameview = GameView(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE, ll_spn, add_params)
    gameview.setup()
    arcade.run()
    # Удаляем за собой файл с изображением.
    os.remove(MAP_FILE)


if __name__ == '__main__':
    show_map("ll=37.530887,55.703118&spn=0.002,0.002")
