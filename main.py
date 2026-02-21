"""
AstraFin Personal Finance Manager - Main Application
Production-ready standalone application with KivyMD.
"""

import os
import sys

# Ensure proper path resolution
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.button import MDRaisedButton, MDFlatButton, MDIconButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.dialog import MDDialog
from kivymd.uix.card import MDCard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import MDList, OneLineListItem, TwoLineListItem, ThreeLineListItem
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.datatables import MDDataTable
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image as KivyImage
from kivy.core.image import Image as CoreImage
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder

from datetime import datetime, timedelta
import calendar

from database import get_database
from ai_suggester import get_financial_advisor
from charts import get_chart_generator


# Define screens in Python to avoid KV file issues
class LoginScreen(MDScreen):
    """Login screen for user authentication."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'
        self.dialog = None
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Build UI programmatically."""
        layout = MDBoxLayout(orientation='vertical', padding=dp(30), spacing=dp(20))
        layout.md_bg_color = (0.1, 0.1, 0.12, 1)

        # Spacer
        layout.add_widget(MDLabel(size_hint_y=0.15))

        # Title
        title = MDLabel(
            text="AstraFin",
            font_style="H3",
            halign="center",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            bold=True,
            size_hint_y=None,
            height=dp(60)
        )
        layout.add_widget(title)

        subtitle = MDLabel(
            text="Personal Finance Manager",
            font_style="Subtitle1",
            halign="center",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(30)
        )
        layout.add_widget(subtitle)

        layout.add_widget(MDLabel(size_hint_y=0.1))

        # Username field
        self.username_field = MDTextField(
            hint_text="Username",
            icon_right="account",
            size_hint_x=0.85,
            pos_hint={'center_x': 0.5},
            mode="rectangle"
        )
        layout.add_widget(self.username_field)

        # Password field with visibility toggle
        password_container = MDBoxLayout(
            orientation='horizontal',
            size_hint_x=0.85,
            pos_hint={'center_x': 0.5},
            size_hint_y=None,
            height=dp(56),
            spacing=dp(5)
        )

        self.password_field = MDTextField(
            hint_text="Password",
            password=True,
            mode="rectangle",
            size_hint_x=0.85
        )
        password_container.add_widget(self.password_field)

        self.password_toggle_btn = MDIconButton(
            icon="eye-off",
            theme_text_color="Custom",
            text_color=(0.7, 0.7, 0.7, 1),
            on_release=lambda x: self.toggle_password_visibility()
        )
        password_container.add_widget(self.password_toggle_btn)

        layout.add_widget(password_container)

        layout.add_widget(MDLabel(size_hint_y=0.05))

        # Login button
        login_btn = MDRaisedButton(
            text="LOGIN",
            size_hint=(0.85, None),
            height=dp(50),
            pos_hint={'center_x': 0.5},
            md_bg_color=(0, 0.85, 1, 1),
            on_release=lambda x: self.login()
        )
        layout.add_widget(login_btn)

        # Signup link
        signup_btn = MDFlatButton(
            text="Don't have an account? Sign Up",
            size_hint=(0.85, None),
            height=dp(40),
            pos_hint={'center_x': 0.5},
            on_release=lambda x: setattr(self.manager, 'current', 'signup')
        )
        layout.add_widget(signup_btn)

        layout.add_widget(MDLabel(size_hint_y=0.2))

        self.add_widget(layout)

    def toggle_password_visibility(self):
        """Toggle password field visibility."""
        self.password_field.password = not self.password_field.password
        self.password_toggle_btn.icon = "eye" if self.password_field.password else "eye-off"

    def login(self):
        """Handle login button press."""
        username = self.username_field.text.strip()
        password = self.password_field.text.strip()

        if not username or not password:
            self.show_dialog("Error", "Please enter both username and password")
            return

        db = get_database()
        success, user_id = db.verify_user(username, password)

        if success:
            app = MDApp.get_running_app()
            app.current_user_id = user_id
            app.current_username = username
            self.manager.current = 'dashboard'
        else:
            self.show_dialog("Login Failed", "Invalid username or password")

    def show_dialog(self, title, text):
        """Show a dialog message."""
        if self.dialog:
            self.dialog.dismiss()

        self.dialog = MDDialog(
            title=title,
            text=text,
            buttons=[MDFlatButton(text="OK", on_release=lambda x: self.dialog.dismiss())]
        )
        self.dialog.open()


