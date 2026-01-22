from kivy.metrics import dp
from kivy.utils import get_color_from_hex

from kivymd.uix.screen import MDScreen
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from matplotlib import pyplot as plt
from kivy_garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg

PRIMARY_BLUE = get_color_from_hex("#1A73E8")
BG_GREY = get_color_from_hex("#F2F2F2")
TEXT_BLACK = get_color_from_hex("#000000")


class StatisticsScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "statistics"
        self.md_bg_color = BG_GREY

        scroll = MDScrollView()
        root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=dp(16),
            size_hint_y=None,
        )
        root.bind(minimum_height=root.setter("height"))

        # ---------- TOP BAR TITLE ----------
        root.add_widget(
            MDLabel(
                text="MonBudget",
                font_size="24sp",
                bold=True,
                halign="left",
                theme_text_color="Custom",
                text_color=PRIMARY_BLUE,
            )
        )

        # Add extra space between titles
        root.add_widget(MDBoxLayout(size_hint_y=None, height=dp(8)))

        # ---------- SCREEN TITLE ----------
        root.add_widget(
            MDLabel(
                text="Statistics",
                font_size="20sp",
                bold=True,
                halign="left",
                theme_text_color="Custom",
                text_color=TEXT_BLACK,
            )
        )

        # Add extra space before pie chart
        root.add_widget(MDBoxLayout(size_hint_y=None, height=dp(16)))

        # ---------- PIE CHART CARD ----------
        chart_box = MDBoxLayout(
            orientation="vertical",
            size_hint=(1, None),
            height=dp(350),
            padding=dp(16),
            pos_hint={"center_x": 0.5},
        )

        chart_box.add_widget(self.create_pie_chart())
        root.add_widget(chart_box)

        scroll.add_widget(root)
        self.add_widget(scroll)

    def create_pie_chart(self):
        # Example pie data
        categories = ["Food", "Rent", "Utilities", "Savings"]
        values = [30, 40, 15, 15]

        # Create Matplotlib pie chart
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.pie(
            values,
            labels=categories,
            autopct="%1.1f%%",
            startangle=140,
            wedgeprops={"edgecolor": "white"},
        )
        ax.axis("equal")
        ax.set_title("Budget Distribution")

        return FigureCanvasKivyAgg(fig)
