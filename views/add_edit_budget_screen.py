from kivy.metrics import dp
from kivy.utils import get_color_from_hex

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDButton, MDButtonText, MDIconButton
from kivymd.uix.card import MDCard

PRIMARY_BLUE = get_color_from_hex("#1A73E8")
BG_GREY = get_color_from_hex("#F2F2F2")


class AddEditBudgetScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "add_edit_budget"
        self.md_bg_color = BG_GREY

        # ---------- ROOT LAYOUT ----------
        root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(16),
            padding=dp(16),
        )

        # ---------- TOP BAR ----------
        top_bar = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(56),
            spacing=dp(8),
        )

        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Custom",
            icon_color=PRIMARY_BLUE,
            on_release=lambda x: self.go_back(),
        )

        title = MDLabel(
            text="Add Budget",
            font_size="22sp",
            bold=True,
            halign="left",
        )

        top_bar.add_widget(back_btn)
        top_bar.add_widget(title)
        root.add_widget(top_bar)

        # ---------- FORM CARD ----------
        card = MDCard(
            orientation="vertical",
            padding=dp(24),
            spacing=dp(20),
            radius=[dp(12)],
            elevation=4,
            pos_hint={"center_x": 0.5},
        )

        # Budget name field with label
        name_label = MDLabel(
            text="Budget Name",
            font_size="16sp",
            halign="center",
        )

        self.name_field = MDTextField(
            mode="outlined",
            pos_hint={"center_x": 0.5},
            size_hint_x=0.8,
        )

        # Total amount field with label
        total_label = MDLabel(
            text="Total Amount",
            font_size="16sp",
            halign="center",
        )

        self.total_field = MDTextField(
            mode="outlined",
            input_filter="float",
            pos_hint={"center_x": 0.5},
            size_hint_x=0.8,
        )

        card.add_widget(name_label)
        card.add_widget(self.name_field)
        card.add_widget(total_label)
        card.add_widget(self.total_field)

        root.add_widget(card)

        # ---------- SAVE BUTTON ----------
        save_btn = MDButton(
            style="filled",
            md_bg_color=PRIMARY_BLUE,
            pos_hint={"center_x": 0.5},
            size_hint=(0.6, None),
            height=dp(48),
            on_release=self.save_budget,
        )
        save_btn.add_widget(MDButtonText(text="Save"))

        root.add_widget(save_btn)

        self.add_widget(root)

    def go_back(self):
        if self.manager and self.manager.has_screen("budgets"):
            self.manager.current = "budgets"

    def save_budget(self, *args):
        name = self.name_field.text
        total = self.total_field.text
        print("Saved Budget:", name, total)
        self.go_back()
