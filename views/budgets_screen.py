from kivy.metrics import dp
from kivy.utils import get_color_from_hex

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDIconButton
from kivymd.uix.list import (
    MDList,
    MDListItem,
    MDListItemHeadlineText,
    MDListItemSupportingText,
)

PRIMARY_BLUE = get_color_from_hex("#1A73E8")
BG_GREY = get_color_from_hex("#F2F2F2")

# Dummy data (replace later)
sample_budgets = [
    {"title": "Groceries Budget", "total": "$200", "used": "$123"},
    {"title": "Rent", "total": "$800", "used": "$800"},
    {"title": "Utilities", "total": "$150", "used": "$95"},
    {"title": "Savings Goal", "total": "$500", "used": "$350"},
]


class BudgetsScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "budgets"
        self.md_bg_color = BG_GREY

        # Scroll
        scroll = MDScrollView()

        root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=dp(16),
            size_hint_y=None,
        )
        root.bind(minimum_height=root.setter("height"))

        # ---------- TOP BAR ----------
        top_bar = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(56),
        )

        title = MDLabel(
            text="MonBudget",
            font_size="24sp",
            bold=True,
            theme_text_color="Custom",
            text_color=PRIMARY_BLUE,
            halign="left",
            valign="middle",
        )

        # Blue + button (simple icon like your Transactions screen)
        add_budget_btn = MDIconButton(
            icon="plus",
            theme_text_color="Custom",
            text_color=PRIMARY_BLUE,
            on_release=self.add_budget,
        )

        top_bar.add_widget(title)
        top_bar.add_widget(add_budget_btn)
        root.add_widget(top_bar)

        # Secondary header
        root.add_widget(
            MDLabel(
                text="Budgets",
                font_size="20sp",
                bold=True,
                halign="left",
            )
        )

        # ---------- LIST OF BUDGETS ----------
        self.budget_list = MDList()

        for budget in sample_budgets:
            self.budget_list.add_widget(self.create_budget_item(budget))

        root.add_widget(self.budget_list)

        scroll.add_widget(root)
        self.add_widget(scroll)

    def create_budget_item(self, budget):
        item = MDListItem(
            on_release=lambda widget, b=budget: self.open_budget_details(b),
        )

        item.add_widget(MDListItemHeadlineText(text=budget["title"]))
        item.add_widget(
            MDListItemSupportingText(
                text=f"Total: {budget['total']} | Used: {budget['used']}"
            )
        )

        delete_btn = MDIconButton(
            icon="delete-outline",
            theme_text_color="Custom",
            text_color=(1, 0, 0, 1),  # red delete icon
            on_release=lambda x, b=budget: self.delete_budget(b),
        )

        item.add_widget(delete_btn)
        return item

    # ---------- ACTIONS ----------

    def add_budget(self, *args):
        print("Add Budget pressed")

        # ← Navigate properly using the screen manager
        # self.manager refers to the MDScreenManager that owns this screen
        if self.manager and self.manager.has_screen("add_edit_budget"):
            self.manager.current = "add_edit_budget"

    def delete_budget(self, budget):
        print("Delete budget:", budget["title"])
        # Remove the widget from the list
        for child in list(self.budget_list.children):
            if (
                isinstance(child, MDListItem)
                and child.children
                and isinstance(child.children[-1], MDIconButton)
                and child.children[-1].icon == "delete-outline"
                and child.children[-2].text.startswith(budget["title"])
            ):
                self.budget_list.remove_widget(child)
                break

    def open_budget_details(self, budget):
        print("Selected budget:", budget["title"])
