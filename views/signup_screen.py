# views/signup_screen.py
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.utils import get_color_from_hex

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel, MDIcon

from views.login_screen import InputRow, PillButton, BLUE, WHITE, GREY_400, BG_GREY, GREEN, BLACK

class SignUpScreen(MDScreen):
    def __init__(self, screen_manager=None, auth_controller=None, **kwargs):
        super().__init__(**kwargs)
        self.name = "signup"
        self.md_bg_color = BG_GREY
        self.sm = screen_manager  # reference to switch views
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

        header.add_widget(MDLabel(text="Create Account", halign="center", font_size=dp(26), theme_text_color="Primary"))
        header.add_widget(MDLabel(text="Sign up to get started", halign="center", font_size=dp(14), theme_text_color="Secondary"))
        wrapper.add_widget(header)

        # input card
        input_card = MDCard(size_hint=(0.95, None), height=dp(460), pos_hint={"center_x": 0.5},
                            elevation=6, radius=[dp(16)], padding=dp(18))
        card_layout = MDBoxLayout(orientation="vertical", spacing=dp(14))

        # inputs
        self.name_row = InputRow(hint="Full Name")
        card_layout.add_widget(self.name_row)

        self.email_row = InputRow(hint="Email")
        card_layout.add_widget(self.email_row)

        self.password_row = InputRow(hint="Password", password=True)
        card_layout.add_widget(self.password_row)

        self.confirm_row = InputRow(hint="Confirm Password", password=True)
        card_layout.add_widget(self.confirm_row)

        # signup pill button
        self.pill = PillButton(text="SIGN UP", on_release=self.signup, bg_color=BLUE, text_color=WHITE)
        card_layout.add_widget(self.pill)

        # footer: signin
        footer = MDBoxLayout(size_hint_y=None, height=dp(36))
        signin_label = MDLabel(text="Already have an account?", halign="left", font_size=dp(13), theme_text_color="Secondary")
        footer.add_widget(signin_label)
        footer.add_widget(MDBoxLayout())  # spacer
        signin_card = MDCard(radius=[dp(8)], size_hint=(None, None), height=dp(28), width=dp(90))
        signin_label_card = MDLabel(text="Sign In", halign="center", valign="middle",
                                    theme_text_color="Custom", text_color=BLUE, font_size=dp(13))
        signin_card.add_widget(signin_label_card)
        signin_card.bind(on_touch_down=self._go_to_login)
        footer.add_widget(signin_card)
        card_layout.add_widget(footer)

        input_card.add_widget(card_layout)
        wrapper.add_widget(input_card)
        wrapper.add_widget(MDBoxLayout())  # flexible filler

        self.add_widget(wrapper)
        Window.bind(on_resize=self._on_window_resize)

    def _on_window_resize(self, instance, width, height):
        pass

    def _go_to_login(self, instance, touch):
        if instance.collide_point(*touch.pos) and self.sm:
            self.sm.current = "login"

    # signup logic
    def signup(self, instance):
        if not self.auth_controller:
            self.show_error("Authentication system not available")
            return

        name = self.name_row.text.strip()
        email = self.email_row.text.strip()
        password = self.password_row.text.strip()
        confirm = self.confirm_row.text.strip()

        # Attempt registration
        success, message = self.auth_controller.register_user(name, email, password, confirm)

        if success:
            # Registration successful
            self.pill.set_text("SUCCESS!")
            self.pill.md_bg_color = GREEN
            self.pill.disabled = True

            # Clear form
            self.name_row.text = ""
            self.email_row.text = ""
            self.password_row.text = ""
            self.confirm_row.text = ""

            # Navigate to main app after success
            Clock.schedule_once(self.go_to_main_app, 1.5)
        else:
            # Registration failed
            self.show_error(message)
            self.reset_button(0)

    def go_to_main_app(self, dt):
        """Navigate to main app after successful registration"""
        if self.sm:
            self.sm.current = "main"
        self.reset_button(0)

    def reset_button(self, dt):
        """Reset button to original state"""
        self.pill.set_text("SIGN UP")
        self.pill.md_bg_color = BLUE
        self.pill.disabled = False

    def show_error(self, message):
        print("Error:", message)
