# SpendSignal - Project Files Reference

Complete guide to every file in the SpendSignal project.

---

## Directory Structure

```
spendsignal/
├── app.py                          # Main Flask application (850+ lines)
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
├── quickstart.py                   # Automated setup script
├── Procfile                        # Heroku deployment config
├── sample_budget.csv              # Test data (23 categories)
├── static/
│   └── css/
│       └── style.css              # Custom CSS styling
├── templates/
│   ├── base.html                  # Base template (navbar, footer)
│   ├── index.html                 # Landing page
│   ├── login.html                 # Login form
│   ├── register.html              # Signup form
│   ├── dashboard.html             # Main dashboard
│   ├── categories.html            # Category management
│   ├── red_alert.html             # Red expense analysis
│   ├── subscribe.html             # Pricing page
│   └── thanks.html                # Post-purchase
├── README.md                       # Full documentation (500+ lines)
├── SETUP_GUIDE.md                 # Step-by-step setup
├── DEPLOYMENT_CHECKLIST.md        # Production launch guide
├── GETTING_STARTED.md             # Quick 5-minute start
├── BUILD_SUMMARY.md               # Build overview
└── PROJECT_FILES.md               # This file

Generated (auto-created on first run):
├── instance/
│   └── spendsignal.db             # SQLite database
└── __pycache__/                   # Python compiled cache
```

---

## Root Level Files

### `app.py` - Main Application
**Purpose:** Core Flask application with all backend logic
**Size:** ~850 lines
**Contains:**
- Flask app initialization
- SQLAlchemy models (User, Category)
- Authentication routes (login, register, logout)
- Dashboard & analytics routes
- Category management endpoints
- Stripe payment integration
- Plaid bank sync
- Excel/CSV upload handler
- API endpoints
- Error handling & validation

**Key Routes:**
- `/` - Landing page
- `/register` - Sign up
- `/login` - Log in
- `/dashboard` - Main metrics
- `/categories` - Expense classification
- `/red_alert` - Top waste analysis
- `/subscribe` - Pricing page
- `/create_checkout_session` - Stripe checkout
- `/webhook` - Stripe payment confirmation
- `/api/*` - REST API endpoints

### `requirements.txt` - Dependencies
**Purpose:** Lists all Python packages needed
**Key Packages:**
- `Flask==3.0.0` - Web framework
- `Flask-Login==0.6.3` - User authentication
- `Flask-SQLAlchemy==3.1.1` - Database ORM
- `Werkzeug==3.0.1` - Security utilities
- `python-dotenv==1.0.0` - Environment variables
- `plaid-python==32.0.0` - Bank sync API
- `stripe==7.4.0` - Payment processing
- `openpyxl==3.11.0` - Excel file support
- `gunicorn==21.2.0` - Production server

**Install:** `pip install -r requirements.txt`

### `.env.example` - Environment Template
**Purpose:** Template for sensitive configuration
**Contains:**
- `SECRET_KEY` - Flask session secret (required)
- `PLAID_CLIENT_ID` - Bank sync API ID (optional)
- `PLAID_SECRET` - Bank sync API secret (optional)
- `PLAID_ENV` - Plaid environment (sandbox/production)
- `STRIPE_SECRET_KEY` - Stripe API key (optional)
- `MONTHLY_PRICE_ID` - Stripe monthly price ID (optional)
- `ANNUAL_PRICE_ID` - Stripe annual price ID (optional)

**Usage:**
1. Copy to `.env` (ignored by Git)
2. Add your own values
3. Never commit `.env`

### `.gitignore` - Git Exclusions
**Purpose:** Prevent committing sensitive/unnecessary files
**Excludes:**
- `.env` (secrets)
- `__pycache__/` (Python cache)
- `*.db` (databases)
- `.vscode/` (IDE settings)
- `*.log` (logs)
- `node_modules/` (future frontend)

### `Procfile` - Heroku Config
**Purpose:** Tells Heroku how to run the app
**Content:**
```
web: gunicorn app:app
```
**Usage:** Required for Heroku deployment

