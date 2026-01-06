# SpendSignal Setup Guide

Complete step-by-step guide to get SpendSignal running locally and deployed to production.

## Prerequisites

- Python 3.8+
- pip
- Git
- A code editor (VS Code, etc.)

## Local Setup (5 minutes)

### Step 1: Clone/Navigate to Project

```bash
cd C:/Users/derek/OneDrive/Desktop/spendsignal
```

### Step 2: Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your values (see below)
```

### Step 5: Run the App

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## API Configuration

### Plaid Setup (For Bank Sync)

**Sandbox Mode (Testing)**

1. Go to [plaid.com](https://plaid.com) and create an account
2. Navigate to Dashboard → Keys
3. Copy your **Client ID** and **Secret** from Sandbox
4. In `.env`, set:
   ```
   PLAID_CLIENT_ID=your_client_id
   PLAID_SECRET=your_secret
   PLAID_ENV=sandbox
   ```
5. Test with credentials:
   - Email: `user_good@plaid.com` (or any email)
   - Username: `user_good`
   - Password: `pass_good`

**Production Mode (Live Users)**

- Switch to Production keys in Plaid dashboard
- Set `PLAID_ENV=production` in `.env`
- Note: Plaid has tiered pricing based on transaction sync volume

### Stripe Setup (For Payments)

**Test Mode**

1. Go to [dashboard.stripe.com](https://dashboard.stripe.com)
2. Toggle on "Test Mode" (top right)
3. Copy **Secret Key** (starts with `sk_test_`)
4. In `.env`, set:
   ```
   STRIPE_SECRET_KEY=sk_test_your_key
   ```
5. Create products:
   - Go to Products → Add Product
   - **Monthly Subscription**:
     - Name: "SpendSignal Monthly"
     - Price: $4.99/month
     - Billing Period: Monthly
     - Save the **Price ID** (starts with `price_`)
   - **Annual Subscription**:
     - Name: "SpendSignal Annual"
     - Price: $49/year
     - Billing Period: Annual
     - Save the **Price ID**
6. In `.env`, set:
   ```
   MONTHLY_PRICE_ID=price_your_monthly_id
   ANNUAL_PRICE_ID=price_your_annual_id
   ```

**Test Payment Cards (Use in checkout)**

- Success: `4242 4242 4242 4242` (exp: any future date, CVC: any 3 digits)
- Fail: `4000 0000 0000 0002`

**Production Mode**

- Switch to Live Mode in Stripe dashboard (requires bank verification)
- Use Live keys instead of Test keys

### Flask Secret Key

Generate a secure key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output to `.env`:

```
SECRET_KEY=your_generated_key_here
```

---

## Environment Variables Checklist

```
# Required
SECRET_KEY=<your_generated_secret>
PLAID_CLIENT_ID=<your_plaid_client_id>
PLAID_SECRET=<your_plaid_secret>
PLAID_ENV=sandbox (or production)
STRIPE_SECRET_KEY=<your_stripe_secret_key>
MONTHLY_PRICE_ID=<your_stripe_monthly_price_id>
ANNUAL_PRICE_ID=<your_stripe_annual_price_id>
```

**Do NOT commit `.env` to Git!** It's already in `.gitignore`.

---

## Test the Full Flow

### Test 1: Sign Up & Login

1. Visit `http://localhost:5000`
2. Click "Start Free"
3. Enter email (e.g., `test@example.com`)
4. Enter password (min 6 chars)
5. Click "Sign Up Free"
6. You're logged in → redirected to dashboard
7. Should see: "No expenses yet. Add categories to get started."

### Test 2: Upload Expenses

Create a test budget file:

**budget.csv**
```
Category,Amount
Rent,1500
Groceries,400
Dining Out,200
Shopping,150
Utilities,100
Netflix,15
Gym,50
```

1. Go to Categories page
2. Click "Upload" button
3. Select your budget.csv
4. See categories appear in "Unassigned Categories"

### Test 3: Classify Expenses

1. Assign signals:
   - Rent → Green
   - Groceries → Green
   - Utilities → Green
   - Dining Out → Red
   - Shopping → Red
   - Netflix → Yellow (cap $15, "Entertainment")
   - Gym → Yellow (cap $50, "Health")
2. Click "Assign Signal" for each
3. Watch them move to their sections

### Test 4: View Dashboard

1. After all assigned, go back to Dashboard
2. Should see:
   - Green: $2,000 (52%)
   - Yellow: $65 (2%)
   - Red: $350 (9%)
   - Total: $3,815
   - Annualized Waste: $4,200

### Test 5: Red Alert

1. Click "Red Alert"
2. See top reds with annualized projections
3. See actionable suggestions (emergency fund, debt payoff, etc.)

### Test 6: Subscribe (Free Trial)

1. Click "Upgrade" button
2. See pricing: Monthly ($4.99) & Annual ($49)
3. Click "Choose Monthly"
4. Use test card: `4242 4242 4242 4242`
5. Exp: Any future date, CVC: Any 3 digits
6. Complete checkout
7. Should see "Subscription successful!"
8. Return to dashboard → Paid features now available

