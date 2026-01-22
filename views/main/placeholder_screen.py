from kivymd.uix.screen import MDScreen
from kivymd.uix.label import MDLabel


class PlaceholderScreen(MDScreen):
    def __init__(self, name, title, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.add_widget(
            MDLabel(
                text=title,
                halign="center",
                font_size="18sp",
            )
        )
