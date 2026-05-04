from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta, datetime
from .models import Expense
import calendar
import csv
from django.http import HttpResponse
from io import BytesIO


def get_dashboard_stats(user):
    """Calculate dashboard statistics for a user"""
    expenses = Expense.objects.filter(owner=user)

    # Total balance (total expenses)
    total_balance = expenses.aggregate(total=Sum("amount"))["total"] or 0

    # Current month spending
    current_month = timezone.now().month
    current_year = timezone.now().year
    monthly_spending = (
        expenses.filter(date__year=current_year, date__month=current_month).aggregate(
            total=Sum("amount")
        )["total"]
        or 0
    )

    # Category breakdown
    category_breakdown = (
        expenses.values("category__name")
        .annotate(total=Sum("amount"), count=Count("id"))
        .order_by("-total")
    )

    # Average per expense
    expense_count = expenses.count()
    avg_expense = (total_balance / expense_count) if expense_count > 0 else 0

    return {
        "total_balance": total_balance,
        "monthly_spending": monthly_spending,
        "category_breakdown": category_breakdown,
        "expense_count": expense_count,
        "avg_expense": avg_expense,
    }


def get_chart_data(user):
    """Get data for charts"""
    expenses = Expense.objects.filter(owner=user)

    # Pie chart data (category-wise)
    category_data = (
        expenses.values("category__name")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    pie_chart_labels = [
        item["category__name"] or "Uncategorized" for item in category_data
    ]
    pie_chart_data = [float(item["total"]) for item in category_data]

    # Line chart data (last 6 months trends)
    today = timezone.now().date()

    monthly_trends = []
    month_labels = []

    for i in range(5, -1, -1):
        # Calculate month and year
        month = today.month - i
        year = today.year
        while month <= 0:
            month += 12
            year -= 1

        month_expenses = (
            expenses.filter(date__year=year, date__month=month).aggregate(
                total=Sum("amount")
            )["total"]
            or 0
        )

        monthly_trends.append(float(month_expenses))
        month_labels.append(calendar.month_name[month][:3])

    return {
        "pie_labels": pie_chart_labels,
        "pie_data": pie_chart_data,
        "line_labels": month_labels,
        "line_data": monthly_trends,
    }


def export_expenses_to_csv(user, queryset):
    """Export expenses to a beautifully formatted Excel (.xlsx) file"""
    try:
        import openpyxl
        from openpyxl.styles import (
            Font, PatternFill, Alignment, Border, Side, numbers
        )
        from openpyxl.utils import get_column_letter

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Expenses"

        # ── Colour palette ────────────────────────────────
        PURPLE      = "FF667EEA"   # header bg
        PURPLE_DARK = "FF764BA2"   # header border
        WHITE       = "FFFFFFFF"
        ROW_ALT     = "FFF5F3FF"   # alternating row tint
        TEXT_DARK   = "FF1E1E2E"
        TEXT_GREY   = "FF6B7280"
        GREEN_FILL  = "FFD1FAE5"   # positive amount cell
        RED_FILL    = "FFFEE2E2"   # negative / large amount

        thin   = Side(style="thin",   color="FFD1D5DB")
        medium = Side(style="medium", color=PURPLE_DARK)

        def cell_border(top=None, bottom=None, left=None, right=None):
            return Border(top=top, bottom=bottom, left=left, right=right)

        # ── Title row ─────────────────────────────────────
        ws.merge_cells("A1:E1")
        title_cell = ws["A1"]
        title_cell.value = f"💰 Expense Report — {user.get_full_name() or user.username}"
        title_cell.font = Font(name="Calibri", bold=True, size=16, color=WHITE)
        title_cell.fill = PatternFill("solid", fgColor=PURPLE)
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 36

        # ── Subtitle / generated date row ─────────────────
        ws.merge_cells("A2:E2")
        sub_cell = ws["A2"]
        sub_cell.value = f"Generated on {timezone.now().strftime('%d %B %Y at %I:%M %p')}"
        sub_cell.font = Font(name="Calibri", italic=True, size=10, color=WHITE)
        sub_cell.fill = PatternFill("solid", fgColor=PURPLE_DARK)
        sub_cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[2].height = 20

        # Empty separator row
        ws.row_dimensions[3].height = 8

        # ── Column headers (row 4) ─────────────────────────
        HEADERS = ["#", "Date", "Category", "Description", "Amount (₹)"]
        COL_WIDTHS = [6, 14, 18, 40, 16]

        for col_i, (header, width) in enumerate(zip(HEADERS, COL_WIDTHS), start=1):
            cell = ws.cell(row=4, column=col_i, value=header)
            cell.font = Font(name="Calibri", bold=True, size=11, color=WHITE)
            cell.fill = PatternFill("solid", fgColor=PURPLE)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=False)
            cell.border = Border(
                bottom=Side(style="medium", color=PURPLE_DARK),
                top=Side(style="medium", color=PURPLE_DARK),
            )
            ws.column_dimensions[get_column_letter(col_i)].width = width

        ws.row_dimensions[4].height = 26

        # ── Data rows ─────────────────────────────────────
        expenses_list = list(queryset.order_by("-date"))
        total_amount = 0

        for row_i, expense in enumerate(expenses_list, start=5):
            is_alt = (row_i % 2 == 0)
            row_bg = ROW_ALT if is_alt else WHITE
            amount = float(expense.amount)
            total_amount += amount

            row_data = [
                row_i - 4,                                           # #
                expense.date.strftime("%d %b %Y"),                   # Date
                expense.category.name if expense.category else "—",  # Category
                expense.description,                                  # Description
                amount,                                              # Amount
            ]

            for col_i, value in enumerate(row_data, start=1):
                cell = ws.cell(row=row_i, column=col_i, value=value)
                cell.font = Font(name="Calibri", size=10, color=TEXT_DARK)
                cell.fill = PatternFill("solid", fgColor=row_bg[2:] if row_bg.startswith("FF") else row_bg)
                cell.border = cell_border(
                    bottom=Side(style="thin", color="FFE5E7EB"),
                )

                # Column-specific alignment & format
                if col_i == 1:   # #
                    cell.alignment = Alignment(horizontal="center")
                    cell.font = Font(name="Calibri", size=10, color=TEXT_GREY)
                elif col_i == 2: # Date
                    cell.alignment = Alignment(horizontal="center")
                elif col_i == 3: # Category
                    cell.alignment = Alignment(horizontal="left")
                    cell.font = Font(name="Calibri", size=10, bold=True, color=TEXT_DARK)
                elif col_i == 4: # Description
                    cell.alignment = Alignment(horizontal="left", wrap_text=False)
                elif col_i == 5: # Amount
                    cell.number_format = '#,##0.00'
                    cell.alignment = Alignment(horizontal="right")
                    # Highlight large amounts
                    if amount >= 5000:
                        cell.fill = PatternFill("solid", fgColor="FFFEE2E2")
                        cell.font = Font(name="Calibri", size=10, bold=True, color="FFB91C1C")
                    elif amount >= 1000:
                        cell.fill = PatternFill("solid", fgColor="FFFFF7ED")
                        cell.font = Font(name="Calibri", size=10, bold=True, color="FFC2410C")

            ws.row_dimensions[row_i].height = 20

        # ── Total row ─────────────────────────────────────
        total_row = len(expenses_list) + 5
        ws.row_dimensions[total_row].height = 28

        # Empty cols
        for col_i in range(1, 5):
            cell = ws.cell(row=total_row, column=col_i)
            cell.fill = PatternFill("solid", fgColor="FFF5F3FF")
            cell.border = Border(
                top=Side(style="medium", color=PURPLE_DARK),
                bottom=Side(style="medium", color=PURPLE_DARK),
            )

        # TOTAL label
        label_cell = ws.cell(row=total_row, column=4, value="TOTAL")
        label_cell.font = Font(name="Calibri", bold=True, size=11, color=PURPLE[2:])
        label_cell.alignment = Alignment(horizontal="right", vertical="center")
        label_cell.fill = PatternFill("solid", fgColor="FFF5F3FF")
        label_cell.border = Border(
            top=Side(style="medium", color=PURPLE_DARK),
            bottom=Side(style="medium", color=PURPLE_DARK),
        )

        # TOTAL value
        total_cell = ws.cell(row=total_row, column=5, value=total_amount)
        total_cell.font = Font(name="Calibri", bold=True, size=12, color=PURPLE[2:])
        total_cell.number_format = '#,##0.00'
        total_cell.alignment = Alignment(horizontal="right", vertical="center")
        total_cell.fill = PatternFill("solid", fgColor="FFE0E7FF")
        total_cell.border = Border(
            top=Side(style="medium", color=PURPLE_DARK),
            bottom=Side(style="medium", color=PURPLE_DARK),
            left=Side(style="medium", color=PURPLE_DARK),
        )

        # ── Summary sheet ──────────────────────────────────
        ws_sum = wb.create_sheet("Summary")
        ws_sum.column_dimensions["A"].width = 28
        ws_sum.column_dimensions["B"].width = 20

        ws_sum.merge_cells("A1:B1")
        h = ws_sum["A1"]
        h.value = "📊 Summary"
        h.font = Font(name="Calibri", bold=True, size=14, color=WHITE)
        h.fill = PatternFill("solid", fgColor=PURPLE)
        h.alignment = Alignment(horizontal="center", vertical="center")
        ws_sum.row_dimensions[1].height = 30

        summary_data = [
            ("Total Expenses",    f"₹{total_amount:,.2f}"),
            ("Number of Records", len(expenses_list)),
            ("Average per Entry", f"₹{(total_amount/len(expenses_list)):,.2f}" if expenses_list else "₹0.00"),
            ("Period",            f"{expenses_list[-1].date.strftime('%d %b %Y')} → {expenses_list[0].date.strftime('%d %b %Y')}" if expenses_list else "N/A"),
            ("Exported On",       timezone.now().strftime('%d %b %Y %I:%M %p')),
        ]

        for r, (label, value) in enumerate(summary_data, start=2):
            lc = ws_sum.cell(row=r, column=1, value=label)
            vc = ws_sum.cell(row=r, column=2, value=str(value))
            lc.font = Font(name="Calibri", bold=True, size=10, color=TEXT_DARK)
            vc.font = Font(name="Calibri", size=10, color=TEXT_DARK)
            lc.alignment = Alignment(vertical="center")
            vc.alignment = Alignment(horizontal="right", vertical="center")
            row_color = "FFF5F3FF" if r % 2 == 0 else "FFFFFFFF"
            lc.fill = PatternFill("solid", fgColor=row_color)
            vc.fill = PatternFill("solid", fgColor=row_color)
            lc.border = cell_border(bottom=thin)
            vc.border = cell_border(bottom=thin)
            ws_sum.row_dimensions[r].height = 22

        # ── Freeze panes & save ────────────────────────────
        ws.freeze_panes = "A5"   # freeze header rows

        output = BytesIO()
        wb.save(output)
        output.seek(0)

        filename = f"expenses_{timezone.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        response = HttpResponse(
            output.read(),
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        response["Content-Disposition"] = f'attachment; filename="{filename}"'
        return response

    except ImportError:
        # Fallback to plain CSV if openpyxl somehow not installed
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = (
            f'attachment; filename="expenses_{timezone.now().strftime("%Y%m%d_%H%M%S")}.csv"'
        )
        writer = csv.writer(response)
        writer.writerow(["#", "Date", "Category", "Description", "Amount"])
        for i, expense in enumerate(queryset, start=1):
            writer.writerow([
                i,
                expense.date.strftime("%Y-%m-%d"),
                expense.category.name if expense.category else "Uncategorized",
                expense.description,
                str(expense.amount),
            ])
        return response
