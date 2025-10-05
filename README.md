# ESSENCE - E-Commerce Platform

A modern, minimalist Django-based e-commerce platform with seller and customer registration, product management, cart functionality, and order processing.

## 🚀 Features

### Customer Features
- User registration and authentication
- Product browsing and search
- Shopping cart functionality
- Order management and history
- User profile management

### Seller Features
- Seller registration with business details
- Product management (add, edit, delete)
- Order tracking and management
- Sales analytics and dashboard
- Business profile management

### Admin Features
- Complete admin panel
- User and seller approval system
- Order management
- Product category management

## Tech Stack

- **Backend:** Django 4.2+
- **Database:** PostgreSQL (production) / SQLite (development)
- **Static Files:** WhiteNoise
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render

## Local Development Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd ecommerce
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your local settings
   ```

5. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

8. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## Deployment on Render

### Prerequisites
- GitHub account with your code repository
- Render account

### Deployment Steps

1. **Push your code to GitHub:**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Connect to Render:**
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New" → "Blueprint"
   - Connect your GitHub repository
   - Select the repository containing your Django project

3. **Render will automatically:**
   - Detect the `render.yaml` file
   - Create a PostgreSQL database
   - Set up the web service
   - Run the build script (`build.sh`)
   - Deploy your application

4. **Environment Variables:**
   Render will automatically set most environment variables via `render.yaml`, but you can manually add:
   - `SECRET_KEY`: Auto-generated secure key
   - `DEBUG`: Set to `false`
   - `ALLOWED_HOSTS`: Auto-configured with your domain
   - `DATABASE_URL`: Auto-configured with PostgreSQL connection

5. **Access your application:**
   - Your app will be available at: `https://your-service-name.onrender.com`

### Post-Deployment Steps

1. **Create a superuser:**
   - Go to Render Dashboard → Your Service → Shell
   - Run: `python manage.py createsuperuser`

2. **Access admin panel:**
   - Visit: `https://your-app.onrender.com/admin/`
   - Login with superuser credentials

## Project Structure

```
ecommerce/
├── accounts/          # User authentication & profiles
├── cart/             # Shopping cart functionality
├── orders/           # Order management
├── store/            # Product catalog & store
├── static/           # Static assets (CSS, JS, images)
├── templates/        # HTML templates
├── media/            # User uploaded files
├── ecommerce/        # Main project settings
├── manage.py         # Django management script
├── requirements.txt  # Python dependencies
├── render.yaml       # Render deployment configuration
├── build.sh          # Build script for deployment
└── .env.example      # Environment variables template
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Auto-generated |
| `DEBUG` | Debug mode | `False` |
| `ALLOWED_HOSTS` | Allowed host domains | Your Render domain |
| `DATABASE_URL` | Database connection string | PostgreSQL on Render |
- **Order Management**: Complete order processing system
- **Search & Filtering**: Product search and category-based filtering
- **Responsive Design**: Mobile-first approach with modern CSS

### Advanced Features
- **Admin Panel**: Customized Django admin with inline editing
- **Image Gallery**: Multiple product images with thumbnail navigation
- **Price Management**: Compare prices and discount calculations
- **Stock Management**: Real-time inventory tracking
- **AJAX Cart**: Add/remove items without page refresh
- **User Profiles**: Complete user profile management
- **Order History**: Track past orders and order status

## 🛠️ Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (development)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with CSS Grid & Flexbox
- **Icons**: Font Awesome 6
- **Image Processing**: Pillow

## 📁 Project Structure

```
ecommerce/
├── ecommerce/              # Main project directory
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── store/                 # Products and categories app
│   ├── models.py          # Product, Category, ProductImage models
│   ├── views.py           # Product listing, detail views
│   ├── admin.py           # Admin customizations
│   └── urls.py            # Store URL patterns
├── cart/                  # Shopping cart app
│   ├── cart.py            # Cart class and functionality
│   ├── views.py           # Cart AJAX views
│   ├── context_processors.py  # Cart context processor
│   └── urls.py            # Cart URL patterns
├── accounts/              # User management app
│   ├── models.py          # User Profile model
│   ├── views.py           # Authentication views
│   ├── admin.py           # User admin customizations
│   └── urls.py            # Account URL patterns
├── orders/                # Order management app
│   ├── models.py          # Order, OrderItem models
│   ├── views.py           # Checkout and order views
│   ├── admin.py           # Order admin customizations
│   └── urls.py            # Order URL patterns
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── store/             # Store templates
│   ├── cart/              # Cart templates
│   ├── accounts/          # Account templates
│   └── orders/            # Order templates
├── static/                # Static files
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   └── images/            # Static images
├── media/                 # User uploaded files
│   ├── products/          # Product images
│   └── categories/        # Category images
├── requirements.txt       # Python dependencies
└── manage.py             # Django management script
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>

