# views/settings_screen.py
from kivy.metrics import dp
from kivy.utils import get_color_from_hex

from kivymd.uix.screen import MDScreen
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.selectioncontrol import MDSwitch
from kivymd.uix.button import MDButton, MDButtonText

PRIMARY_BLUE = get_color_from_hex("#1A73E8")
BG_GREY = get_color_from_hex("#F2F2F2")
TEXT_BLACK = get_color_from_hex("#000000")


class SettingsScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "settings"
        self.md_bg_color = BG_GREY

        # Scroll container so content can scroll on small screens
        scroll = MDScrollView()
        container = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(16),
            size_hint_y=None,
        )
        container.bind(minimum_height=container.setter("height"))

        # Main card that contains header + settings rows + actions
        main_card = MDCard(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(20),
            radius=[dp(12)],
            elevation=2,
            size_hint_x=1,
        )

        # Header: MonBudget (blue) + Settings title (black)
        header_box = MDBoxLayout(orientation="vertical", spacing=dp(4), size_hint_x=1)
        header_box.add_widget(
            MDLabel(
                text="MonBudget",
                font_size="22sp",
                bold=True,
                theme_text_color="Custom",
                text_color=PRIMARY_BLUE,
                halign="left",
            )
        )
        header_box.add_widget(
            MDLabel(
                text="Settings",
                font_size="18sp",
                bold=True,
                theme_text_color="Custom",
                text_color=TEXT_BLACK,
                halign="left",
            )
        )
        main_card.add_widget(header_box)

        # Settings rows
        main_card.add_widget(self._setting_row("Dark Mode", self.on_toggle_dark_mode))
        main_card.add_widget(self._setting_row("Notifications", self.on_toggle_notifications))

        # Actions area (buttons stacked, full width)
        actions_box = MDBoxLayout(orientation="vertical", spacing=dp(12), size_hint_x=1)
        clear_btn = MDButton(style="outlined", size_hint_x=1)
        clear_btn.add_widget(MDButtonText(text="Clear App Data"))
        clear_btn.bind(on_release=self.clear_app_data)

        logout_btn = MDButton(style="outlined", size_hint_x=1)
        logout_btn.add_widget(MDButtonText(text="Logout"))
        logout_btn.bind(on_release=self.logout)

        actions_box.add_widget(clear_btn)
        actions_box.add_widget(logout_btn)

        main_card.add_widget(actions_box)

        # Compose
        container.add_widget(main_card)
        scroll.add_widget(container)
        self.add_widget(scroll)

    def _setting_row(self, label_text, callback):
        """Return a horizontal row with a label (left) and switch (right)."""
        row = MDBoxLayout(orientation="horizontal", size_hint_x=1, height=dp(48))
        label = MDLabel(text=label_text, halign="left", valign="middle", size_hint_x=0.82)
        label.bind(size=label.setter("text_size"))
        switch = MDSwitch(size_hint_x=0.18)
        switch.bind(active=lambda inst, val: callback(val))
        row.add_widget(label)
        row.add_widget(switch)
        return row

    # Callbacks
    def on_toggle_dark_mode(self, value):
        print("Dark mode:", value)
        # Example: self.manager.get_screen('main').app.theme_cls.theme_style = "Dark" if value else "Light"

    def on_toggle_notifications(self, value):
        print("Notifications:", value)

    def clear_app_data(self, *args):
        print("Clear app data requested")

    def logout(self, *args):
        print("Logout requested")
