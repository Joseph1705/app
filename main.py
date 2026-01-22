from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivy.core.window import Window

from controllers.auth_controller import AuthController
from views.login_screen import LoginScreen
from views.signup_screen import SignUpScreen
from views.forgot_password_screen import ForgotPasswordScreen
from views.main.main_app_screen import MainAppScreen


class BudgetApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.auth_controller = AuthController()

    def build(self):
        Window.size = (420, 780)

        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"

        sm = MDScreenManager()

        # Check if user is already authenticated (for future sessions)
        # For now, always start with login screen

        # ---- SCREENS ----
        login_screen = LoginScreen(auth_controller=self.auth_controller)
        signup_screen = SignUpScreen(screen_manager=sm, auth_controller=self.auth_controller)
        forgot_screen = ForgotPasswordScreen(screen_manager=sm)
        main_screen = MainAppScreen()

        sm.add_widget(login_screen)
        sm.add_widget(signup_screen)
        sm.add_widget(forgot_screen)
        sm.add_widget(main_screen)

        # ---- NAVIGATION BINDINGS ----

        # Login → Signup
        login_screen.signup_card.bind(
            on_release=lambda x: setattr(sm, "current", "signup")
        )

        # Login → Forgot password
        login_screen.forgot_password = lambda x: setattr(sm, "current", "forgot_password")

        # Signup → Login (via footer link)
        signup_screen.sm = sm  # Ensure signup screen has screen manager reference

        # Forgot → Login
        forgot_screen.back_card.bind(
            on_release=lambda x: setattr(sm, "current", "login")
        )

        # Set up authentication-based navigation
        self.setup_auth_navigation(sm, login_screen, signup_screen)

        return sm

    def setup_auth_navigation(self, sm, login_screen, signup_screen):
        """Set up navigation that depends on authentication status"""
        # Store screen manager reference for auth callbacks
        self.sm = sm

        # Login success callback
        def on_login_success():
            if self.auth_controller.is_authenticated():
                sm.current = "main"

        # Signup success callback
        def on_signup_success():
            if self.auth_controller.is_authenticated():
                sm.current = "main"

        # Override login screen's go_to_main_app method
        login_screen.go_to_main_app = lambda dt: on_login_success()

        # Override signup screen's go_to_main_app method
        signup_screen.go_to_main_app = lambda dt: on_signup_success()


if __name__ == "__main__":
    BudgetApp().run()