### `quickstart.py` - Setup Automation
**Purpose:** Automated setup script for first-time users
**Does:**
- Checks Python version
- Creates `.env` file with generated secret
- Installs dependencies
- Initializes database
- Starts dev server

**Usage:** `python quickstart.py`

### `sample_budget.csv` - Test Data
**Purpose:** Sample expense data for testing
**Format:**
- Column A: Category names
- Column B: Monthly amounts
**Categories:** 23 realistic expenses (rent, groceries, shopping, etc.)

---

## Documentation Files

### `README.md` - Main Documentation
**Purpose:** Complete feature overview & installation guide
**Size:** 500+ lines
**Covers:**
- Feature list
- Quick start instructions
- API key setup (Plaid, Stripe)
- Deployment options
- File structure
- Data models
- Security features
- Troubleshooting
- Support info

**Audience:** Developers & users
**Read First:** Yes

### `SETUP_GUIDE.md` - Detailed Setup
**Purpose:** Step-by-step setup with screenshots
**Size:** 400+ lines
**Covers:**
- Local environment setup
- Virtual environment creation
- Dependency installation
- API key acquisition
  - Plaid sandbox & production
  - Stripe test & live keys
- Environment variable configuration
- Testing the full flow (6 tests)
- Deployment options
- Domain setup
- Monitoring & maintenance
- Troubleshooting guide

**Audience:** Developers setting up for first time
**Read If:** Following README and need detailed guidance

### `DEPLOYMENT_CHECKLIST.md` - Production Launch
**Purpose:** Complete deployment checklist
**Size:** 300+ lines
**Covers:**
- Pre-launch testing
- Configuration validation
- Legal/compliance requirements
- Deployment options (Heroku, Docker, VPS)
- Post-deployment monitoring
- Marketing launch strategy
- Revenue projections
- Security checklist
- Troubleshooting deployment issues

**Audience:** DevOps / Product leads ready to launch
**Read If:** Ready to deploy to production

### `GETTING_STARTED.md` - 5-Minute Start
**Purpose:** Quickest way to test the app
**Size:** 150 lines
**Covers:**
- Run quickstart.py
- Test the flow (sign up, load data, classify, subscribe)
- File structure overview
- Common commands
- Testing checklist
- Debugging tips

**Audience:** Impatient builders who want to test NOW
**Read If:** You just want to see it working

### `BUILD_SUMMARY.md` - Build Overview
**Purpose:** What was built and why
**Size:** 400+ lines
**Covers:**
- Features implemented
- File inventory
- Technology stack
- Database schema
- Scaling considerations
- Security features
- Monetization model
- Testing coverage
- Deployment paths
- Future enhancements
- Time to profitability

**Audience:** Product managers & investors
**Read If:** You want to understand what was built

### `PROJECT_FILES.md` - This File
**Purpose:** Reference guide for every file
**Size:** This document
**Covers:** Each file, its purpose, and what to do with it

---

## Static Files

### `static/css/style.css`
**Purpose:** Custom CSS styling on top of Bootstrap 5
**Contains:**
- Color scheme (green, yellow, red for signals)
- Card styling with shadows
- Button animations
- Form styling
- Table styling
- Progress bar customization
- Alert box styling
- Responsive media queries
- Bootstrap overrides

**Size:** ~300 lines
**Edit For:** UI changes, colors, fonts, animations

---

## Template Files (HTML)

All templates extend `base.html` which provides:
- Navbar with navigation
- Flash message alerts
- Footer
- Bootstrap 5 CSS
- Sortable.js for drag-drop
- Stripe.js for payments

### `templates/base.html` - Base Template
**Purpose:** Layout template for all pages
**Contains:**
- DOCTYPE & meta tags
- Bootstrap 5 CDN
- Custom CSS
- Navbar with user menu
- Flash message display
- Footer
- JS includes
- Block placeholders for child templates

**Extends:** None (root template)
**Used By:** All other templates

### `templates/index.html` - Landing Page
**Purpose:** Homepage showing product value
**Contains:**
- Hero section with value prop
- Feature list (4 key benefits)
- Target breakdown (50/30/20 rule)
- CTA buttons (Sign up / Log in)
- How it works section
- Visual example with charts

