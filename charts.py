"""
Charts Module for AstraFin Personal Finance Manager
Generates visualizations using matplotlib for financial data analysis.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend for Kivy integration
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
from io import BytesIO
from typing import List, Dict, Optional, Tuple
from datetime import datetime


class ChartGenerator:
    """
    Generates various charts for financial visualization:
    - Pie charts for expense distribution
    - Line charts for income/expense trends
    - Scatter plots for spending patterns
    - Bar charts for category comparisons
    """

    def __init__(self):
        """Initialize chart generator with dark theme."""
        # Set dark theme for futuristic look
        plt.style.use('dark_background')
        self.primary_color = '#00D9FF'
        self.secondary_color = '#FF6B9D'
        self.success_color = '#00FF88'
        self.warning_color = '#FFD700'
        self.danger_color = '#FF4757'

    def generate_expense_pie_chart(self, expenses_by_category: List[Dict],
                                   title: str = "Expense Distribution") -> BytesIO:
        """
        Generate a pie chart for expense distribution.

        Args:
            expenses_by_category: List of {'category': str, 'total': float}
            title: Chart title

        Returns:
            BytesIO object containing the chart image
        """
        fig, ax = plt.subplots(figsize=(10, 8), facecolor='#1a1a1a')
        ax.set_facecolor('#1a1a1a')

        if not expenses_by_category:
            ax.text(0.5, 0.5, 'No expense data available',
                   ha='center', va='center', fontsize=16, color='white')
            ax.axis('off')
        else:
            categories = [item['category'] for item in expenses_by_category]
            amounts = [item['total'] for item in expenses_by_category]

            # Generate vibrant colors
            colors = plt.cm.Set3(np.linspace(0, 1, len(categories)))

            wedges, texts, autotexts = ax.pie(
                amounts,
                labels=categories,
                autopct='%1.1f%%',
                startangle=90,
                colors=colors,
                textprops={'color': 'white', 'fontsize': 11, 'weight': 'bold'},
                explode=[0.05] * len(categories)  # Slightly separate slices
            )

            # Make percentage text bold and larger
            for autotext in autotexts:
                autotext.set_color('black')
                autotext.set_fontsize(10)
                autotext.set_weight('bold')

            ax.set_title(title, fontsize=18, color=self.primary_color, weight='bold', pad=20)

        # Save to BytesIO
        buf = BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', facecolor='#1a1a1a', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return buf

    def generate_trend_line_chart(self, data_points: List[Dict],
                                  title: str = "Income vs Expense Trend",
                                  x_label: str = "Date",
                                  y_label: str = "Amount") -> BytesIO:
        """
        Generate a line chart showing trends over time.

        Args:
            data_points: List of {'date': str, 'income': float, 'expense': float}
            title: Chart title
            x_label: X-axis label
            y_label: Y-axis label

        Returns:
            BytesIO object containing the chart image
        """
        fig, ax = plt.subplots(figsize=(12, 7), facecolor='#1a1a1a')
        ax.set_facecolor('#1a1a1a')

        if not data_points:
            ax.text(0.5, 0.5, 'No trend data available',
                   ha='center', va='center', fontsize=16, color='white')
            ax.axis('off')
        else:
            dates = [item['date'] for item in data_points]
            income = [item.get('income', 0) for item in data_points]
            expense = [item.get('expense', 0) for item in data_points]

            # Plot lines
            ax.plot(dates, income, marker='o', linewidth=2.5, markersize=8,
                   color=self.success_color, label='Income', linestyle='-')
            ax.plot(dates, expense, marker='s', linewidth=2.5, markersize=8,
                   color=self.danger_color, label='Expense', linestyle='-')

            # Fill area between lines
            ax.fill_between(range(len(dates)), income, expense,
                           where=[i >= e for i, e in zip(income, expense)],
                           alpha=0.3, color=self.success_color, label='Surplus')
            ax.fill_between(range(len(dates)), income, expense,
                           where=[i < e for i, e in zip(income, expense)],
                           alpha=0.3, color=self.danger_color, label='Deficit')

            ax.set_xlabel(x_label, fontsize=12, color='white', weight='bold')
            ax.set_ylabel(y_label, fontsize=12, color='white', weight='bold')
            ax.set_title(title, fontsize=18, color=self.primary_color, weight='bold', pad=20)
            ax.legend(loc='upper left', framealpha=0.9, facecolor='#2a2a2a')
            ax.grid(True, alpha=0.2, linestyle='--')
            ax.tick_params(colors='white')

            # Format y-axis with currency
            ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))

            # Rotate x-axis labels
            plt.xticks(rotation=45, ha='right')

        # Save to BytesIO
        buf = BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', facecolor='#1a1a1a', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return buf

    def generate_scatter_plot(self, transactions: List[Dict],
                             title: str = "Transaction Scatter Plot") -> BytesIO:
        """
        Generate a scatter plot showing transaction patterns.

        Args:
            transactions: List of transaction dictionaries
            title: Chart title

        Returns:
            BytesIO object containing the chart image
        """
        fig, ax = plt.subplots(figsize=(12, 7), facecolor='#1a1a1a')
        ax.set_facecolor('#1a1a1a')

        if not transactions:
            ax.text(0.5, 0.5, 'No transaction data available',
                   ha='center', va='center', fontsize=16, color='white')
            ax.axis('off')
        else:
            # Separate income and expenses
            income_data = [t for t in transactions if t['transaction_type'] == 'income']
            expense_data = [t for t in transactions if t['transaction_type'] == 'expense']

            # Plot income
            if income_data:
                income_dates = list(range(len(income_data)))
                income_amounts = [t['amount'] for t in income_data]
                ax.scatter(income_dates, income_amounts, s=100, alpha=0.7,
                          color=self.success_color, marker='^', label='Income',
                          edgecolors='white', linewidth=1)

            # Plot expenses
            if expense_data:
                expense_dates = list(range(len(expense_data)))
                expense_amounts = [t['amount'] for t in expense_data]
                ax.scatter(expense_dates, expense_amounts, s=100, alpha=0.7,
                          color=self.danger_color, marker='o', label='Expense',
                          edgecolors='white', linewidth=1)

            ax.set_xlabel('Transaction Index', fontsize=12, color='white', weight='bold')
            ax.set_ylabel('Amount (₹)', fontsize=12, color='white', weight='bold')
            ax.set_title(title, fontsize=18, color=self.primary_color, weight='bold', pad=20)
            ax.legend(loc='upper left', framealpha=0.9, facecolor='#2a2a2a')
            ax.grid(True, alpha=0.2, linestyle='--')
            ax.tick_params(colors='white')

            # Format y-axis with currency
            ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))

        # Save to BytesIO
        buf = BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', facecolor='#1a1a1a', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return buf

    def generate_category_bar_chart(self, categories_data: List[Dict],
                                   title: str = "Spending by Category",
                                   color_scheme: str = 'expense') -> BytesIO:
        """
        Generate a bar chart comparing categories.

        Args:
            categories_data: List of {'category': str, 'total': float}
            title: Chart title
            color_scheme: 'expense' or 'income' for color selection

        Returns:
            BytesIO object containing the chart image
        """
        fig, ax = plt.subplots(figsize=(12, 7), facecolor='#1a1a1a')
        ax.set_facecolor('#1a1a1a')

        if not categories_data:
            ax.text(0.5, 0.5, 'No category data available',
                   ha='center', va='center', fontsize=16, color='white')
            ax.axis('off')
        else:
            categories = [item['category'] for item in categories_data]
            amounts = [item['total'] for item in categories_data]

            # Choose color based on scheme
            bar_color = self.danger_color if color_scheme == 'expense' else self.success_color

            # Create bars
            bars = ax.bar(categories, amounts, color=bar_color, alpha=0.8,
                         edgecolor='white', linewidth=1.5)

            # Add value labels on top of bars
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'₹{height:,.0f}',
                       ha='center', va='bottom', fontsize=10, color='white', weight='bold')

            ax.set_xlabel('Category', fontsize=12, color='white', weight='bold')
            ax.set_ylabel('Amount (₹)', fontsize=12, color='white', weight='bold')
            ax.set_title(title, fontsize=18, color=self.primary_color, weight='bold', pad=20)
            ax.grid(True, axis='y', alpha=0.2, linestyle='--')
            ax.tick_params(colors='white')

            # Format y-axis with currency
            ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))

            # Rotate x-axis labels
            plt.xticks(rotation=45, ha='right')

        # Save to BytesIO
        buf = BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', facecolor='#1a1a1a', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return buf

    def generate_50_30_20_chart(self, breakdown: Dict) -> BytesIO:
        """
        Generate a specialized chart for 50/30/20 rule visualization.

        Args:
            breakdown: Dictionary with 'needs', 'wants', 'savings' data

        Returns:
            BytesIO object containing the chart image
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), facecolor='#1a1a1a')
        ax1.set_facecolor('#1a1a1a')
        ax2.set_facecolor('#1a1a1a')

        # Left chart: Actual vs Ideal percentages
        categories = ['Needs', 'Wants', 'Savings']
        ideal = [50, 30, 20]
        actual = [
            breakdown['needs']['percentage'],
            breakdown['wants']['percentage'],
            breakdown['savings']['percentage']
        ]

        x = np.arange(len(categories))
        width = 0.35

        bars1 = ax1.bar(x - width/2, ideal, width, label='Ideal (50/30/20)',
                       color=self.primary_color, alpha=0.8, edgecolor='white', linewidth=1)
        bars2 = ax1.bar(x + width/2, actual, width, label='Your Actual',
                       color=self.warning_color, alpha=0.8, edgecolor='white', linewidth=1)

        ax1.set_ylabel('Percentage (%)', fontsize=12, color='white', weight='bold')
        ax1.set_title('50/30/20 Rule Adherence', fontsize=14, color=self.primary_color, weight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(categories)
        ax1.legend(framealpha=0.9, facecolor='#2a2a2a')
        ax1.grid(True, axis='y', alpha=0.2, linestyle='--')
        ax1.tick_params(colors='white')

        # Right chart: Pie chart of actual spending
        amounts = [
            breakdown['needs']['amount'],
            breakdown['wants']['amount'],
            breakdown['savings']['amount']
        ]

        colors = [self.danger_color, self.warning_color, self.success_color]
        wedges, texts, autotexts = ax2.pie(
            amounts,
            labels=categories,
            autopct='%1.1f%%',
            colors=colors,
            textprops={'color': 'white', 'fontsize': 11, 'weight': 'bold'},
            explode=[0.05, 0.05, 0.05]
        )

        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontsize(10)
            autotext.set_weight('bold')

        ax2.set_title('Your Spending Distribution', fontsize=14, color=self.primary_color, weight='bold')

        # Save to BytesIO
        buf = BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', facecolor='#1a1a1a', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return buf


# Singleton instance
_chart_generator = None


def get_chart_generator() -> ChartGenerator:
    """Get singleton chart generator instance."""
    global _chart_generator
    if _chart_generator is None:
        _chart_generator = ChartGenerator()
    return _chart_generator

