from kivy.metrics import dp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.button import MDIconButton
from kivy.utils import get_color_from_hex

# Colors
BG_GREY = get_color_from_hex("#F2F2F2")
PRIMARY_BLUE = get_color_from_hex("#1A73E8")

# Sample transactions
sample_transactions = [
    {"title": "Groceries", "amount": "-$50", "date": "12 Jan 2026"},
    {"title": "Salary", "amount": "+$1200", "date": "10 Jan 2026"},
    {"title": "Electricity Bill", "amount": "-$75", "date": "08 Jan 2026"},
    {"title": "Coffee", "amount": "-$5", "date": "07 Jan 2026"},
    {"title": "Internet Bill", "amount": "-$40", "date": "06 Jan 2026"},
]


class TransactionsScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "transactions"
        self.md_bg_color = BG_GREY

        # This will hold the callback from MainAppScreen
        self.add_transaction_callback = lambda: None

        root = MDBoxLayout(
            orientation="vertical",
            padding=[dp(16), dp(16), dp(16), dp(8)],
            spacing=dp(12),
        )

        # ---------- TOP BAR ----------
        top_bar = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(56),
        )

        title = MDLabel(
            text="MonBudget",
            font_size="22sp",
            bold=True,
            theme_text_color="Custom",
            text_color=PRIMARY_BLUE,
            halign="left",
            valign="middle",
        )
        title.bind(size=title.setter("text_size"))

        add_btn = MDIconButton(
            icon="plus",
            theme_text_color="Custom",
            text_color=PRIMARY_BLUE,
            on_release=lambda x: self.add_transaction_callback(),
        )

        top_bar.add_widget(title)
        top_bar.add_widget(add_btn)

        # ---------- TRANSACTIONS LIST ----------
        scroll = MDScrollView()
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=[0, dp(8), 0, dp(16)],
            size_hint_y=None,
        )
        content.bind(minimum_height=content.setter("height"))

        for tx in sample_transactions:
            card = MDCard(
                orientation="vertical",
                size_hint=(1, None),
                height=dp(72),
                padding=dp(12),
                radius=[dp(12)],
                elevation=2,
                md_bg_color=(1, 1, 1, 1),
            )

            row = MDBoxLayout(orientation="horizontal")

            title_lbl = MDLabel(
                text=tx["title"],
                font_size="16sp",
                bold=True,
                halign="left",
            )

            amount_lbl = MDLabel(
                text=tx["amount"],
                font_size="16sp",
                halign="right",
                theme_text_color="Custom",
                text_color=(0.1, 0.6, 0.3, 1)
                if tx["amount"].startswith("+")
                else (0.8, 0.2, 0.2, 1),
            )

            date_lbl = MDLabel(
                text=tx["date"],
                font_size="12sp",
                theme_text_color="Secondary",
                halign="left",
            )

            row.add_widget(title_lbl)
            row.add_widget(amount_lbl)

            card.add_widget(row)
            card.add_widget(date_lbl)

            content.add_widget(card)

        scroll.add_widget(content)

        root.add_widget(top_bar)
        root.add_widget(scroll)
        self.add_widget(root)

    # ---------- CALLBACK SETTER ----------
    def set_add_button_callback(self, callback):
        """Main app uses this to set what happens when + is pressed."""
        self.add_transaction_callback = callback