**Routes:** `/` (GET)
**Audience:** Non-authenticated users
**Action:** Sign up or log in

### `templates/login.html` - Login Form
**Purpose:** User login page
**Contains:**
- Email input
- Password input
- Submit button
- Link to sign up

**Routes:** `/login` (GET/POST)
**Audience:** Returning users
**Action:** Enter credentials

### `templates/register.html` - Signup Form
**Purpose:** User registration page
**Contains:**
- Email input
- Password input
- Password confirm
- Validation messages
- Link to log in

**Routes:** `/register` (GET/POST)
**Audience:** New users
**Action:** Create account

### `templates/dashboard.html` - Main Dashboard
**Purpose:** Primary user dashboard with metrics
**Contains:**
- Signal totals (Red/Yellow/Green) in cards
- Percentage breakdown with progress bars
- Annualized waste alert
- Key metrics (emergency fund info)
- Action buttons (Manage/Red Alert/Upgrade)
- Paid feature teaser

**Routes:** `/dashboard` (GET)
**Audience:** Authenticated users
**Action:** View metrics, navigate to other features

### `templates/categories.html` - Category Management
**Purpose:** Expense classification interface
**Contains:**
- Excel upload form
- Plaid bank connection button
- Unassigned categories list with:
  - Amount display
  - Suggested signal
  - Red/Yellow/Green buttons
  - Yellow-specific fields (cap, justification)
- Assigned categories display (3 columns)
- Drag-drop ready structure

**Routes:** `/categories` (GET/POST)
**Audience:** Authenticated users
**Action:** Classify expenses into signals

### `templates/red_alert.html` - Red Expense Analysis
**Purpose:** Analyze waste spending and suggest actions
**Contains:**
- Total red spend (monthly + annualized)
- Red expenses table (ranked by amount)
- 4 actionable options:
  - Emergency fund
  - Debt payoff
  - Investment
  - Reclassification
- Recommended actions list

**Routes:** `/red_alert` (GET)
**Audience:** Authenticated users
**Action:** See where waste is, decide action

### `templates/subscribe.html` - Pricing Page
**Purpose:** Show pricing & handle subscription
**Contains:**
- Feature comparison table (Free vs Paid)
- Pricing cards (Monthly $4.99 / Annual $49)
- "Why upgrade?" explanation
- Trust signals (no upsell, easy cancel, privacy)
- Stripe integration JavaScript

**Routes:** `/subscribe` (GET)
**Audience:** Authenticated users
**Action:** Choose plan and pay

### `templates/thanks.html` - Post-Purchase
**Purpose:** Confirmation after subscription
**Contains:**
- Success message
- What's unlocked (features list)
- Pro tips for first week
- Support contact info

**Routes:** `/thanks` (GET)
**Audience:** New paid users
**Action:** Acknowledge success, next steps

---

## Database Files (Auto-Generated)

### `instance/spendsignal.db`
**Purpose:** SQLite database file
**Auto-Created:** First time app starts
**Tables:**
- `user` - User accounts
- `category` - Expense categories

**Size:** Grows with users/categories
**Backup:** Include in backups
**Upgrade:** Move to PostgreSQL for production

---

## Generated/Temporary Files

### `__pycache__/`
**Purpose:** Python bytecode cache (speed up imports)
**Auto-Created:** When Python runs
**Size:** ~200KB
**Safe to Delete:** Yes (recreated on next run)
**Keep Out of Git:** Yes (in .gitignore)

### `.env` (after creating from .env.example)
**Purpose:** Your actual configuration
**Create:** Copy `.env.example` to `.env`
**Edit:** Add your API keys
**Keep Secret:** Yes (in .gitignore)
**Never Commit:** Critical!

---

## How to Navigate This Project

### Just Starting Out?
1. Read: `GETTING_STARTED.md` (5 min)
2. Run: `python quickstart.py`
3. Test: Full user flow

