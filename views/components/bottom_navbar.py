from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDIconButton
from kivymd.uix.behaviors import TouchBehavior
from kivy.properties import ObjectProperty, StringProperty


class NavButton(TouchBehavior, MDBoxLayout):
    """Clickable button for bottom navbar (icon only)."""
    screen_name = StringProperty()
    on_press_callback = ObjectProperty(None)

    def __init__(self, icon, screen_name, on_press_callback, **kwargs):
        super().__init__(
            orientation="vertical",
            spacing=dp(2),
            padding=[0, dp(4), 0, 0],
            **kwargs
        )
        self.screen_name = screen_name
        self.on_press_callback = on_press_callback

        # Icon
        self.icon_btn = MDIconButton(
            icon=icon,
            theme_text_color="Custom",
            text_color=(0, 0, 0, 0.6),  # inactive gray
            size_hint=(None, None),
            size=(dp(32), dp(32))
        )
        self.add_widget(self.icon_btn)

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            if callable(self.on_press_callback):
                self.on_press_callback(self.screen_name)
            return True
        return super().on_touch_down(touch)


class BottomNavBar(MDBoxLayout):
    """Bottom navigation bar containing NavButtons (icons only)."""

    def __init__(self, on_tab_change, **kwargs):
        super().__init__(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(60),
            padding=dp(6),
            spacing=dp(12),
            md_bg_color=(1, 1, 1, 1),
            **kwargs
        )

        self.on_tab_change = on_tab_change
        self.buttons = {}

        # Add tabs
        self._add_tab("view-dashboard", "dashboard")
        self._add_tab("swap-horizontal", "transactions")
        self._add_tab("wallet", "budgets")
        self._add_tab("chart-pie", "statistics")
        self._add_tab("cog", "settings")

        self.set_active("dashboard")

    def _add_tab(self, icon, screen_name):
        btn = NavButton(icon, screen_name, self._on_press)
        self.buttons[screen_name] = btn
        self.add_widget(btn)

    def _on_press(self, screen_name):
        self.set_active(screen_name)
        if callable(self.on_tab_change):
            self.on_tab_change(screen_name)

    def set_active(self, screen_name):
        for name, btn in self.buttons.items():
            if name == screen_name:
                btn.icon_btn.text_color = (0.1, 0.5, 0.9, 1)  # active blue
            else:
                btn.icon_btn.text_color = (0, 0, 0, 0.6)       # inactive gray