class SignupScreen(MDScreen):
    """Signup screen for new user registration."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'signup'
        self.dialog = None
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Build UI programmatically."""
        layout = MDBoxLayout(orientation='vertical', padding=dp(30), spacing=dp(15))
        layout.md_bg_color = (0.1, 0.1, 0.12, 1)

        title = MDLabel(
            text="Create Account",
            font_style="H4",
            halign="center",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            size_hint_y=None,
            height=dp(80)
        )
        layout.add_widget(title)

        scroll = ScrollView()
        form_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(15),
            padding=dp(10),
            size_hint_y=None
        )
        form_layout.bind(minimum_height=form_layout.setter('height'))

        self.username_field = MDTextField(
            hint_text="Username",
            icon_right="account",
            mode="rectangle",
            size_hint_y=None,
            height=dp(56)
        )
        form_layout.add_widget(self.username_field)

        self.email_field = MDTextField(
            hint_text="Email (Optional)",
            icon_right="email",
            mode="rectangle",
            size_hint_y=None,
            height=dp(56)
        )
        form_layout.add_widget(self.email_field)

        # Password field with visibility toggle
        password_container = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(56),
            spacing=dp(5)
        )

        self.password_field = MDTextField(
            hint_text="Password",
            icon_right="lock",
            password=True,
            mode="rectangle",
            size_hint_x=0.85,
            height=dp(56)
        )
        password_container.add_widget(self.password_field)

        self.password_toggle_btn = MDIconButton(
            icon="eye-off",
            theme_text_color="Custom",
            text_color=(0.7, 0.7, 0.7, 1),
            on_release=lambda x: self.toggle_password_visibility()
        )
        password_container.add_widget(self.password_toggle_btn)

        form_layout.add_widget(password_container)

        # Confirm password field with same width as password
        confirm_password_container = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(56),
            spacing=dp(5)
        )

        self.confirm_password_field = MDTextField(
            hint_text="Confirm Password",
            icon_right="lock-check",
            password=True,
            mode="rectangle",
            size_hint_x=0.85,
            height=dp(56)
        )
        confirm_password_container.add_widget(self.confirm_password_field)

        # Empty widget for alignment (same width as toggle button)
        confirm_password_container.add_widget(MDLabel(size_hint_x=None, width=dp(48)))

        form_layout.add_widget(confirm_password_container)

        form_layout.add_widget(MDLabel(size_hint_y=None, height=dp(20)))

        signup_btn = MDRaisedButton(
            text="SIGN UP",
            size_hint=(1, None),
            height=dp(50),
            md_bg_color=(0, 0.85, 1, 1),
            on_release=lambda x: self.signup()
        )
        form_layout.add_widget(signup_btn)

        login_btn = MDFlatButton(
            text="Already have an account? Login",
            size_hint=(1, None),
            height=dp(40),
            on_release=lambda x: setattr(self.manager, 'current', 'login')
        )
        form_layout.add_widget(login_btn)

        scroll.add_widget(form_layout)
        layout.add_widget(scroll)
        self.add_widget(layout)

    def toggle_password_visibility(self):
        """Toggle password field visibility."""
        self.password_field.password = not self.password_field.password
        self.password_toggle_btn.icon = "eye" if self.password_field.password else "eye-off"

    def signup(self):
        """Handle signup button press."""
        username = self.username_field.text.strip()
        email = self.email_field.text.strip()
        password = self.password_field.text
        confirm_password = self.confirm_password_field.text

        if not username or not password:
            self.show_dialog("Error", "Username and password are required")
            return

        if password != confirm_password:
            self.show_dialog("Error", "Passwords do not match")
            return

        db = get_database()
        success, message = db.create_user(username, password, email if email else None)

        if success:
            self.show_dialog("Success", "Account created! Please login.", on_dismiss=self.go_to_login)
        else:
            self.show_dialog("Error", message)

    def go_to_login(self, *args):
        """Navigate to login screen."""
        self.manager.current = 'login'

    def show_dialog(self, title, text, on_dismiss=None):
        """Show a dialog message."""
        if self.dialog:
            self.dialog.dismiss()

        self.dialog = MDDialog(
            title=title,
            text=text,
            buttons=[MDFlatButton(text="OK", on_release=lambda x: self.dialog.dismiss())]
        )

        if on_dismiss:
            self.dialog.bind(on_dismiss=on_dismiss)

        self.dialog.open()