---

## Deployment

### Option 1: Heroku (Free Tier - Recommended for MVP)

**Prerequisites:**
- Heroku CLI installed
- Git installed
- GitHub account (optional)

**Steps:**

```bash
# 1. Login to Heroku
heroku login

# 2. Create app
heroku create your-app-name-here

# 3. Set environment variables
heroku config:set SECRET_KEY=<your_secret>
heroku config:set PLAID_CLIENT_ID=<your_id>
heroku config:set PLAID_SECRET=<your_secret>
heroku config:set PLAID_ENV=production
heroku config:set STRIPE_SECRET_KEY=<your_key>
heroku config:set MONTHLY_PRICE_ID=<your_id>
heroku config:set ANNUAL_PRICE_ID=<your_id>

# 4. Deploy
git init
git add .
git commit -m "Initial commit: SpendSignal MVP"
git push heroku main

# 5. Open app
heroku open
```

**Scale Database to PostgreSQL (When Users Grow)**

```bash
heroku addons:create heroku-postgresql:hobby-dev
```

Update `app.py`:
```python
import os
os.environ['DATABASE_URL'] = os.environ.get('DATABASE_URL', 'sqlite:///spendsignal.db')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL'].replace('postgres://', 'postgresql://')
```

### Option 2: VPS Deployment (DigitalOcean, AWS, Linode)

1. Rent a VPS ($5-10/month)
2. SSH in and run:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip nginx
   cd /opt
   git clone your-repo
   cd spendsignal
   pip install -r requirements.txt
   # Set .env vars
   gunicorn app:app -b 0.0.0.0:8000 &
   ```
3. Configure Nginx as reverse proxy
4. Set up SSL with Let's Encrypt

### Option 3: Docker

**Dockerfile**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:$PORT"]
```

```bash
docker build -t spendsignal .
docker run -p 5000:5000 -e SECRET_KEY=your_key spendsignal
```

---

## Domain Setup

### Buy a Domain

Options:
- Google Domains: ~$12/year
- Namecheap: ~$8/year
- GoDaddy: ~$10/year

Choose: `spendsignal.app` or `spendsignal.io`

### Point Domain to Heroku

1. In Heroku dashboard, go to Settings → Domains
2. Add your domain
3. Copy the DNS target (e.g., `your-app.herokuapp.com`)
4. In your domain registrar, go to DNS settings
5. Add CNAME record:
   - Name: `www`
   - Value: `your-app.herokuapp.com`
6. Add A record (for root domain):
   - Name: `@`
   - Value: `184.169.135.49` (Heroku's IP - check docs for current)
7. Wait 5-30 minutes for DNS propagation
8. Visit `https://spendsignal.app`

---

## Monitoring & Maintenance

### Check Logs (Heroku)

```bash
heroku logs --tail
```

### Monitor Users

```bash
# SSH to Heroku dyno and check database
heroku run python
>>> from app import User
>>> User.query.count()
```

### Update Dependencies

```bash
pip install --upgrade -r requirements.txt
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update dependencies"
git push heroku main
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'plaid'"

**Solution:**
```bash
pip install plaid-python
# or install all
pip install -r requirements.txt
```

### Issue: Database file not found

**Solution:**
```bash
# In Flask shell
from app import db
db.create_all()
```

### Issue: Plaid connection fails

**Checklist:**
- [ ] PLAID_CLIENT_ID is correct
- [ ] PLAID_SECRET is correct
- [ ] PLAID_ENV is set to `sandbox` (for testing)
- [ ] Using test credentials: `user_good` / `pass_good`

### Issue: Stripe payments not working

**Checklist:**
- [ ] Using Test Mode keys (starts with `sk_test_`)
- [ ] MONTHLY_PRICE_ID is a valid Stripe Price ID
- [ ] ANNUAL_PRICE_ID is a valid Stripe Price ID
- [ ] Using test card: `4242 4242 4242 4242`

### Issue: App runs locally but fails on Heroku

**Common Causes:**
1. Missing environment variables → check `heroku config`
2. Database issues → `heroku run python` and test DB connection
3. Port not set → Add `port = int(os.environ.get('PORT', 5000))`

**Fix:**
```bash
heroku logs --tail  # See real-time logs
heroku run bash     # SSH into dyno
```

---

## Next Steps

1. ✅ Local testing complete
2. ✅ Deploy to Heroku
3. ✅ Set up domain
4. ⏭️ **Marketing**: Launch on Product Hunt, share on Reddit/IH
5. ⏭️ **Iterate**: Collect user feedback, fix bugs, add features
6. ⏭️ **Scale**: Move to PostgreSQL, add CDN, monitor performance

---

## Support

- GitHub Issues: Report bugs
- Email: derek@spendsignal.app
- Stripe Support: support.stripe.com
- Plaid Support: support.plaid.com

Good luck! 🚀
