from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import json

# Try to import Plaid and Stripe - may not be installed yet
try:
    import plaid
    from plaid.api import plaid_api
    from plaid.model.link_token_create_request import LinkTokenCreateRequest
    from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
    from plaid.model.products import Products
    from plaid.model.country_code import CountryCode
    from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
    from plaid.model.transactions_sync_request import TransactionsSyncRequest
    PLAID_AVAILABLE = True
except ImportError:
    PLAID_AVAILABLE = False

try:
    import stripe
    STRIPE_AVAILABLE = True
except ImportError:
    STRIPE_AVAILABLE = False

try:
    import openpyxl
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-change-in-production')

# Database configuration - use PostgreSQL in production, SQLite for local development
if os.getenv('DATABASE_URL'):
    # Production: use PostgreSQL
    database_url = os.getenv('DATABASE_URL')
    # Fix postgres:// to postgresql:// for SQLAlchemy 2.0+
    if database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
else:
    # Development: use SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///spendsignal.db'

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Plaid Config
if PLAID_AVAILABLE:
    PLAID_CLIENT_ID = os.getenv('PLAID_CLIENT_ID')
    PLAID_SECRET = os.getenv('PLAID_SECRET')
    PLAID_ENV = os.getenv('PLAID_ENV', 'sandbox')
    plaid_config = plaid.Configuration(host=plaid.Environment.Sandbox if PLAID_ENV == 'sandbox' else plaid.Environment.Development)
    plaid_client = plaid.ApiClient(plaid_config)
    plaid_client.set_default_header('PLAID-CLIENT-ID', PLAID_CLIENT_ID)
    plaid_client.set_default_header('PLAID-SECRET', PLAID_SECRET)
    api_client = plaid_api.PlaidApi(plaid_client)

# Stripe Config
if STRIPE_AVAILABLE:
    stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
    STRIPE_WEBHOOK_SECRET = os.getenv('STRIPE_WEBHOOK_SECRET', '')
MONTHLY_PRICE_ID = os.getenv('MONTHLY_PRICE_ID', 'price_1QQnI0KQpE9j8Z')
ANNUAL_PRICE_ID = os.getenv('ANNUAL_PRICE_ID', 'price_1QQnI0KQpE9j8Z')

# DB Models
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    is_paid = db.Column(db.Boolean, default=False)
    stripe_id = db.Column(db.String(150))
    access_token = db.Column(db.String(150))  # Plaid access token

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    name = db.Column(db.String(150))
    amount = db.Column(db.Float, default=0.0)
    signal = db.Column(db.String(10))  # Red, Yellow, Green
    cap = db.Column(db.Float)  # For Yellow
    justification = db.Column(db.String(500))  # For Yellow
    date = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'amount': self.amount,
            'signal': self.signal,
            'cap': self.cap,
            'justification': self.justification
        }