class DashboardScreen(MDScreen):
    """Main dashboard screen with financial overview."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'dashboard'
        self.dialog = None
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Build UI programmatically."""
        main_layout = MDBoxLayout(orientation='vertical')
        main_layout.md_bg_color = (0.1, 0.1, 0.12, 1)

        # Top bar
        top_bar = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(70),
            padding=(dp(20), dp(15)),
            spacing=dp(10)
        )
        top_bar.md_bg_color = (0.15, 0.15, 0.18, 1)

        top_bar.add_widget(MDLabel(
            text="Dashboard",
            font_style="H5",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            bold=True
        ))
        top_bar.add_widget(MDLabel())  # Spacer

        reports_btn = MDIconButton(
            icon="chart-bar",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            on_release=lambda x: setattr(self.manager, 'current', 'reports')
        )
        top_bar.add_widget(reports_btn)

        # Transaction History button
        history_btn = MDIconButton(
            icon="history",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            on_release=lambda x: setattr(self.manager, 'current', 'transaction_history')
        )
        top_bar.add_widget(history_btn)

        logout_btn = MDIconButton(
            icon="logout",
            theme_text_color="Custom",
            text_color=(1, 0.3, 0.3, 1),
            on_release=lambda x: self.logout()
        )
        top_bar.add_widget(logout_btn)

        main_layout.add_widget(top_bar)

        # Content area
        scroll = ScrollView()
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(20),
            padding=dp(20),
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        # Month label
        self.month_label = MDLabel(
            text=datetime.now().strftime("%B %Y"),
            font_style="H6",
            halign="center",
            size_hint_y=None,
            height=dp(40),
            theme_text_color="Secondary"
        )
        content.add_widget(self.month_label)

        # Balance cards row
        balance_row = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(10),
            size_hint_y=None,
            height=dp(100)
        )

        # Income card
        income_card = MDCard(
            orientation='vertical',
            padding=dp(15),
            md_bg_color=(0.2, 0.7, 0.3, 0.3),
            radius=[15],
            elevation=3
        )
        income_card.add_widget(MDLabel(text="Income", font_style="Caption", size_hint_y=None, height=dp(20)))
        self.total_income_label = MDLabel(
            text="₹0.00",
            font_style="H6",
            bold=True,
            theme_text_color="Custom",
            text_color=(0, 1, 0.5, 1)
        )
        income_card.add_widget(self.total_income_label)
        balance_row.add_widget(income_card)

        # Expense card
        expense_card = MDCard(
            orientation='vertical',
            padding=dp(15),
            md_bg_color=(0.8, 0.2, 0.2, 0.3),
            radius=[15],
            elevation=3
        )
        expense_card.add_widget(MDLabel(text="Expenses", font_style="Caption", size_hint_y=None, height=dp(20)))
        self.total_expense_label = MDLabel(
            text="₹0.00",
            font_style="H6",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 0.3, 0.3, 1)
        )
        expense_card.add_widget(self.total_expense_label)
        balance_row.add_widget(expense_card)

        content.add_widget(balance_row)

        # Net balance card
        balance_card = MDCard(
            orientation='vertical',
            padding=dp(15),
            md_bg_color=(0.2, 0.5, 0.8, 0.3),
            radius=[15],
            elevation=3,
            size_hint_y=None,
            height=dp(80)
        )
        balance_card.add_widget(MDLabel(text="Net Balance", font_style="Caption", size_hint_y=None, height=dp(20)))
        self.net_balance_label = MDLabel(text="₹0.00", font_style="H5", bold=True)
        balance_card.add_widget(self.net_balance_label)
        content.add_widget(balance_card)

        # 50/30/20 Section
        content.add_widget(MDLabel(
            text="50/30/20 Budget Rule",
            font_style="H6",
            theme_text_color="Custom",
            text_color=(1, 0.8, 0, 1),
            size_hint_y=None,
            height=dp(40)
        ))

        # Needs card
        self.needs_card = self.create_budget_card(
            "Needs (50%)",
            (0.3, 0.3, 0.8, 0.4),
            "needs"
        )
        content.add_widget(self.needs_card)

        # Wants card
        self.wants_card = self.create_budget_card(
            "Wants (30%)",
            (0.8, 0.5, 0.2, 0.4),
            "wants"
        )
        content.add_widget(self.wants_card)

        # Savings card
        self.savings_card = self.create_budget_card(
            "Savings (20%)",
            (0.2, 0.7, 0.2, 0.4),
            "savings"
        )
        content.add_widget(self.savings_card)

        # Recent Transactions
        content.add_widget(MDLabel(
            text="Recent Transactions",
            font_style="H6",
            size_hint_y=None,
            height=dp(40)
        ))

        trans_card = MDCard(
            orientation='vertical',
            padding=dp(10),
            md_bg_color=(0.15, 0.15, 0.18, 1),
            radius=[15],
            elevation=2,
            size_hint_y=None,
            height=dp(200)
        )
        trans_scroll = ScrollView()
        self.transactions_list = MDBoxLayout(orientation='vertical', size_hint_y=None)
        self.transactions_list.bind(minimum_height=self.transactions_list.setter('height'))
        trans_scroll.add_widget(self.transactions_list)
        trans_card.add_widget(trans_scroll)
        content.add_widget(trans_card)

        scroll.add_widget(content)
        main_layout.add_widget(scroll)

        # FAB
        fab = MDIconButton(
            icon="plus",
            md_bg_color=(0, 0.85, 1, 1),
            pos_hint={'center_x': 0.9, 'center_y': 0.1},
            on_release=lambda x: self.open_add_transaction_dialog()
        )
        main_layout.add_widget(fab)

        self.add_widget(main_layout)

    def create_budget_card(self, title, color, card_type):
        """Create a budget category card."""
        card = MDCard(
            orientation='vertical',
            padding=dp(15),
            md_bg_color=color,
            radius=[15],
            elevation=3,
            size_hint_y=None,
            height=dp(100)
        )

        card.add_widget(MDLabel(text=title, font_style="Subtitle1", bold=True, size_hint_y=None, height=dp(25)))

        amount_label = MDLabel(text="₹0", font_style="H6")
        setattr(self, f"{card_type}_amount_label", amount_label)
        card.add_widget(amount_label)

        target_label = MDLabel(text="Target: ₹0", font_style="Caption", size_hint_y=None, height=dp(20))
        setattr(self, f"{card_type}_target_label", target_label)
        card.add_widget(target_label)

        pct_label = MDLabel(text="0%", font_style="Caption", halign="right", size_hint_y=None, height=dp(20))
        setattr(self, f"{card_type}_percentage_label", pct_label)
        card.add_widget(pct_label)

        return card

    def on_enter(self):
        """Called when entering the screen."""
        Clock.schedule_once(lambda dt: self.load_dashboard_data(), 0.1)

    def load_dashboard_data(self):
        """Load and display dashboard data."""
        try:
            app = MDApp.get_running_app()
            db = get_database()

            now = datetime.now()
            summary = db.get_monthly_summary(app.current_user_id, now.year, now.month)

            self.total_income_label.text = f"₹{summary['total_income']:,.2f}"
            self.total_expense_label.text = f"₹{summary['total_expense']:,.2f}"
            self.net_balance_label.text = f"₹{summary['net_balance']:,.2f}"
            self.month_label.text = now.strftime("%B %Y")

            advisor = get_financial_advisor()
            breakdown = advisor.calculate_50_30_20_breakdown(summary['expenses_by_category'])

            self.update_budget_cards(summary['total_income'], breakdown)
            self.load_recent_transactions()

        except Exception as e:
            print(f"Error loading dashboard: {e}")

    def update_budget_cards(self, income, breakdown):
        """Update the 50/30/20 budget cards."""
        # Needs
        self.needs_amount_label.text = f"₹{breakdown['needs']['amount']:,.0f}"
        self.needs_target_label.text = f"Target: ₹{income * 0.50:,.0f}"
        self.needs_percentage_label.text = f"{breakdown['needs']['percentage']:.1f}%"

        # Wants
        self.wants_amount_label.text = f"₹{breakdown['wants']['amount']:,.0f}"
        self.wants_target_label.text = f"Target: ₹{income * 0.30:,.0f}"
        self.wants_percentage_label.text = f"{breakdown['wants']['percentage']:.1f}%"

        # Savings
        actual_savings = income - breakdown['total']
        savings_pct = (actual_savings / income * 100) if income > 0 else 0
        self.savings_amount_label.text = f"₹{actual_savings:,.0f}"
        self.savings_target_label.text = f"Target: ₹{income * 0.20:,.0f}"
        self.savings_percentage_label.text = f"{savings_pct:.1f}%"

    def load_recent_transactions(self):
        """Load and display recent transactions."""
        try:
            app = MDApp.get_running_app()
            db = get_database()

            transactions = db.get_transactions(app.current_user_id, limit=10)

            self.transactions_list.clear_widgets()

            if not transactions:
                self.transactions_list.add_widget(MDLabel(
                    text="No transactions yet. Add your first transaction!",
                    halign="center",
                    theme_text_color="Secondary",
                    size_hint_y=None,
                    height=dp(50)
                ))
            else:
                for trans in transactions:
                    item = MDLabel(
                        text=f"{trans['category']}: ₹{trans['amount']:,.2f} ({trans['date']})",
                        size_hint_y=None,
                        height=dp(30),
                        padding=(dp(10), 0)
                    )
                    self.transactions_list.add_widget(item)

        except Exception as e:
            print(f"Error loading transactions: {e}")

    def open_add_transaction_dialog(self):
        """Open dialog to add new transaction with category dropdown and time."""
        from kivymd.uix.menu import MDDropdownMenu
        from kivymd.uix.list import OneLineIconListItem, IconLeftWidget

        # Create dialog content
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            height=dp(380),
            padding=dp(20)
        )

        # Amount field
        amount_field = MDTextField(
            hint_text="Amount",
            input_filter="float",
            mode="rectangle"
        )
        content.add_widget(amount_field)

        # Category field with dropdown
        category_container = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(56),
            spacing=dp(5)
        )

        self.category_field = MDTextField(
            hint_text="Category (Type or select)",
            mode="rectangle"
        )
        category_container.add_widget(self.category_field)

        # Dropdown button
        dropdown_btn = MDIconButton(
            icon="menu-down",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            on_release=lambda x: self.show_category_dropdown(self.category_field)
        )
        category_container.add_widget(dropdown_btn)

        content.add_widget(category_container)

        # Date field (with today's date as default)
        date_field = MDTextField(
            hint_text="Date (YYYY-MM-DD)",
            text=datetime.now().strftime('%Y-%m-%d'),
            mode="rectangle"
        )
        content.add_widget(date_field)

        # Time field (with current time as default)
        time_field = MDTextField(
            hint_text="Time (HH:MM:SS)",
            text=datetime.now().strftime('%H:%M:%S'),
            mode="rectangle"
        )
        content.add_widget(time_field)

        # Description field
        desc_field = MDTextField(
            hint_text="Description (Optional)",
            mode="rectangle"
        )
        content.add_widget(desc_field)

        self.dialog = MDDialog(
            title="Add Transaction",
            type="custom",
            content_cls=content,
            buttons=[
                MDFlatButton(text="CANCEL", on_release=lambda x: self.dialog.dismiss()),
                MDRaisedButton(
                    text="ADD EXPENSE",
                    md_bg_color=(1, 0.3, 0.3, 1),
                    on_release=lambda x: self.add_transaction(
                        amount_field.text,
                        self.category_field.text,
                        desc_field.text,
                        "expense",
                        date_field.text,
                        time_field.text
                    )
                ),
                MDRaisedButton(
                    text="ADD INCOME",
                    md_bg_color=(0, 0.85, 1, 1),
                    on_release=lambda x: self.add_transaction(
                        amount_field.text,
                        self.category_field.text,
                        desc_field.text,
                        "income",
                        date_field.text,
                        time_field.text
                    )
                )
            ]
        )
        self.dialog.open()

    def show_category_dropdown(self, target_field):
        """Show dropdown menu with existing categories."""
        app = MDApp.get_running_app()
        db = get_database()

        # Get all unique categories for this user
        categories = db.get_unique_categories(app.current_user_id)

        # Get the last added category to mark as "New"
        if not hasattr(app, 'last_added_category'):
            app.last_added_category = None

        # Create menu items
        menu_items = []

        if categories:
            for category in categories:
                # Check if this is the newest category
                is_new = (category == app.last_added_category)

                if is_new:
                    # Display with "New" tag and highlight
                    display_text = f"✨ {category} [NEW]"
                    text_color = (0.4, 0.8, 0.6, 1)  # Soft mint green
                else:
                    display_text = category
                    text_color = (1, 1, 1, 1)

                menu_items.append({
                    "text": display_text,
                    "viewclass": "OneLineListItem",
                    "text_color": text_color,
                    "on_release": lambda x=category: self.select_category(x, target_field),
                })

        # Add option to type new category
        menu_items.append({
            "text": "➕ Type new category...",
            "viewclass": "OneLineListItem",
            "text_color": (0, 0.85, 1, 1),
            "on_release": lambda: self.category_menu.dismiss(),
        })

        self.category_menu = MDDropdownMenu(
            caller=target_field,
            items=menu_items,
            width_mult=4,
            max_height=dp(300),
        )
        self.category_menu.open()

    def select_category(self, category, target_field):
        """Handle category selection from dropdown with smooth feedback."""
        # Set the category text
        target_field.text = category

        # Simple visual feedback without animation (MDTextField doesn't support md_bg_color)
        # Just dismiss the menu smoothly
        Clock.schedule_once(lambda dt: self.category_menu.dismiss(), 0.1)

    def add_transaction(self, amount_text, category, description, trans_type, date_text=None, time_text=None):
        """Add transaction with date and time."""
        try:
            amount = float(amount_text)
            if amount <= 0 or not category:
                return

            app = MDApp.get_running_app()
            db = get_database()

            # Get existing categories before adding
            existing_categories = db.get_unique_categories(app.current_user_id)

            # Use provided date and time, or default to now
            trans_date = date_text if date_text else datetime.now().strftime('%Y-%m-%d')
            trans_time = time_text if time_text else datetime.now().strftime('%H:%M:%S')

            success, message = db.add_transaction(
                app.current_user_id,
                amount,
                category.strip(),
                trans_type,
                description.strip(),
                trans_date,
                trans_time
            )

            if success:
                # Check if this is a new category
                if category.strip() not in existing_categories:
                    app.last_added_category = category.strip()

                self.dialog.dismiss()
                self.load_dashboard_data()

        except ValueError:
            pass

    def logout(self):
        """Logout and return to login screen."""
        app = MDApp.get_running_app()
        app.current_user_id = None
        app.current_username = None
        self.manager.current = 'login'


