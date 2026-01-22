# views/login_screen.py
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
GREY_700 = get_color_from_hex("#424242")
BG_GREY = get_color_from_hex("#F2F2F2")
GREEN = get_color_from_hex("#43A047")
BLACK = get_color_from_hex("#000000")


class PillButton(MDCard):
    """Clickable, pill-shaped button with hover glow effect."""

    def __init__(self, text: str, on_release=None, bg_color=BLUE, text_color=WHITE, **kwargs):
        super().__init__(radius=[dp(28)], elevation=6, padding=dp(4), **kwargs)
        self.size_hint_y = None
        self.height = dp(56)

        # draw the colored background explicitly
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
            # glow on hover
            self._bg_color.rgba = [min(1, v + 0.2) for v in self._orig_color[:3]] + [self._orig_color[3]]
        else:
            self._bg_color.rgba = self._orig_color


class InputRow(MDBoxLayout):
    """Simple input row: Kivy TextInput only, inside a rounded rectangle."""

    def __init__(self, hint: str, password: bool = False, **kwargs):
        super().__init__(
            orientation="horizontal",
            spacing=dp(12),
            padding=dp(8),
            size_hint_y=None,
            height=dp(56),
            **kwargs,
        )

        # rounded white background
        with self.canvas.before:
            Color(rgba=WHITE)
            self._rect = RoundedRectangle(radius=[dp(12)])
        self.bind(pos=self._update_rect, size=self._update_rect)

        # Kivy TextInput (simple, reliable)
        self.textinput = TextInput(
            hint_text=hint,
            multiline=False,
            password=password,
            foreground_color=BLACK,
            hint_text_color=GREY_400,
            background_color=(0, 0, 0, 0),
            cursor_color=BLACK,
            padding=[dp(6), dp(12), dp(6), dp(12)],
            font_size=dp(15),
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


class LoginScreen(MDScreen):
    def __init__(self, auth_controller=None, **kwargs):
        super().__init__(**kwargs)
        self.name = "login"
        self.md_bg_color = BG_GREY
        self.auth_controller = auth_controller  # reference to auth controller

        # wrapper
        wrapper = MDBoxLayout(orientation="vertical", padding=dp(20), spacing=dp(18))
        wrapper.add_widget(MDBoxLayout(size_hint_y=None, height=dp(18)))  # top spacer

        # header
        header = MDBoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None, height=dp(150))
        logo_box = MDBoxLayout(size_hint_y=None, height=dp(110), pos_hint={"center_x": 0.5})
        logo = MDIcon(icon="account-circle", font_size=dp(84), theme_text_color="Custom", text_color=BLUE)
        logo_box.add_widget(logo)
        header.add_widget(logo_box)

        header.add_widget(MDLabel(text="Welcome Back", halign="center", font_size=dp(26), theme_text_color="Primary"))
        header.add_widget(MDLabel(text="Sign in to your account", halign="center", font_size=dp(14), theme_text_color="Secondary"))
        wrapper.add_widget(header)

        # input card
        input_card = MDCard(size_hint=(0.95, None), height=dp(360), pos_hint={"center_x": 0.5},
                            elevation=6, radius=[dp(16)], padding=dp(18))
        card_layout = MDBoxLayout(orientation="vertical", spacing=dp(14))

        # inputs
        self.email_row = InputRow(hint="Email")
        card_layout.add_widget(self.email_row)

        self.password_row = InputRow(hint="Password", password=True)
        card_layout.add_widget(self.password_row)

        # forgot password
        forgot_row = MDBoxLayout(size_hint_y=None, height=dp(34))
        forgot_row.add_widget(MDBoxLayout())  # spacer
        forgot_btn = MDCard(radius=[dp(8)], size_hint=(None, None), height=dp(28), width=dp(160))
        forgot_label = MDLabel(text="Forgot Password?", halign="center", valign="middle",
                               theme_text_color="Custom", text_color=BLUE, font_size=dp(13))
        forgot_btn.add_widget(forgot_label)
        forgot_btn.bind(on_touch_down=self._forgot_touched)
        forgot_row.add_widget(forgot_btn)
        card_layout.add_widget(forgot_row)

        # pill button
        self.pill = PillButton(text="SIGN IN", on_release=self.login, bg_color=BLUE, text_color=WHITE)
        card_layout.add_widget(self.pill)

        # footer: signup left
        footer = MDBoxLayout(size_hint_y=None, height=dp(36))
        signup_label = MDLabel(text="Need an account?", halign="left", font_size=dp(13), theme_text_color="Secondary")
        footer.add_widget(signup_label)
        footer.add_widget(MDBoxLayout())  # spacer
        signup_card = MDCard(radius=[dp(8)], size_hint=(None, None), height=dp(28), width=dp(90))
        signup_card.add_widget(MDLabel(text="Sign Up", halign="center", valign="middle",
                                       theme_text_color="Custom", text_color=BLUE, font_size=dp(13)))
        footer.add_widget(signup_card)
        card_layout.add_widget(footer)

        # save reference for easy binding
        self.signup_card = signup_card

        input_card.add_widget(card_layout)
        wrapper.add_widget(input_card)
        wrapper.add_widget(MDBoxLayout())  # flexible filler

        self.add_widget(wrapper)
        Window.bind(on_resize=self._on_window_resize)

    def _on_window_resize(self, instance, width, height):
        pass

    def _forgot_touched(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.forgot_password(instance)

    # logic
    def login(self, instance):
        if not self.auth_controller:
            self.show_error("Authentication system not available")
            return

        email = self.email_row.text.strip()
        password = self.password_row.text.strip()

        # Attempt login
        success, message = self.auth_controller.login_user(email, password)

        if success:
            # Login successful
            self.pill.set_text("SUCCESS!")
            self.pill.md_bg_color = GREEN
            self.pill.disabled = True

            # Clear password field for security
            self.password_row.text = ""

            # Navigate to main app after success
            Clock.schedule_once(self.go_to_main_app, 1.5)
        else:
            # Login failed
            self.show_error(message)
            self.reset_button(0)

    def go_to_main_app(self, dt):
        """Navigate to main app after successful login"""
        # This will be handled by main.py navigation
        self.reset_button(0)

    def reset_button(self, dt):
        """Reset button to original state"""
        self.pill.set_text("SIGN IN")
        self.pill.md_bg_color = BLUE
        self.pill.disabled = False

    def forgot_password(self, instance):
        self.show_error("Password reset feature coming soon")

    def show_error(self, message):
        print("Error:", message)
