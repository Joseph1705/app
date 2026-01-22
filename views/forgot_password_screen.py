# views/forgot_password_screen.py
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.utils import get_color_from_hex
from kivy.uix.textinput import TextInput

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel, MDIcon

# Palette
BLUE = get_color_from_hex("#1976D2")
WHITE = get_color_from_hex("#FFFFFF")
GREY_400 = get_color_from_hex("#BDBDBD")
BG_GREY = get_color_from_hex("#F2F2F2")
GREEN = get_color_from_hex("#43A047")
BLACK = get_color_from_hex("#000000")


class PillButton(MDCard):
    """Clickable, pill-shaped button with hover glow effect."""
    def __init__(self, text: str, on_release=None, bg_color=BLUE, text_color=WHITE, **kwargs):
        super().__init__(radius=[dp(28)], elevation=6, padding=dp(4), **kwargs)
        self.size_hint_y = None
        self.height = dp(56)

        with self.canvas.before:
            self._bg_color = Color(rgba=bg_color)
            self._rect = RoundedRectangle(radius=[dp(28)])
        self.bind(pos=self._update_rect, size=self._update_rect)

        self._label = MDLabel(
            text=text,
            halign="center",
            valign="middle",
            theme_text_color="Custom",
            text_color=text_color,
            font_size=dp(15),
        )
        self.add_widget(self._label)

        self._on_release = on_release
        self.disabled = False
        self._orig_color = list(bg_color)
        Window.bind(mouse_pos=self._mouse_pos)

    def _update_rect(self, *a):
        self._rect.pos = self.pos
        self._rect.size = self.size

    def set_text(self, txt: str):
        self._label.text = txt

    def on_touch_down(self, touch):
        if self.disabled:
            return False
        if self.collide_point(*touch.pos):
            orig = list(self._bg_color.rgba)
            self._bg_color.rgba = [max(0, v - 0.1) for v in orig[:3]] + [orig[3]]
            Clock.schedule_once(lambda dt: setattr(self._bg_color, 'rgba', orig), 0.08)
            if callable(self._on_release):
                self._on_release(self)
            return True
        return super().on_touch_down(touch)

    def _mouse_pos(self, window, pos):
        if self.collide_point(*pos):
            self._bg_color.rgba = [min(1, v + 0.2) for v in self._orig_color[:3]] + [self._orig_color[3]]
        else:
            self._bg_color.rgba = self._orig_color


class InputRow(MDBoxLayout):
    """Simple input row with Kivy TextInput inside a rounded rectangle."""
    def __init__(self, hint: str, **kwargs):
        super().__init__(
            orientation="horizontal",
            spacing=dp(12),
            padding=dp(8),
            size_hint_y=None,
            height=dp(56),
            **kwargs
        )

        with self.canvas.before:
            Color(rgba=WHITE)
            self._rect = RoundedRectangle(radius=[dp(12)])
        self.bind(pos=self._update_rect, size=self._update_rect)

        self.textinput = TextInput(
            hint_text=hint,
            multiline=False,
            foreground_color=BLACK,
            hint_text_color=GREY_400,
            background_color=(0, 0, 0, 0),
            cursor_color=BLACK,
            padding=[dp(6), dp(12), dp(6), dp(12)],
            font_size=dp(15)
        )
        self.textinput.size_hint_x = 1
        self.add_widget(self.textinput)

    def _update_rect(self, *a):
        self._rect.pos = self.pos
        self._rect.size = self.size

    @property
    def text(self):
        return self.textinput.text

    @text.setter
    def text(self, v):
        self.textinput.text = v


class ForgotPasswordScreen(MDScreen):
    def __init__(self, screen_manager=None, **kwargs):
        super().__init__(**kwargs)
        self.name = "forgot_password"
        self.sm = screen_manager
        self.md_bg_color = BG_GREY

        wrapper = MDBoxLayout(orientation="vertical", padding=dp(20), spacing=dp(18))
        wrapper.add_widget(MDBoxLayout(size_hint_y=None, height=dp(18)))  # top spacer

        # header
        header = MDBoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None, height=dp(150))
        logo_box = MDBoxLayout(size_hint_y=None, height=dp(110), pos_hint={"center_x": 0.5})
        logo = MDIcon(icon="lock-reset", font_size=dp(84), theme_text_color="Custom", text_color=BLUE)
        logo_box.add_widget(logo)
        header.add_widget(logo_box)

        header.add_widget(MDLabel(text="Forgot Password", halign="center", font_size=dp(26), theme_text_color="Primary"))
        header.add_widget(MDLabel(text="Enter your email to reset your password", halign="center", font_size=dp(14), theme_text_color="Secondary"))
        wrapper.add_widget(header)

        # input card
        input_card = MDCard(size_hint=(0.95, None), height=dp(200), pos_hint={"center_x": 0.5},
                            elevation=6, radius=[dp(16)], padding=dp(18))
        card_layout = MDBoxLayout(orientation="vertical", spacing=dp(14))

        # email input
        self.email_row = InputRow(hint="Email")
        card_layout.add_widget(self.email_row)

        # send reset link button
        self.pill = PillButton(text="SEND RESET LINK", on_release=self.send_reset, bg_color=BLUE, text_color=WHITE)
        card_layout.add_widget(self.pill)

        # back button
        back_row = MDBoxLayout(size_hint_y=None, height=dp(36))
        back_row.add_widget(MDBoxLayout())  # spacer
        back_card = MDCard(radius=[dp(8)], size_hint=(None, None), height=dp(28), width=dp(100))
        back_label = MDLabel(text="Back to Login", halign="center", valign="middle", theme_text_color="Custom", text_color=BLUE, font_size=dp(13))
        back_card.add_widget(back_label)
        back_row.add_widget(back_card)
        card_layout.add_widget(back_row)

        # save reference for easy binding
        self.back_card = back_card

        input_card.add_widget(card_layout)
        wrapper.add_widget(input_card)
        wrapper.add_widget(MDBoxLayout())  # flexible filler

        self.add_widget(wrapper)
        Window.bind(on_resize=self._on_window_resize)

    def _on_window_resize(self, instance, width, height):
        pass

    def send_reset(self, instance):
        email = self.email_row.text.strip()
        if not email:
            self.show_error("Please enter your email")
            return
        if "@" not in email:
            self.show_error("Please enter a valid email")
            return
        self.pill.set_text("SENDING...")
        self.pill.disabled = True
        Clock.schedule_once(self.reset_success, 1.2)

    def reset_success(self, dt):
        self.pill.set_text("LINK SENT")
        self.pill.md_bg_color = GREEN
        Clock.schedule_once(self.reset_button, 1.5)

    def reset_button(self, dt):
        self.pill.set_text("SEND RESET LINK")
        self.pill.md_bg_color = BLUE
        self.pill.disabled = False

    def show_error(self, message):
        print("Error:", message)