class ReportsScreen(MDScreen):
    """Reports screen with charts and AI suggestions."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'reports'
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Build UI programmatically."""
        main_layout = MDBoxLayout(orientation='vertical')
        main_layout.md_bg_color = (0.1, 0.1, 0.12, 1)

        # Top bar
        top_bar = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(70),
            padding=(dp(20), dp(15)),
            spacing=dp(10)
        )
        top_bar.md_bg_color = (0.15, 0.15, 0.18, 1)

        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            on_release=lambda x: setattr(self.manager, 'current', 'dashboard')
        )
        top_bar.add_widget(back_btn)

        top_bar.add_widget(MDLabel(
            text="Reports & Insights",
            font_style="H5",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            bold=True
        ))

        main_layout.add_widget(top_bar)

        # Content
        scroll = ScrollView()
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(20),
            padding=dp(20),
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        # ========== IMPROVED FINANCIAL HEALTH SCORE CARD ==========
        health_card = MDCard(
            orientation='vertical',
            padding=dp(25),
            md_bg_color=(0.15, 0.15, 0.18, 1),
            radius=[20],
            elevation=5,
            size_hint_y=None,
            height=dp(280)
        )

        # Title with icon
        title_box = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40),
            spacing=dp(10)
        )
        title_box.add_widget(MDLabel(
            text="Financial Health Score",
            font_style="H5",
            bold=True,
            size_hint_x=0.8,
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1)
        ))
        health_card.add_widget(title_box)

        # Main score display area
        score_display = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(20),
            size_hint_y=None,
            height=dp(150)
        )

        # Left side: Circular progress/score
        left_side = MDBoxLayout(
            orientation='vertical',
            size_hint_x=0.45,
            spacing=dp(5)
        )

        # Score number (large and bold)
        self.health_score_label = MDLabel(
            text="0",
            font_style="H1",
            bold=True,
            halign="center",
            theme_text_color="Custom",
            text_color=(0, 1, 0.5, 1),
            size_hint_y=None,
            height=dp(80)
        )
        left_side.add_widget(self.health_score_label)

        # "out of 100" text
        left_side.add_widget(MDLabel(
            text="out of 100",
            font_style="Caption",
            halign="center",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(20)
        ))

        # Circular progress bar (visual indicator)
        from kivy.uix.widget import Widget
        from kivy.graphics import Color, Line, Ellipse, Rectangle

        self.progress_widget = Widget(size_hint_y=None, height=dp(10))
        left_side.add_widget(self.progress_widget)

        score_display.add_widget(left_side)

        # Right side: Rating and description
        right_side = MDBoxLayout(
            orientation='vertical',
            size_hint_x=0.55,
            spacing=dp(10),
            padding=(dp(10), 0)
        )

        # Rating label (Excellent/Good/etc)
        self.health_rating_label = MDLabel(
            text="No Data",
            font_style="H4",
            bold=True,
            theme_text_color="Custom",
            text_color=(0.7, 0.7, 0.7, 1),
            size_hint_y=None,
            height=dp(40)
        )
        right_side.add_widget(self.health_rating_label)

        # Star rating display
        self.star_rating_box = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(35),
            spacing=dp(5)
        )
        right_side.add_widget(self.star_rating_box)

        # Status message
        self.status_message_label = MDLabel(
            text="Add transactions to see your score",
            font_style="Body2",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(60)
        )
        right_side.add_widget(self.status_message_label)

        score_display.add_widget(right_side)
        health_card.add_widget(score_display)

        # Progress bar at bottom of card
        progress_bar_container = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(40),
            padding=(dp(10), dp(10))
        )

        # Visual progress bar
        self.progress_bar_bg = MDCard(
            size_hint_y=None,
            height=dp(10),
            md_bg_color=(0.2, 0.2, 0.2, 1),
            radius=[5]
        )

        self.progress_bar_fill = MDCard(
            size_hint=(0, 1),
            md_bg_color=(0, 1, 0.5, 1),
            radius=[5],
            pos_hint={'x': 0, 'y': 0}
        )

        # Add progress bar (we'll use a simpler approach with labels)
        progress_labels = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(20)
        )

        ranges = [
            ("0-29\nCritical", (1, 0.3, 0.3, 1)),
            ("30-49\nNeeds Work", (1, 0.6, 0.2, 1)),
            ("50-69\nFair", (1, 0.8, 0, 1)),
            ("70-84\nGood", (0.5, 1, 0.3, 1)),
            ("85-100\nExcellent", (0, 1, 0.5, 1))
        ]

        for label_text, color in ranges:
            label = MDLabel(
                text=label_text,
                font_style="Caption",
                halign="center",
                theme_text_color="Custom",
                text_color=color,
                size_hint_x=0.2
            )
            progress_labels.add_widget(label)

        progress_bar_container.add_widget(progress_labels)
        health_card.add_widget(progress_bar_container)

        content.add_widget(health_card)

        # Charts
        content.add_widget(MDLabel(
            text="Visual Analytics",
            font_style="H6",
            size_hint_y=None,
            height=dp(40)
        ))

        chart_card = MDCard(
            orientation='vertical',
            padding=dp(10),
            md_bg_color=(0.15, 0.15, 0.18, 1),
            radius=[15],
            elevation=2,
            size_hint_y=None,
            height=dp(400)
        )
        chart_scroll = ScrollView()
        self.chart_container = MDBoxLayout(orientation='vertical', spacing=dp(20), size_hint_y=None)
        self.chart_container.bind(minimum_height=self.chart_container.setter('height'))
        chart_scroll.add_widget(self.chart_container)
        chart_card.add_widget(chart_scroll)
        content.add_widget(chart_card)

        # Suggestions
        content.add_widget(MDLabel(
            text="AI Money-Saving Suggestions",
            font_style="H6",
            size_hint_y=None,
            height=dp(40)
        ))

        sugg_card = MDCard(
            orientation='vertical',
            padding=dp(10),
            md_bg_color=(0.15, 0.15, 0.18, 1),
            radius=[15],
            elevation=2,
            size_hint_y=None,
            height=dp(400)
        )
        sugg_scroll = ScrollView()
        self.suggestions_list = MDBoxLayout(orientation='vertical', size_hint_y=None)
        self.suggestions_list.bind(minimum_height=self.suggestions_list.setter('height'))
        sugg_scroll.add_widget(self.suggestions_list)
        sugg_card.add_widget(sugg_scroll)
        content.add_widget(sugg_card)

        scroll.add_widget(content)
        main_layout.add_widget(scroll)
        self.add_widget(main_layout)

    def on_enter(self):
        """Called when entering the screen."""
        Clock.schedule_once(lambda dt: self.load_reports(), 0.1)

    def load_reports(self):
        """Load and display reports."""
        try:
            app = MDApp.get_running_app()
            db = get_database()
            advisor = get_financial_advisor()
            chart_gen = get_chart_generator()

            now = datetime.now()
            summary = db.get_monthly_summary(app.current_user_id, now.year, now.month)

            # Display charts
            self.display_charts(summary, chart_gen, advisor)

            # Generate suggestions
            suggestions = advisor.generate_suggestions(summary)

            # Health score
            score, rating = advisor.calculate_financial_health_score(summary)

            # Update health score with beautiful display
            self.update_health_score_display(score, rating)

            # Display suggestions
            self.display_suggestions(suggestions)

        except Exception as e:
            print(f"Error loading reports: {e}")

    def update_health_score_display(self, score, rating):
        """Update the financial health score with beautiful visual elements."""
        # Update score number with color coding
        self.health_score_label.text = str(score)

        # Color code based on score
        if score >= 85:
            color = (0, 1, 0.5, 1)  # Bright green
            bg_color = (0, 0.3, 0.2, 0.3)
            stars = 5
            message = "Outstanding! You're managing finances excellently!"
        elif score >= 70:
            color = (0.5, 1, 0.3, 1)  # Light green
            bg_color = (0.2, 0.3, 0.1, 0.3)
            stars = 4
            message = "Great job! Keep up the good work!"
        elif score >= 50:
            color = (1, 0.8, 0, 1)  # Yellow/Gold
            bg_color = (0.3, 0.3, 0, 0.3)
            stars = 3
            message = "You're doing okay. Room for improvement."
        elif score >= 30:
            color = (1, 0.6, 0.2, 1)  # Orange
            bg_color = (0.3, 0.2, 0, 0.3)
            stars = 2
            message = "Needs attention. Review your spending habits."
        else:
            color = (1, 0.3, 0.3, 1)  # Red
            bg_color = (0.3, 0.1, 0.1, 0.3)
            stars = 1
            message = "Critical! Urgent financial review needed."

        self.health_score_label.text_color = color

        # Update rating text
        self.health_rating_label.text = rating
        self.health_rating_label.text_color = color

        # Update status message
        self.status_message_label.text = message

        # Update star display
        self.star_rating_box.clear_widgets()

        # Add filled stars
        for i in range(stars):
            star = MDLabel(
                text="⭐",
                font_style="H5",
                size_hint_x=None,
                width=dp(35)
            )
            self.star_rating_box.add_widget(star)

        # Add empty stars
        for i in range(5 - stars):
            star = MDLabel(
                text="☆",
                font_style="H5",
                theme_text_color="Secondary",
                size_hint_x=None,
                width=dp(35)
            )
            self.star_rating_box.add_widget(star)

        # Draw circular progress indicator
        self.draw_circular_progress(score, color)

    def draw_circular_progress(self, score, color):
        """Draw a circular progress indicator around the score."""
        from kivy.graphics import Color, Line, Ellipse
        from math import pi

        self.progress_widget.canvas.clear()

        with self.progress_widget.canvas:
            # Background circle
            Color(0.2, 0.2, 0.2, 0.5)
            Line(
                circle=(self.progress_widget.width / 2, self.progress_widget.height / 2,
                       min(self.progress_widget.width, self.progress_widget.height) / 2 - 5),
                width=3
            )

            # Progress arc
            Color(*color)
            angle = (score / 100) * 360
            Line(
                circle=(self.progress_widget.width / 2, self.progress_widget.height / 2,
                       min(self.progress_widget.width, self.progress_widget.height) / 2 - 5,
                       0, angle),
                width=5
            )

    def display_charts(self, summary, chart_gen, advisor):
        """Display all charts."""
        try:
            self.chart_container.clear_widgets()

            if summary['expenses_by_category']:
                buf = chart_gen.generate_expense_pie_chart(summary['expenses_by_category'])
                core_image = CoreImage(buf, ext='png')
                img = KivyImage()
                img.texture = core_image.texture
                img.size_hint_y = None
                img.height = dp(300)
                self.chart_container.add_widget(img)

            breakdown = advisor.calculate_50_30_20_breakdown(summary['expenses_by_category'])
            if breakdown['total'] > 0:
                buf = chart_gen.generate_50_30_20_chart(breakdown)
                core_image = CoreImage(buf, ext='png')
                img = KivyImage()
                img.texture = core_image.texture
                img.size_hint_y = None
                img.height = dp(300)
                self.chart_container.add_widget(img)

        except Exception as e:
            print(f"Error displaying charts: {e}")

    def display_suggestions(self, suggestions):
        """Display AI suggestions."""
        try:
            self.suggestions_list.clear_widgets()

            if not suggestions:
                self.suggestions_list.add_widget(MDLabel(
                    text="No suggestions available. Add more transactions!",
                    halign="center",
                    theme_text_color="Secondary",
                    size_hint_y=None,
                    height=dp(50)
                ))
            else:
                for i, suggestion in enumerate(suggestions, 1):
                    item = MDLabel(
                        text=f"{i}. {suggestion}",
                        size_hint_y=None,
                        height=dp(60),
                        padding=(dp(10), dp(5))
                    )
                    self.suggestions_list.add_widget(item)

        except Exception as e:
            print(f"Error displaying suggestions: {e}")


