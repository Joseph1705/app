from kivy.metrics import dp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.utils import get_color_from_hex

# Colors
BG_GREY = get_color_from_hex("#F2F2F2")
WHITE = get_color_from_hex("#FFFFFF")
BLUE = get_color_from_hex("#1976D2")
GREY_700 = get_color_from_hex("#424242")


class DashboardScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "dashboard"
        self.md_bg_color = BG_GREY

        root = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(16),
        )

        # --- Header ---
        header = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(90),
        )

        header.add_widget(
            MDLabel(
                text="Bonjour Joseph",
                font_size="24sp",
                bold=True,
                halign="left",
                theme_text_color="Custom",
                text_color=GREY_700,
            )
        )

        header.add_widget(
            MDLabel(
                text="Solde actuel : 1,250 USD",
                font_size="14sp",
                halign="left",
                theme_text_color="Secondary",
            )
        )

        root.add_widget(header)

        # --- Stats cards ---
        stats = MDBoxLayout(
            spacing=dp(12),
            size_hint_y=None,
            height=dp(110),
        )

        for title, value in [
            ("Revenus", "2,000 USD"),
            ("Dépenses", "750 USD"),
        ]:
            card = MDCard(
                radius=[16],
                elevation=3,
                padding=dp(12),
                md_bg_color=WHITE
            )
            card.add_widget(
                MDLabel(
                    text=f"{title}\n{value}",
                    halign="center",
                    valign="middle",
                    font_size="14sp",
                    theme_text_color="Custom",
                    text_color=GREY_700,
                )
            )
            stats.add_widget(card)

        root.add_widget(stats)

        # --- Scrollable transactions ---
        root.add_widget(
            MDLabel(
                text="Dépenses récentes",
                font_size="16sp",
                bold=True,
                theme_text_color="Custom",
                text_color=GREY_700,
            )
        )

        scroll = ScrollView()
        trans_layout = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        trans_layout.bind(minimum_height=trans_layout.setter('height'))

        transactions = [
            "Transport - 10 USD",
            "Nourriture - 25 USD",
            "Internet - 15 USD",
            "Loisirs - 40 USD",
            "Courses - 60 USD",
            "Abonnement Netflix - 12 USD",
        ]

        for text in transactions:
            item = MDCard(
                size_hint_y=None,
                height=dp(48),
                padding=dp(12),
                radius=[12],
                elevation=1,
                md_bg_color=WHITE
            )
            item.add_widget(
                MDLabel(
                    text=text,
                    font_size="13sp",
                    halign="left",
                    valign="middle",
                    theme_text_color="Custom",
                    text_color=GREY_700,
                )
            )
            trans_layout.add_widget(item)

        scroll.add_widget(trans_layout)
        root.add_widget(scroll)

        self.add_widget(root)
