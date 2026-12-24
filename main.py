import os
import certifi
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.slider import Slider
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.network.urlrequest import UrlRequest
from kivy.core.window import Window
from kivy.core.text import LabelBase

DEFAULT_IP = "127.0.0.1"
DEFAULT_PORT = "40512"

FONT_NAME = "Normal"

def setup_chinese_font():
    global FONT_NAME
    local_fonts = ["chinese.ttf", "chinese.otf", "chinese.ttc", "msyh.ttc", "simhei.ttf"]
    for font_file in local_fonts:
        if os.path.exists(font_file):
            try:
                LabelBase.register(name="ChineseFont", fn_regular=font_file)
                FONT_NAME = "ChineseFont"
                return
            except Exception:
                pass

    if os.name == "nt":
        win_fonts = [
            "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/msyhbd.ttc",
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/simsun.ttc",
        ]
        for wf in win_fonts:
            if os.path.exists(wf):
                try:
                    LabelBase.register(name="ChineseFont", fn_regular=wf)
                    FONT_NAME = "ChineseFont"
                    return
                except Exception:
                    pass

setup_chinese_font()


class LayerLevelController(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=18, spacing=10, **kwargs)
        self.is_sending = False
        self.pending_level = None
        self.build_ui()

    def build_ui(self):
        conn = GridLayout(cols=4, size_hint_y=None, height=50, spacing=8)
        conn.add_widget(Label(text="IP 地址:", font_name=FONT_NAME, font_size=16))
        self.ip_input = TextInput(text=DEFAULT_IP, multiline=False, font_name=FONT_NAME, font_size=16, padding=[8, 12, 8, 12])
        conn.add_widget(self.ip_input)
        conn.add_widget(Label(text="端口:", font_name=FONT_NAME, font_size=16))
        self.port_input = TextInput(text=DEFAULT_PORT, multiline=False, input_filter="int", font_name=FONT_NAME, font_size=16, padding=[8, 12, 8, 12])
        conn.add_widget(self.port_input)
        self.add_widget(conn)

        param = GridLayout(cols=4, size_hint_y=None, height=50, spacing=8)
        param.add_widget(Label(text="Mix 图层:", font_name=FONT_NAME, font_size=16))
        self.mix_input = TextInput(text="1", multiline=False, input_filter="int", font_name=FONT_NAME, font_size=16, padding=[8, 12, 8, 12])
        param.add_widget(self.mix_input)
        param.add_widget(Label(text="Layer:", font_name=FONT_NAME, font_size=16))
        self.layer_input = TextInput(text="1", multiline=False, input_filter="int", font_name=FONT_NAME, font_size=16, padding=[8, 12, 8, 12])
        param.add_widget(self.layer_input)
        self.add_widget(param)

        fetch_btn = Button(text="获取当前亮度", font_name=FONT_NAME, font_size=16, size_hint_y=None, height=48)
        fetch_btn.bind(on_release=self.get_level)
        self.add_widget(fetch_btn)

        self.level_label = Label(text="100", font_name=FONT_NAME, font_size=46, bold=True, size_hint_y=None, height=75)
        self.add_widget(self.level_label)

        self.slider = Slider(min=0, max=100, value=100, step=1, size_hint_y=None, height=50)
        self.slider.bind(value=self.on_slider_move)
        self.add_widget(self.slider)

        quick = BoxLayout(size_hint_y=None, height=48, spacing=10)
        btn0 = Button(text="亮度 0", font_name=FONT_NAME, font_size=16)
        btn0.bind(on_release=lambda *_: self.set_level_ui(0))
        quick.add_widget(btn0)
        btn100 = Button(text="亮度 100", font_name=FONT_NAME, font_size=16)
        btn100.bind(on_release=lambda *_: self.set_level_ui(100))
        quick.add_widget(btn100)
        self.add_widget(quick)

        set_btn = Button(text="立即设置当前亮度", font_name=FONT_NAME, font_size=16, size_hint_y=None, height=48)
        set_btn.bind(on_release=lambda *_: self.set_level())
        self.add_widget(set_btn)

        self.status_label = Label(text="就绪", font_name=FONT_NAME, font_size=14, size_hint_y=None, height=36)
        self.add_widget(self.status_label)

    def get_base_url(self):
        ip = self.ip_input.text.strip()
        port = self.port_input.text.strip()
        if not ip or not port:
            raise ValueError("IP 地址和端口不能为空")
        return f"http://{ip}:{port}"

    def get_level(self, *_):
        try:
            base_url = self.get_base_url()
            mix_idx = int(self.mix_input.text)
            layer_idx = int(self.layer_input.text)
            url = f"{base_url}/mix/{mix_idx}/layer/{layer_idx}/level"
            self.set_status(f"正在获取: {url}")

            def on_success(req, result):
                try:
                    text = str(result).strip().strip('"')
                    level = int(float(text))
                    level = max(0, min(100, level))
                    self.set_level_ui(level, send=False)
                    self.set_status(f"成功获取亮度: {level}")
                except Exception:
                    self.set_status("获取失败，返回值格式异常")

            def on_failure(req, error):
                self.set_status("连接失败，请检查 IP/端口 及服务状态")

            UrlRequest(url, on_success=on_success, on_failure=on_failure, timeout=3, ca_cert=certifi.where())
        except Exception as e:
            self.set_status(str(e))

    def on_slider_move(self, instance, value):
        level = int(value)
        self.level_label.text = str(level)
        self.send_level_async(level)

    def send_level_async(self, level):
        self.pending_level = level
        if self.is_sending:
            return
        self.is_sending = True
        Clock.schedule_once(lambda dt: self._send_worker(), 0)

    def _send_worker(self):
        if self.pending_level is None:
            self.is_sending = False
            return
        level = self.pending_level
        self.pending_level = None
        try:
            base_url = self.get_base_url()
            mix_idx = int(self.mix_input.text)
            layer_idx = int(self.layer_input.text)
            url = f"{base_url}/mix/{mix_idx}/layer/{layer_idx}/level/{level}"

            def done(req, result):
                self.set_status(f"Mix[{mix_idx}] Layer[{layer_idx}] 实时亮度: {level}")
                if self.pending_level is not None:
                    Clock.schedule_once(lambda dt: self._send_worker(), 0)
                else:
                    self.is_sending = False

            def fail(req, error):
                self.set_status("连接失败，请检查 IP/端口")
                self.is_sending = False

            UrlRequest(url, on_success=done, on_failure=fail, timeout=1.5, ca_cert=certifi.where())
        except Exception as e:
            self.set_status(f"参数错误: {e}")
            self.is_sending = False

    def set_level_ui(self, level, send=True):
        self.slider.value = level
        self.level_label.text = str(level)
        if send:
            self.set_level()

    def set_level(self):
        level = int(self.slider.value)
        self.send_level_async(level)

    def set_status(self, text):
        self.status_label.text = text


class LayerLevelApp(App):
    def build(self):
        if os.name == "nt":
            Window.size = (450, 760)
        self.title = "图层亮度控制器"
        return LayerLevelController()


if __name__ == "__main__":
    LayerLevelApp().run()