# Recommendations (best practices-based)
RECOMMENDATIONS = {
    "Housing": "Green", "Rent": "Green", "Mortgage": "Green",
    "Utilities": "Green", "Insurance": "Green", "Medical": "Green",
    "Groceries": "Green", "Basic Food": "Green", "Gas": "Green",
    "Debt Payments": "Green", "Minimum Debt": "Green", "Phone": "Green",
    "Transportation": "Yellow", "Gym": "Yellow", "Streaming": "Yellow",
    "Entertainment": "Yellow", "Travel": "Yellow", "Kids Activities": "Yellow",
    "Dining Out": "Red", "Shopping": "Red", "Subscriptions": "Red",
    "Impulse Buys": "Red", "Luxury": "Red", "Misc": "Red", "Coffee": "Red"
}

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not email or not password:
            flash('Email and password required')
            return render_template('register.html')

        if password != confirm_password:
            flash('Passwords do not match')
            return render_template('register.html')

        if User.query.filter_by(email=email).first():
            flash('Email already registered')
            return render_template('register.html')

        user = User(email=email, password=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        login_user(user)
        return redirect(url_for('dashboard'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid email or password')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/create_link_token', methods=['POST'])
@login_required
def create_link_token():
    if not PLAID_AVAILABLE:
        return jsonify({'error': 'Plaid not configured'}), 400
    try:
        request_data = LinkTokenCreateRequest(
            user=LinkTokenCreateRequestUser(client_user_id=str(current_user.id)),
            client_name="SpendSignal",
            products=[Products('transactions')],
            country_codes=[CountryCode('US')],
            language='en'
        )
        response = api_client.link_token_create(request_data)
        return jsonify({'link_token': response['link_token']})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/exchange_public_token', methods=['POST'])
@login_required
def exchange_public_token():
    if not PLAID_AVAILABLE:
        return jsonify({'error': 'Plaid not configured'}), 400
    try:
        public_token = request.json.get('public_token')
        exchange_request = ItemPublicTokenExchangeRequest(public_token=public_token)
        exchange_response = api_client.item_public_token_exchange(exchange_request)
        current_user.access_token = exchange_response['access_token']
        db.session.commit()
        flash('Bank connected successfully!')
        sync_transactions()  # Auto-sync on link
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def sync_transactions():
    if not current_user.access_token or not PLAID_AVAILABLE:
        return
    try:
        cursor = ''
        added = []
        while True:
            request_data = TransactionsSyncRequest(
                access_token=current_user.access_token,
                cursor=cursor
            )
            response = api_client.transactions_sync(request_data)
            added.extend(response['added'])
            cursor = response['next_cursor']
            if not response['has_more']:
                break

        # Auto-categorize and add to DB (simplified: map Plaid categories)
        for tx in added:
            category_name = tx.get('category', ['Misc'])[0] if tx.get('category') else 'Misc'
            amount = abs(tx['amount'])  # Expenses positive
            # Check if category already exists for user
            existing = Category.query.filter_by(user_id=current_user.id, name=category_name, signal=None).first()
            if not existing:
                cat = Category(user_id=current_user.id, name=category_name, amount=amount)
                db.session.add(cat)
        db.session.commit()
    except Exception as e:
        print(f"Sync error: {e}")

@app.route('/upload_excel', methods=['POST'])
@login_required
def upload_excel():
    if not OPENPYXL_AVAILABLE:
        flash('Excel upload requires openpyxl')
        return redirect(url_for('categories'))

    file = request.files.get('file')
    if file and file.filename.endswith('.xlsx'):
        try:
            import openpyxl
            wb = openpyxl.load_workbook(file)
            sheet = wb.active
            for row in sheet.iter_rows(min_row=2, values_only=True):
                if row[0]:
                    category = str(row[0]).strip()
                    amount = float(row[1]) if row[1] else 0.0
                    # Check if category exists
                    existing = Category.query.filter_by(user_id=current_user.id, name=category).first()
                    if not existing:
                        cat = Category(user_id=current_user.id, name=category, amount=amount)
                        db.session.add(cat)
            db.session.commit()
            flash('Excel loaded successfully - assign signals')
        except Exception as e:
            flash(f'Error loading file: {str(e)}')
    return redirect(url_for('categories'))

@app.route('/dashboard')
@login_required
def dashboard():
    categories = Category.query.filter_by(user_id=current_user.id).all()

    # Check if all categories have signals
    unassigned = [c for c in categories if c.signal is None]
    if unassigned:
        flash(f'{len(unassigned)} categories need signal assignment')
        return redirect(url_for('categories'))

    red_total = sum(c.amount for c in categories if c.signal == 'Red')
    yellow_total = sum(c.amount for c in categories if c.signal == 'Yellow')
    green_total = sum(c.amount for c in categories if c.signal == 'Green')
    total = red_total + yellow_total + green_total

    if total == 0:
        flash('No expenses yet. Add categories to get started.')
        return redirect(url_for('categories'))

    annualized_waste = red_total * 12
    red_percent = (red_total / total * 100) if total else 0
    yellow_percent = (yellow_total / total * 100) if total else 0
    green_percent = (green_total / total * 100) if total else 0

    tip = "Aim for Greens ~50% of spend; cut Reds for 3-6 month emergency fund."

    return render_template('dashboard.html',
                          red_total=red_total,
                          yellow_total=yellow_total,
                          green_total=green_total,
                          total=total,
                          red_percent=round(red_percent, 1),
                          yellow_percent=round(yellow_percent, 1),
                          green_percent=round(green_percent, 1),
                          annualized_waste=round(annualized_waste, 2),
                          tip=tip,
                          is_paid=current_user.is_paid)

@app.route('/categories', methods=['GET', 'POST'])
@login_required
def categories():
    categories = Category.query.filter_by(user_id=current_user.id, signal=None).all()
    reds = Category.query.filter_by(user_id=current_user.id, signal='Red').all()
    yellows = Category.query.filter_by(user_id=current_user.id, signal='Yellow').all()
    greens = Category.query.filter_by(user_id=current_user.id, signal='Green').all()

    suggestions = {c.name: RECOMMENDATIONS.get(c.name, 'Yellow') for c in categories}

    if request.method == 'POST':
        data = request.get_json()
        cat_id = data.get('cat_id')
        signal = data.get('signal')
        cat = Category.query.get(cat_id)

        if cat and cat.user_id == current_user.id:
            cat.signal = signal
            if signal == 'Yellow':
                cat.cap = float(data.get('cap', 0))
                cat.justification = data.get('justification', '')
            db.session.commit()
            return jsonify({'success': True})
        return jsonify({'error': 'Not found'}), 404

    return render_template('categories.html',
                          categories=categories,
                          reds=reds,
                          yellows=yellows,
                          greens=greens,
                          suggestions=suggestions)

@app.route('/red_alert')
@login_required
def red_alert():
    reds = Category.query.filter_by(user_id=current_user.id, signal='Red').order_by(Category.amount.desc()).all()
    if not reds:
        flash('No red expenses - great job!')
        return redirect(url_for('dashboard'))

    total_red = sum(r.amount for r in reds)
    suggestions = [
        f"Cut {reds[0].name} (${reds[0].amount:.2f}/month = ${reds[0].amount * 12:.2f}/year) to build emergency fund",
        f"Redirect savings from eliminating top reds to 4-5% high-yield savings account",
        "Consider debt snowball method: eliminate reds first to free up cash for debt payoff"
    ]

    return render_template('red_alert.html', reds=reds, total_red=total_red, suggestions=suggestions)

# Monetization Routes
@app.route('/subscribe')
@login_required
def subscribe():
    if current_user.is_paid:
        flash('Already subscribed!')
        return redirect(url_for('dashboard'))
    return render_template('subscribe.html')

@app.route('/create_checkout_session', methods=['POST'])
@login_required
def create_checkout_session():
    if not STRIPE_AVAILABLE:
        return jsonify({'error': 'Stripe not configured'}), 400

    try:
        plan = request.json.get('plan')  # 'monthly' or 'annual'
        price_id = MONTHLY_PRICE_ID if plan == 'monthly' else ANNUAL_PRICE_ID
        checkout_session = stripe.checkout.Session.create(
            customer_email=current_user.email,
            payment_method_types=['card'],
            line_items=[{'price': price_id, 'quantity': 1}],
            mode='subscription',
            success_url=url_for('thanks', _external=True),
            cancel_url=url_for('subscribe', _external=True),
            metadata={'user_id': current_user.id}
        )
        return jsonify(id=checkout_session.id)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/webhook', methods=['POST'])
def webhook():
    if not STRIPE_AVAILABLE:
        return '', 400

    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    try:
        event = stripe.Webhook.construct_event(payload, sig_header, STRIPE_WEBHOOK_SECRET)
    except ValueError:
        return '', 400
    except stripe.error.SignatureVerificationError:
        return '', 400

    if event['type'] == 'checkout.session.completed':
        session_data = event['data']['object']
        user = User.query.filter_by(email=session_data['customer_email']).first()
        if user:
            user.is_paid = True
            user.stripe_id = session_data['customer']
            db.session.commit()

    return '', 200

@app.route('/thanks')
def thanks():
    if current_user.is_authenticated:
        current_user.is_paid = True
        db.session.commit()
    return render_template('thanks.html')

# API Routes
@app.route('/api/categories', methods=['GET'])
@login_required
def api_categories():
    categories = Category.query.filter_by(user_id=current_user.id).all()
    return jsonify([c.to_dict() for c in categories])

@app.route('/api/update_category/<int:cat_id>', methods=['PUT'])
@login_required
def api_update_category(cat_id):
    cat = Category.query.get(cat_id)
    if not cat or cat.user_id != current_user.id:
        return jsonify({'error': 'Not found'}), 404

    data = request.get_json()
    cat.signal = data.get('signal', cat.signal)
    if cat.signal == 'Yellow':
        cat.cap = float(data.get('cap', cat.cap or 0))
        cat.justification = data.get('justification', cat.justification)

    db.session.commit()
    return jsonify(cat.to_dict())

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