class TransactionHistoryScreen(MDScreen):
    """Transaction history screen with sortable data table and export functionality."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'transaction_history'
        self.data_table = None
        self.all_transactions = []
        self.table_container = None
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Build UI with transaction display."""
        main_layout = MDBoxLayout(orientation='vertical')
        main_layout.md_bg_color = (0.1, 0.1, 0.12, 1)

        # Top bar with export button
        top_bar = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(70),
            padding=(dp(20), dp(15)),
            spacing=dp(10)
        )
        top_bar.md_bg_color = (0.15, 0.15, 0.18, 1)

        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            on_release=lambda x: setattr(self.manager, 'current', 'dashboard')
        )
        top_bar.add_widget(back_btn)

        top_bar.add_widget(MDLabel(
            text="Transaction History",
            font_style="H5",
            theme_text_color="Custom",
            text_color=(0, 0.85, 1, 1),
            bold=True
        ))

        top_bar.add_widget(MDLabel())  # Spacer

        # Export button
        export_btn = MDRaisedButton(
            text="EXPORT",
            icon="download",
            md_bg_color=(0, 0.85, 1, 1),
            on_release=lambda x: self.show_export_menu()
        )
        top_bar.add_widget(export_btn)

        main_layout.add_widget(top_bar)

        # Data table container - will be populated on_enter
        self.table_container = MDBoxLayout(orientation='vertical', padding=dp(20))
        main_layout.add_widget(self.table_container)

        self.add_widget(main_layout)

    def on_enter(self):
        """Load transaction data when entering screen."""
        Clock.schedule_once(lambda dt: self.load_transactions(), 0.1)

    def load_transactions(self):
        """Load all transactions from database and display as MDDataTable."""
        try:
            app = MDApp.get_running_app()
            db = get_database()
            self.all_transactions = db.get_transactions(app.current_user_id)
            self.table_container.clear_widgets()

            if not self.all_transactions:
                no_data_label = MDLabel(
                    text="📝 No transactions recorded yet.\n\nAdd your first transaction from the Dashboard!",
                    halign="center",
                    theme_text_color="Secondary",
                    size_hint_y=None,
                    height=dp(100)
                )
                self.table_container.add_widget(no_data_label)
                return

            # Prepare column and row data for MDDataTable
            column_data = [
                ("Date", dp(30)),
                ("Type", dp(20)),
                ("Category", dp(30)),
                ("Amount", dp(25)),
                ("Description", dp(60)),
            ]
            row_data = [
                (
                    t['date'],
                    t['transaction_type'].capitalize(),
                    t['category'],
                    f"₹{t['amount']:,.2f}",
                    t['description'][:40] if t['description'] else "-"
                )
                for t in self.all_transactions
            ]

            # Remove old table if exists
            if self.data_table:
                self.table_container.remove_widget(self.data_table)
                self.data_table = None

            self.data_table = MDDataTable(
                column_data=column_data,
                row_data=row_data,
                use_pagination=True,
                elevation=2,
                background_color_header=(0, 0.85, 1, 1),
                background_color_cell=(0.13, 0.13, 0.15, 1),
                background_color_selected_cell=(0, 0.7, 1, 0.2),
            )
            self.table_container.add_widget(self.data_table)

        except Exception as e:
            print(f"Error loading transactions: {e}")
            import traceback
            traceback.print_exc()
            error_label = MDLabel(
                text=f"❌ Error loading transactions:\n{str(e)}",
                halign="center",
                theme_text_color="Error",
                size_hint_y=None,
                height=dp(100)
            )
            self.table_container.clear_widgets()
            self.table_container.add_widget(error_label)

    def show_export_menu(self):
        """Show export options dialog."""
        # Use a simple dialog instead of dropdown menu for better reliability
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            height=dp(120),
            padding=dp(20)
        )

        content.add_widget(MDLabel(
            text="Choose export format:",
            font_style="Body1",
            size_hint_y=None,
            height=dp(30)
        ))

        self.export_dialog = MDDialog(
            title="Export Options",
            type="custom",
            content_cls=content,
            buttons=[
                MDFlatButton(
                    text="CANCEL",
                    on_release=lambda x: self.export_dialog.dismiss()
                ),
                MDRaisedButton(
                    text="CSV",
                    icon="file-delimited",
                    md_bg_color=(0, 0.85, 1, 1),
                    on_release=lambda x: self.handle_csv_export()
                ),
                MDRaisedButton(
                    text="PDF",
                    icon="file-pdf-box",
                    md_bg_color=(0, 0.85, 1, 1),
                    on_release=lambda x: self.handle_pdf_export()
                )
            ]
        )
        self.export_dialog.open()

    def handle_csv_export(self):
        """Handle CSV export button click."""
        self.export_dialog.dismiss()
        Clock.schedule_once(lambda dt: self.export_csv(), 0.2)

    def handle_pdf_export(self):
        """Handle PDF export button click."""
        self.export_dialog.dismiss()
        Clock.schedule_once(lambda dt: self.export_pdf(), 0.2)

    def export_csv(self):
        """Export transactions to CSV file."""
        import csv
        from datetime import datetime

        try:
            if hasattr(self, 'export_menu'):
                self.export_menu.dismiss()

            # Create exports directory
            exports_dir = os.path.join(os.path.expanduser("~"), "AstraFin_Exports")
            os.makedirs(exports_dir, exist_ok=True)

            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(exports_dir, f"transactions_{timestamp}.csv")

            # Write CSV
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['Date', 'Type', 'Category', 'Amount', 'Description'])

                for trans in self.all_transactions:
                    writer.writerow([
                        trans['date'],
                        trans['transaction_type'],
                        trans['category'],
                        trans['amount'],
                        trans['description']
                    ])

            self.show_export_success_dialog(filename, "CSV")

        except Exception as e:
            print(f"Error exporting CSV: {e}")
            self.show_error_dialog(f"Failed to export CSV: {str(e)}")

    def export_pdf(self):
        """Export transactions and AI suggestions to PDF."""
        try:
            if hasattr(self, 'export_menu'):
                self.export_menu.dismiss()

            from reportlab.lib.pagesizes import letter, A4
            from reportlab.lib import colors
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_CENTER, TA_LEFT

            # Create exports directory
            exports_dir = os.path.join(os.path.expanduser("~"), "AstraFin_Exports")
            os.makedirs(exports_dir, exist_ok=True)

            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(exports_dir, f"financial_report_{timestamp}.pdf")

            # Create PDF
            doc = SimpleDocTemplate(filename, pagesize=A4)
            story = []
            styles = getSampleStyleSheet()

            # Title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#00D9FF'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            story.append(Paragraph("AstraFin Financial Report", title_style))
            story.append(Spacer(1, 0.2*inch))

            # Report info
            app = MDApp.get_running_app()
            info_style = styles['Normal']
            story.append(Paragraph(f"<b>User:</b> {app.current_username}", info_style))
            story.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", info_style))
            story.append(Spacer(1, 0.3*inch))

            # Transaction table
            story.append(Paragraph("<b>Transaction History</b>", styles['Heading2']))
            story.append(Spacer(1, 0.2*inch))

            # Prepare table data
            table_data = [['Date', 'Type', 'Category', 'Amount (₹)', 'Description']]
            for trans in self.all_transactions[:50]:  # Limit to 50 for PDF
                table_data.append([
                    trans['date'],
                    trans['transaction_type'].upper(),
                    trans['category'][:15],
                    f"{trans['amount']:,.2f}",
                    trans['description'][:30] if trans['description'] else "-"
                ])

            # Add table to story
            table_style = TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#00D9FF')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ])

            # Create the table
            transaction_table = Table(table_data)
            transaction_table.setStyle(table_style)

            # Add table to story
            story.append(transaction_table)

            # Build PDF
            doc.build(story)

            self.show_export_success_dialog(filename, "PDF")

        except Exception as e:
            print(f"Error exporting PDF: {e}")
            self.show_error_dialog(f"Failed to export PDF: {str(e)}")

    def show_export_success_dialog(self, filename, format_type):
        """Show success dialog after export."""
        dialog = MDDialog(
            title="✅ Export Successful",
            text=f"{format_type} file has been saved to:\n\n{filename}",
            buttons=[
                MDRaisedButton(
                    text="OK",
                    md_bg_color=(0, 0.85, 1, 1),
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()

    def show_error_dialog(self, message):
        """Show error dialog."""
        dialog = MDDialog(
            title="❌ Export Failed",
            text=message,
            buttons=[
                MDRaisedButton(
                    text="OK",
                    md_bg_color=(0.8, 0.2, 0.2, 1),
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()


# ==================== MAIN APPLICATION CLASS ====================
class AstraFinApp(MDApp):
    """Main application class for AstraFin."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "AstraFin - Personal Finance Manager"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Cyan"
        self.current_user_id = None
        self.current_username = None

    def build(self):
        """Build the application UI."""
        # Set window properties
        Window.size = (414, 736)  # Mobile-like dimensions

        # Create screen manager
        screen_manager = MDScreenManager()

        # Add all screens
        screen_manager.add_widget(LoginScreen())
        screen_manager.add_widget(SignupScreen())
        screen_manager.add_widget(DashboardScreen())
        screen_manager.add_widget(ReportsScreen())
        screen_manager.add_widget(TransactionHistoryScreen())

        # Set initial screen
        screen_manager.current = 'login'

        return screen_manager

    def on_start(self):
        """Called when the application starts."""
        print("✨ AstraFin started successfully!")


# ==================== MAIN ENTRY POINT ====================
if __name__ == '__main__':
    try:
        AstraFinApp().run()
    except Exception as e:
        print(f"❌ Application failed to start: {e}")
        import traceback
        traceback.print_exc()
