# Professional Expense Tracker Web Application

A comprehensive Django-based expense tracking application with user authentication, multi-currency support, dark mode, data visualization, and advanced features.

## ✨ Features

### Core Features
- **User Authentication**: Secure register, login, and logout functionality
- **Expense Management**: Create, read, update, and delete expenses with ease
- **Category Management**: Organize expenses with user-defined custom categories
- **Dashboard**: Beautiful visual overview with real-time statistics and analytics

### Advanced Features
- **🌍 Multi-Currency Support**: Track expenses in 24+ currencies (INR, USD, EUR, GBP, CAD, AUD, JPY, CHF, CNY, and 15+ more)
- **🌓 Dark/Light Mode**: Toggle between light and dark themes with automatic system preference detection
- **📊 Interactive Charts**: 
  - Pie charts for spending by category
  - Line charts for spending trends (last 6 months)
  - Dynamic text colors and enhanced visibility in dark mode
- **🔍 Search & Filter**: Filter expenses by date range and search by description
- **📥 Data Export**: Export all expenses to CSV format for external analysis
- **💱 Currency Conversion**: Display all expenses in your preferred currency
- **⌨️ Keyboard Shortcuts**: Press Ctrl+Shift+D to toggle dark mode instantly
- **📱 Responsive Design**: Fully responsive Bootstrap 5 interface optimized for desktop, tablet, and mobile

## 🛠️ Technology Stack

- **Backend**: Django 6.0.2
- **Frontend**: Bootstrap 5.3.2, Chart.js 4.4.0
- **Styling**: Custom CSS with gradient effects and animations
- **Database**: SQLite (development)
- **Forms**: django-crispy-forms
- **Icons**: Font Awesome 6.4.2
- **Authentication**: Django built-in authentication system

## 📋 Project Structure

```
expense_tracker/
├── expense_tracker/        # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── expenses/               # Main app
│   ├── models.py          # Expense, Category, UserProfile models
│   ├── views.py           # Dashboard, expense list, form views
│   ├── forms.py           # Expense, Category, Preference forms
│   ├── urls.py
│   ├── signals.py         # Auto-create UserProfile on user creation
│   ├── utils.py           # Helper functions for currency conversion
│   ├── templates/         # HTML templates
│   ├── static/            # CSS, JS, images
│   └── migrations/        # Database migrations
├── authentication/        # Auth app
│   ├── views.py          # Register, login views
│   ├── forms.py          # User registration form
│   └── templates/        # Auth templates
├── templates/            # Base templates
├── static/              # Global static files
└── manage.py
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd expense_tracker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv etenv
   # On Windows:
   etenv\Scripts\activate
   # On macOS/Linux:
   source etenv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - **Dashboard**: http://127.0.0.1:8000/
   - **Admin Panel**: http://127.0.0.1:8000/admin/

## 📖 Usage Guide

### Getting Started
1. Register a new account or login with your credentials
2. You'll be automatically added to the dashboard
3. Set your preferred currency in the Preferences page

### Managing Expenses
- **Add Expense**: Click "Add Expense" button, fill in amount, category, date, and description
- **View All Expenses**: Navigate to "All Expenses" to see complete expense history
- **Edit Expense**: Click edit icon on any expense to modify
- **Delete Expense**: Click delete icon to remove an expense
- **Filter & Search**: Use date filters and search bar to find specific expenses

### Categories
- Create custom categories in the "Categories" page
- Organize expenses by category for better tracking
- View spending breakdown by category in the dashboard

### Dashboard Features
- **Stat Cards**: Total balance, monthly spending, total expenses, average expense
- **Spending by Category**: Pie chart showing expense distribution
- **Spending Trends**: Line chart showing monthly spending for the last 6 months
- **Recent Expenses**: Quick view of last 10 expenses

### Theme & Preferences
- **Toggle Dark Mode**: 
  - Click the moon/sun icon in the top toolbar, OR
  - Press Ctrl+Shift+D on keyboard
- **Set Currency**: Go to Preferences and select your preferred currency from 24+ options
- **Theme Persistence**: Your theme preference is saved automatically

### Export Data
- Click "Export Data" button on the dashboard
- All expenses will be downloaded as CSV file
- Import into Excel, Google Sheets, or other tools for analysis

## 🎨 Dark Mode Features

The dark mode includes:
- Beautiful gradient dark blue background (#0a0e27 to #1a1a3e)
- Colorful stat cards with vibrant gradients:
  - **Blue gradient** for Total Balance
  - **Green gradient** for Monthly Spending
  - **Cyan gradient** for Total Expenses
  - **Orange gradient** for Average Expense
- Enhanced chart visibility with dynamic text colors
- White text on colored surfaces for perfect contrast
- Black text on white table rows for readability
- Glowing shadows and smooth transitions

## 💱 Multi-Currency Support

Supported currencies include:
- Indian Rupee (INR) - Default
- US Dollar (USD)
- Euro (EUR)
- British Pound (GBP)
- Canadian Dollar (CAD)
- Australian Dollar (AUD)
- Japanese Yen (JPY)
- Swiss Franc (CHF)
- Chinese Yuan (CNY)
- Mexican Peso (MXN)
- Singapore Dollar (SGD)
- Hong Kong Dollar (HKD)
- Swedish Krona (SEK)
- Norwegian Krone (NOK)
- Danish Krone (DKK)
- Polish Zloty (PLN)
- Czech Koruna (CZK)
- Thai Baht (THB)
- Malaysian Ringgit (MYR)
- Indonesian Rupiah (IDR)
- Philippine Peso (PHP)
- Vietnamese Dong (VND)
- Turkish Lira (TRY)
- Saudi Riyal (SAR)
- UAE Dirham (AED)

## 🔐 Security Features

- Password hashing and secure storage
- User authentication required for all features
- CSRF protection on all forms
- SQLite database for safe data storage
- User data isolation (each user only sees their own expenses)

## 📦 Requirements

See `requirements.txt` for complete dependencies:
```
Django==6.0.2
django-crispy-forms==2.1
crispy-bootstrap5==2.0.2
Pillow==10.1.0
python-decouple==3.8
```

## 🤝 Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created with ❤️ for expense tracking enthusiasts.

## 🆘 Support

For issues or questions:
1. Check the documentation
2. Review existing issues
3. Create a new issue with detailed description

## 🗺️ Roadmap

- [ ] Mobile app version
- [ ] Budget planning and alerts
- [ ] Receipt image upload
- [ ] Recurring expenses
- [ ] Multi-user family tracking
- [ ] Advanced analytics and reports
- [ ] Integration with banking APIs
- [ ] Spending categories insights
- [ ] Monthly budget tracking

## 🎯 Key Improvements & Updates

### Recent Updates (February 2026)
- ✅ Added multi-currency support with 24+ currencies
- ✅ Implemented beautiful dark mode with gradient backgrounds
- ✅ Enhanced chart visibility with dynamic text colors
- ✅ Added theme toggle button to top toolbar
- ✅ Implemented keyboard shortcut (Ctrl+Shift+D) for theme toggle
- ✅ Added colorful stat cards with vibrant gradients
- ✅ Improved mobile responsiveness
- ✅ Enhanced user experience with smooth animations

---

**Last Updated**: February 2026
**Version**: 2.0