### Setting Up Development?
1. Read: `SETUP_GUIDE.md`
2. Install: `pip install -r requirements.txt`
3. Configure: `.env` with API keys
4. Run: `python app.py`

### Ready to Deploy?
1. Read: `DEPLOYMENT_CHECKLIST.md`
2. Choose: Heroku / Docker / VPS
3. Follow: Deployment steps
4. Test: Live site

### Understanding the Build?
1. Read: `BUILD_SUMMARY.md`
2. Review: `README.md`
3. Explore: `app.py` (main logic)
4. Check: `templates/` (UI)

### Need to Make Changes?
1. Edit: `app.py` (backend logic)
2. Or: `templates/*.html` (UI)
3. Or: `static/css/style.css` (styling)
4. Test: `python app.py` locally
5. Deploy: `git push heroku main`

### Troubleshooting an Issue?
1. Check: `SETUP_GUIDE.md` Troubleshooting section
2. Or: `README.md` Troubleshooting section
3. Or: `DEPLOYMENT_CHECKLIST.md` if on production
4. Inspect: `app.py` comments
5. Debug: `python -c "from app import db; print(db)"`

---

## File Size Reference

| File | Size | Type |
|------|------|------|
| app.py | ~25 KB | Core app |
| README.md | ~15 KB | Documentation |
| SETUP_GUIDE.md | ~12 KB | Documentation |
| DEPLOYMENT_CHECKLIST.md | ~10 KB | Documentation |
| dashboard.html | ~4 KB | Template |
| categories.html | ~6 KB | Template |
| style.css | ~8 KB | Styling |
| requirements.txt | <1 KB | Config |
| Total (Code) | ~50 KB | - |
| Total (Docs) | ~50 KB | - |

**Total Project:** ~100 KB (without database)

---

## What Each File Does (Quick Reference)

| File | Does What | Edit When |
|------|-----------|-----------|
| `app.py` | Runs the app | Add features, fix bugs |
| `requirements.txt` | Lists dependencies | Add/remove packages |
| `.env.example` | Configuration template | Never (use `.env` instead) |
| `.env` | Your config (secret!) | Add API keys |
| `index.html` | Landing page | Change marketing copy |
| `dashboard.html` | Main metrics page | Modify dashboard layout |
| `categories.html` | Expense classifier | Adjust classification UI |
| `red_alert.html` | Waste analysis | Change suggestions |
| `style.css` | Colors & fonts | Rebrand colors |
| `README.md` | User guide | Clarify instructions |
| `GETTING_STARTED.md` | Quick start | Update setup steps |

---

## File Modification Guide

### Safe to Modify
✅ `app.py` - Add features, fix bugs
✅ `templates/*.html` - Change UI
✅ `static/css/style.css` - Change colors/fonts
✅ `README.md` - Update documentation

### Caution When Modifying
⚠️ `requirements.txt` - Test dependencies before commit
⚠️ `quickstart.py` - Test automated setup after changes
⚠️ `Procfile` - Only if changing deployment method

### Don't Modify
❌ `.env.example` - Template only (modify `.env` instead)
❌ `.gitignore` - Keep it as-is for security
❌ `spendsignal.db` - Auto-generated database file

---

## Maintenance Tasks

### Weekly
- Check `app.py` for any bugs
- Review `README.md` clarity
- Test full user flow

### Monthly
- Update `requirements.txt` versions
- Review security in `app.py`
- Archive old documentation versions

### Before Launch
- Review all `.md` files for accuracy
- Test all HTML templates
- Verify `style.css` looks good
- Ensure `app.py` has no debug code

---

## Getting Help

### Can't find something?
- Search this file for keywords
- Check `README.md` table of contents
- Look in `SETUP_GUIDE.md` troubleshooting

### Not sure how to change something?
- Find the relevant file in this guide
- Read the "Edit When" column
- Check comments in the actual file

### Still stuck?
1. Search GitHub issues for similar problems
2. Check Stack Overflow
3. Review Flask/Stripe/Plaid documentation links in `README.md`

---

**Last Updated:** January 2025
**Project:** SpendSignal MVP
**Status:** Production-Ready
