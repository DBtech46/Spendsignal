# SpendSignal - Getting Started (5 minutes)

Your SpendSignal app is ready. Here's the fastest way to test it.

## Quick Start

### 1. Run the App

```bash
cd C:/Users/derek/OneDrive/Desktop/spendsignal
python quickstart.py
```

This will:
- ✅ Check Python version
- ✅ Create `.env` file
- ✅ Install dependencies
- ✅ Initialize database
- ✅ Start the server

Visit: `http://localhost:5000`

### 2. Test the Flow

**Sign Up**
- Email: `test@example.com`
- Password: `testpass123`
- Click "Start Free"

**Load Sample Data**
- Go to "Categories"
- Click "Upload"
- Choose `sample_budget.csv`
- Wait for categories to appear

**Classify Expenses**
- Assign each category to Red/Yellow/Green
- Suggested signal shown for each
- Click "Assign Signal"

**View Results**
- Go to "Dashboard"
- See signal breakdown, totals, annualized waste
- Go to "Red Alert" for top waste categories

**Test Paid Features**
- Click "Upgrade"
- Try monthly ($4.99) or annual ($49)
- Use test card: `4242 4242 4242 4242` (any future exp, any 3-digit CVC)
- See confirmation

### 3. Stop the Server

Press `Ctrl+C` to stop.

---

## File Structure

```
spendsignal/
├── app.py                      # Main Flask app
├── requirements.txt            # Python dependencies
├── .env.example               # Env vars template
├── quickstart.py              # Auto setup
├── sample_budget.csv          # Test data
├── README.md                  # Full documentation
├── SETUP_GUIDE.md             # Detailed setup
├── DEPLOYMENT_CHECKLIST.md    # Production launch steps
├── static/
│   └── css/
│       └── style.css          # Custom styling
└── templates/
    ├── base.html              # Base layout
    ├── index.html             # Landing
    ├── login.html             # Login
    ├── register.html          # Register
    ├── dashboard.html         # Main dashboard
    ├── categories.html        # Category management
    ├── red_alert.html         # Red expense analysis
    ├── subscribe.html         # Pricing page
    └── thanks.html            # Post-purchase
```

---

## Key Features Working

✅ **User Auth** - Login/signup with password hashing
✅ **Data Input** - CSV upload (Excel ready when openpyxl installed)
✅ **Categorization** - Red/yellow/green classification
✅ **Dashboard** - Real-time metrics & breakdown
✅ **Red Alert** - Top waste analysis with suggestions
✅ **Payments** - Stripe integration (test mode)
✅ **Database** - SQLite locally (PostgreSQL ready for production)
✅ **UI** - Bootstrap 5 responsive design

---

## What's Connected but Needs API Keys

**Plaid (Optional - Bank Sync)**
- Need: Client ID & Secret from plaid.com
- Add to: `.env`
- Status: Code ready, just needs credentials

**Stripe (Optional - Live Payments)**
- Need: Live keys + Price IDs from stripe.com
- Add to: `.env`
- Status: Code ready, test mode working

---

## Next Steps (By Goal)

### To Test Everything Locally
1. Run quickstart.py ✅
2. Test with sample_budget.csv ✅
3. Try all pages and flows ✅

### To Deploy to Production
1. Read: `SETUP_GUIDE.md`
2. Get Stripe/Plaid production keys
3. Follow: `DEPLOYMENT_CHECKLIST.md`
4. Use Heroku or VPS

### To Launch to Users
1. Complete deployment
2. Add Terms of Service & Privacy Policy
3. Launch on Product Hunt + Reddit
4. Iterate based on feedback

---

## Folder Overview

**Root Level**
- `app.py` - Everything runs from here
- `.env` - Your secrets (never commit!)
- Files ending in `.md` - Documentation

**templates/**
- `.html` files - Web pages user sees
- `base.html` - Template base (header/footer)

**static/css/**
- `style.css` - Custom colors and styling

**Database**
- `spendsignal.db` - Created on first run (SQLite)

---

## Common Commands

```bash
# Start dev server
python app.py

# Or use quickstart
python quickstart.py

# Install a specific package
pip install package_name

# See what's installed
pip list

# Update dependencies
pip install -r requirements.txt --upgrade
```

---

## Testing Checklist

- [ ] Sign up works
- [ ] CSV upload loads categories
- [ ] Can classify all expenses
- [ ] Dashboard shows correct totals
- [ ] Percentages add up to 100%
- [ ] Annualized waste = monthly red × 12
- [ ] Red Alert page shows top reds
- [ ] Upgrade button works
- [ ] Stripe test payment processes
- [ ] Thanks page shows after payment

---

## Debugging Tips

**App won't start?**
```bash
# Clear database and start fresh
rm spendsignal.db
python quickstart.py
```

**Can't upload CSV?**
- Make sure file is `.csv` format
- Column A = Category names
- Column B = Dollar amounts
- See `sample_budget.csv` as example

**Stripe test not working?**
- Use test card: `4242 4242 4242 4242`
- Exp: Any future date
- CVC: Any 3 digits

**Port 5000 already in use?**
- Edit `app.py` last line:
  ```python
  app.run(debug=True, port=5001)  # Change to 5001
  ```

---

## That's It!

You now have a working SaaS app that:
- Enforces spending discipline
- Shows real waste in dollars and years
- Monetizes through Stripe subscriptions
- Scales to thousands of users

Next: Deploy it, get users, and make money! 🚀

Questions? Check `README.md` or `SETUP_GUIDE.md` for more details.
