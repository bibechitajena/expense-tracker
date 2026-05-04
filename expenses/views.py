from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum
from django.http import HttpResponse
from .models import Expense, Category
from .forms import ExpenseForm, CategoryForm, DateRangeForm
from .utils import get_dashboard_stats, get_chart_data, export_expenses_to_csv
import csv
from datetime import datetime


@login_required
def dashboard(request):
    """Main dashboard view"""
    stats = get_dashboard_stats(request.user)
    chart_data = get_chart_data(request.user)
    recent_expenses = Expense.objects.filter(owner=request.user)[:5]

    # Get user's currency preference
    currency = request.user.profile.currency

    context = {
        "stats": stats,
        "chart_data": chart_data,
        "recent_expenses": recent_expenses,
        "currency": currency,
        "page_title": "Dashboard",
    }
    return render(request, "expenses/dashboard.html", context)


@login_required
def expense_list(request):
    """List all expenses with search and filter"""
    expenses = Expense.objects.filter(owner=request.user)
    form = DateRangeForm(request.GET or None)

    if form.is_valid():
        start_date = form.cleaned_data["start_date"]
        end_date = form.cleaned_data["end_date"]
        search = form.cleaned_data["search"]

        if start_date:
            expenses = expenses.filter(date__gte=start_date)
        if end_date:
            expenses = expenses.filter(date__lte=end_date)
        if search:
            expenses = expenses.filter(description__icontains=search)

    # Calculate total
    total = expenses.aggregate(total=Sum("amount"))["total"] or 0

    # Get user's currency preference
    currency = request.user.profile.currency

    context = {
        "expenses": expenses,
        "form": form,
        "total": total,
        "currency": currency,
        "page_title": "Expenses",
    }
    return render(request, "expenses/expense_list.html", context)


@login_required
def expense_create(request):
    """Create a new expense"""
    if request.method == "POST":
        form = ExpenseForm(request.user, request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.owner = request.user
            expense.save()
            messages.success(request, "Expense added successfully!")
            return redirect("expenses:expense_list")
    else:
        form = ExpenseForm(user=request.user)

    context = {"form": form, "page_title": "Add Expense"}
    return render(request, "expenses/expense_form.html", context)


@login_required
def expense_update(request, pk):
    """Update an existing expense"""
    expense = get_object_or_404(Expense, pk=pk, owner=request.user)

    if request.method == "POST":
        form = ExpenseForm(request.user, request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated successfully!")
            return redirect("expenses:expense_list")
    else:
        form = ExpenseForm(user=request.user, instance=expense)

    context = {"form": form, "expense": expense, "page_title": "Edit Expense"}
    return render(request, "expenses/expense_form.html", context)


@login_required
def expense_delete(request, pk):
    """Delete an expense (POST only)"""
    if request.method == "POST":
        expense = get_object_or_404(Expense, pk=pk, owner=request.user)
        expense.delete()
        messages.success(request, "Expense deleted successfully!")
    return redirect("expenses:expense_list")


@login_required
def category_list(request):
    """List all categories"""
    categories = Category.objects.filter(user=request.user)

    # Get expense count for each category
    for category in categories:
        category.expense_count = Expense.objects.filter(
            owner=request.user, category=category
        ).count()

    context = {"categories": categories, "page_title": "Categories"}
    return render(request, "expenses/category_list.html", context)


@login_required
def category_create(request):
    """Create a new category"""
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, "Category created successfully!")
            return redirect("expenses:category_list")
    else:
        form = CategoryForm()

    context = {"form": form, "page_title": "Add Category"}
    return render(request, "expenses/category_form.html", context)


@login_required
def category_delete(request, pk):
    """Delete a category (POST only)"""
    if request.method == "POST":
        category = get_object_or_404(Category, pk=pk, user=request.user)

        # Check if category has expenses
        if Expense.objects.filter(owner=request.user, category=category).exists():
            messages.error(
                request,
                "Cannot delete category with existing expenses. Please reassign expenses first.",
            )
        else:
            category.delete()
            messages.success(request, "Category deleted successfully!")

    return redirect("expenses:category_list")


@login_required
def export_expenses(request):
    """Export expenses to CSV"""
    expenses = Expense.objects.filter(owner=request.user)

    # Apply filters if provided
    form = DateRangeForm(request.GET or None)
    if form.is_valid():
        start_date = form.cleaned_data["start_date"]
        end_date = form.cleaned_data["end_date"]
        search = form.cleaned_data["search"]

        if start_date:
            expenses = expenses.filter(date__gte=start_date)
        if end_date:
            expenses = expenses.filter(date__lte=end_date)
        if search:
            expenses = expenses.filter(description__icontains=search)

    return export_expenses_to_csv(request.user, expenses)

    # Create CSV response
    response = HttpResponse(content_type="text/csv")
    response[
        "Content-Disposition"
    ] = f'attachment; filename="expenses_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'

    writer = csv.writer(response)
    writer.writerow(["Date", "Category", "Description", "Amount"])

    for expense in expenses:
        writer.writerow(
            [
                expense.date.strftime("%Y-%m-%d"),
                expense.category.name if expense.category else "Uncategorized",
                expense.description,
                str(expense.amount),
            ]
        )

    return response
