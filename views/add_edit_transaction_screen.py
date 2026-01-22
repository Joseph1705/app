from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDButton, MDIconButton
from kivymd.uix.selectioncontrol import MDSwitch
from kivymd.uix.card import MDCard
from kivymd.uix.pickers.datepicker.datepicker import MDModalDatePicker
from kivy.metrics import dp
from kivy.utils import get_color_from_hex

PRIMARY_BLUE = get_color_from_hex("#1A73E8")
BG_GREY = get_color_from_hex("#F2F2F2")
BUTTON_GRAY = get_color_from_hex("#E0E0E0")


class AddEditTransactionScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "add_edit_transaction"
        self.md_bg_color = BG_GREY

        # Scrollable wrapper
        scroll = MDScrollView()
        root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(16),
            padding=dp(16),
            size_hint_y=None,
        )
        root.bind(minimum_height=root.setter("height"))

        # ---------- TOP BAR ----------
        top_bar = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(56),
            spacing=dp(8),
        )

        back_btn = MDIconButton(
            icon="arrow-left",
            on_release=lambda x: self.go_back(),
        )

        title = MDLabel(
            text="Add Transaction",
            font_size="24sp",
            bold=True,
            halign="left",
        )

        top_bar.add_widget(back_btn)
        top_bar.add_widget(title)
        root.add_widget(top_bar)

        # Spacer so card sits lower
        root.add_widget(MDLabel(size_hint_y=None, height=dp(12)))

        # ---------- FORM CARD ----------
        card = MDCard(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(16),
            radius=[dp(16)],
            elevation=4,
            size_hint_y=None,
        )
        card.bind(minimum_height=card.setter("height"))

        # Label + Amount field
        card.add_widget(MDLabel(text="Amount", bold=True))
        self.amount_field = MDTextField(
            mode="outlined",
        )
        card.add_widget(self.amount_field)

        # Label + Description field
        card.add_widget(MDLabel(text="Description", bold=True))
        self.description_field = MDTextField(
            mode="outlined",
        )
        card.add_widget(self.description_field)

        # Date label + picker
        card.add_widget(MDLabel(text="Date", bold=True))
        self.date_label = MDLabel(
            text="Select Date",
            halign="left",
            size_hint_y=None,
            height=dp(32),
        )
        card.add_widget(self.date_label)

        date_btn = MDButton(
            style="filled",
            size_hint=(None, None),
            size=(dp(140), dp(44)),
        )
        date_btn.text = "Pick Date"
        date_btn.on_release = self.open_date_picker
        card.add_widget(date_btn)

        # Expense / Income toggle
        toggle_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(12),
            size_hint_y=None,
            height=dp(48),
        )
        toggle_box.add_widget(MDLabel(text="Income / Expense", valign="middle"))
        self.toggle_switch = MDSwitch(active=False)
        toggle_box.add_widget(self.toggle_switch)
        card.add_widget(toggle_box)

        root.add_widget(card)

        # ---------- SAVE BUTTON with ICON ----------
        save_btn_box = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(60),
            padding=(0, dp(8)),
        )

        save_button = MDButton(
            style="filled",
            size_hint_x=1,
        )
        # Add only icon inside button
        icon = MDIconButton(
            icon="check",
            theme_icon_color="Custom",
            icon_color=(1, 1, 1, 1),
        )
        save_button.add_widget(icon)
        save_button.on_release = self.save_transaction

        save_btn_box.add_widget(save_button)
        root.add_widget(save_btn_box)

        # Add everything into the scroll view
        scroll.add_widget(root)
        self.add_widget(scroll)

    # ---------- DATE PICKER ----------
    def open_date_picker(self, *args):
        date_dialog = MDModalDatePicker()
        date_dialog.bind(on_ok=self.on_date_selected)
        date_dialog.open()

    def on_date_selected(self, instance, value):
        # Display selected date
        self.date_label.text = f"Date: {value}"

    # ---------- NAVIGATION ----------
    def go_back(self):
        if self.parent:
            self.parent.current = "transactions"

    # ---------- SAVE TRANSACTION ----------
    def save_transaction(self, *args):
        amount = self.amount_field.text
        description = self.description_field.text
        date = self.date_label.text.replace("Date: ", "")
        transaction_type = "Income" if self.toggle_switch.active else "Expense"
        print("Saved:", amount, description, date, transaction_type)
        self.go_back()