# Or download and extract the project files
```

### 2. Create Virtual Environment
```bash
# Navigate to project directory
cd ecommerce

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser account
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to view the application.

## 🎯 Usage Guide

### Admin Panel
1. Access admin panel at `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Add categories and products with images
4. Manage orders and user accounts

### Adding Sample Data
1. Login to admin panel
2. Create categories (e.g., Electronics, Clothing, Books)
3. Add products with:
   - Name and description
   - Price and compare price (for sales)
   - Category assignment
   - Stock quantity
   - Product images
   - Mark as featured (optional)

### Customer Features
- **Browse Products**: View all products or filter by category
- **Search**: Use the search bar to find specific products
- **Product Details**: View detailed product information
- **Shopping Cart**: Add items, adjust quantities, remove items
- **Checkout**: Complete purchase with shipping information
- **User Account**: Register, login, manage profile, view order history

## 🎨 Customization

### Styling
- Modify `static/css/base.css` for global styles
- Update CSS variables in `:root` for color scheme changes
- Add custom styles in individual CSS files

### Features
- Extend models in respective `models.py` files
- Add new views and URL patterns
- Customize admin interface in `admin.py` files

### Configuration
- Update `settings.py` for different environments
- Modify `requirements.txt` for additional dependencies

## 📱 Responsive Design

The application is built with a mobile-first approach:
- **Mobile**: < 480px
- **Tablet**: 481px - 768px
- **Desktop**: > 768px

## 🔧 Key Components

### Models
- **Category**: Product categories with images
- **Product**: Main product model with pricing and inventory
- **ProductImage**: Additional product images
- **Profile**: Extended user information
- **Order/OrderItem**: Order management system

### Cart System
- Session-based cart storage
- AJAX operations for smooth user experience
- Context processor for cart count in navigation

### Admin Features
- Customized list displays and filters
- Inline editing for related models
- Bulk actions for efficient management

## 🚀 Deployment Considerations

### For Production:
1. Set `DEBUG = False` in settings.py
2. Configure proper database (PostgreSQL recommended)
3. Set up static file serving
4. Configure email backend
5. Add security settings (CSRF, CORS, etc.)
6. Set up media file handling

### Environment Variables:
Consider using python-decouple for:
- SECRET_KEY
- DATABASE_URL
- DEBUG setting
- Email configuration

## 📝 Features to Extend

### Potential Enhancements:
- Payment gateway integration (Stripe, PayPal)
- Email notifications for orders
- Product reviews and ratings
- Wishlist functionality
- Inventory alerts
- Advanced filtering (price range, brand, etc.)
- SEO optimization
- Social media integration
- Coupon/discount system

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is created for educational and portfolio purposes.

## 🙋‍♂️ Support

For questions or issues:
1. Check the Django documentation
2. Review the code comments
3. Test in a clean environment
4. Check browser console for JavaScript errors

---

**Happy Coding!** 🛍️✨