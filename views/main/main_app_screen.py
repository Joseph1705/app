from kivy.metrics import dp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.utils import get_color_from_hex

from views.main.dashboard_screen import DashboardScreen
from views.transactions_screen import TransactionsScreen
from views.budgets_screen import BudgetsScreen
from views.add_edit_transaction_screen import AddEditTransactionScreen
from views.add_edit_budget_screen import AddEditBudgetScreen
from views.statistics_screen import StatisticsScreen
from views.settings_screen import SettingsScreen
from views.main.placeholder_screen import PlaceholderScreen
from views.components.bottom_navbar import BottomNavBar

# Background color
BG_GREY = get_color_from_hex("#F2F2F2")


class MainAppScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "main"
        self.md_bg_color = BG_GREY

        # ---------- ROOT LAYOUT ----------
        root_layout = MDBoxLayout(
            orientation="vertical",
            spacing=0,
        )

        # ---------- SCREEN MANAGER ----------
        self.content_sm = MDScreenManager()

        # Create screen instances
        self.dashboard_screen = DashboardScreen()
        self.transactions_screen = TransactionsScreen()
        self.add_edit_screen = AddEditTransactionScreen()
        self.budgets_screen = BudgetsScreen()
        self.add_edit_budget = AddEditBudgetScreen()
        self.statistics_screen = StatisticsScreen()
        self.settings_screen = SettingsScreen()

        # Add screens to the manager
        self.content_sm.add_widget(self.dashboard_screen)
        self.content_sm.add_widget(self.transactions_screen)
        self.content_sm.add_widget(self.add_edit_screen)
        self.content_sm.add_widget(self.budgets_screen)
        self.content_sm.add_widget(self.add_edit_budget)
        self.content_sm.add_widget(self.statistics_screen)
        self.content_sm.add_widget(self.settings_screen)

        # ---------- WIRE TRANSACTION "+" BUTTON ----------
        self.transactions_screen.set_add_button_callback(
            self.go_to_add_transaction
        )

        # ---------- BOTTOM NAVBAR ----------
        self.navbar = BottomNavBar(on_tab_change=self.switch_tab)

        # Compose layout
        root_layout.add_widget(self.content_sm)
        root_layout.add_widget(self.navbar)
        self.add_widget(root_layout)

    # ---------- NAVIGATION METHODS ----------
    def go_to_add_transaction(self, *args):
        """Switch to Add/Edit Transaction screen."""
        self.content_sm.current = "add_edit_transaction"

    def switch_tab(self, screen_name):
        """Switch between main tabs."""
        if self.content_sm.has_screen(screen_name):
            self.content_sm.current = screen_name
