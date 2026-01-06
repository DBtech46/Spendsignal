# SpendSignal - The No-BS Spending Enforcer

A web-based personal finance app that enforces spending discipline through a red/yellow/green signal system. No gamification. No validation. Just facts.

## Features

- **Core Identity**: Every expense must be classified (no uncategorized loopholes)
- **Signal System**:
  - 🟢 **Green** = Essentials (rent, utilities, groceries) ~50% of spend
  - 🟡 **Yellow** = Wants (travel, streaming, dining) ~30% of spend
  - 🔴 **Red** = Waste (impulse, luxury) ~20% of spend to eliminate
- **Multiple Input Methods**:
  - Bank sync via Plaid (90 days of transactions)
  - Excel upload (CSV/XLSX)
  - Manual entry
- **Dashboard**: Real-time metrics, annualized waste projections, signal breakdowns
- **Red Alert**: Identifies top waste categories with actionable suggestions
- **Category Management**: Auto-categorization with recommendations
- **Yellow Caps**: Set spending limits on want categories with justifications
- **Free & Paid Tiers**:
  - Free: Basic categorization
  - Paid ($4.99/mo or $49/yr): Trends, projections, cap enforcement, exports

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

**Required Variables:**
- `SECRET_KEY`: Flask secret (generate with `python -c "import secrets; print(secrets.token_hex(16))"`)
- `PLAID_CLIENT_ID` & `PLAID_SECRET`: Get from [plaid.com/dashboard](https://dashboard.plaid.com)
- `STRIPE_SECRET_KEY`: Get from [dashboard.stripe.com](https://dashboard.stripe.com)

### 3. Run Locally

```bash
python app.py
```

Visit `http://localhost:5000`

### 4. Test Workflow

1. **Sign Up** for a free account
2. **Upload Expenses**: Use the `example_budget.xlsx` template or connect Plaid
3. **Classify**: Assign each category to red/yellow/green
4. **View Dashboard**: See your signal breakdown and annualized waste
5. **Red Alert**: Get suggestions for cutting waste

## API Keys & Configuration

### Plaid Setup (Bank Sync)

1. Sign up at [plaid.com](https://plaid.com)
2. Get sandbox credentials (Client ID & Secret)
3. Use test credentials: `user_good` / `pass_good`
4. Add to `.env`:
   ```
   PLAID_CLIENT_ID=your_id
   PLAID_SECRET=your_secret
   PLAID_ENV=sandbox
   ```

### Stripe Setup (Payments)

1. Sign up at [stripe.com](https://stripe.com)
2. Get test keys (Publishable & Secret)
3. Create products:
   - **Monthly**: $4.99/mo (save the Price ID)
   - **Annual**: $49/yr (save the Price ID)
4. Add to `.env`:
   ```
   STRIPE_PUBLIC_KEY=pk_test_...
   STRIPE_SECRET_KEY=sk_test_...
   MONTHLY_PRICE_ID=price_...
   ANNUAL_PRICE_ID=price_...
   ```

## Deployment

### Heroku (Free Tier Option)

1. Install Heroku CLI
2. Create Procfile:
   ```
   web: gunicorn app:app
   ```
3. Deploy:
   ```bash
   heroku create your-app-name
   heroku config:set SECRET_KEY=your_key PLAID_CLIENT_ID=... # Add all env vars
   git push heroku main
   ```

### Alternative: Docker

```bash
docker build -t spendsignal .
docker run -p 5000:5000 -e SECRET_KEY=your_key spendsignal
```

### Domain Setup

1. Buy domain (e.g., spendsignal.app via Google Domains ~$12/yr)
2. Point to Heroku or hosting provider
3. Add SSL certificate (free via Heroku or Let's Encrypt)

## File Structure

```
spendsignal/
├── app.py                 # Flask app & routes
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── static/
│   └── css/
│       └── style.css     # Custom styles
└── templates/
    ├── base.html         # Base template with navbar
    ├── index.html        # Landing page
    ├── login.html        # Login form
    ├── register.html     # Registration form
    ├── dashboard.html    # Main dashboard
    ├── categories.html   # Category management
    ├── red_alert.html    # Red expense analysis
    ├── subscribe.html    # Upgrade/pricing page
    └── thanks.html       # Post-purchase confirmation
```

## Data Models

### User
- Email (unique)
- Password (hashed)
- is_paid (boolean)
- stripe_id
- access_token (Plaid)

### Category
- user_id (FK)
- name (category)
- amount (monthly total)
- signal (Red/Yellow/Green)
- cap (Yellow cap limit)
- justification (Yellow rationale)
- date (created)

## Usage Tips

### For Users

1. **Be Honest**: Classify expenses accurately. The app works if you do.
2. **Review Weekly**: Check your Red Alert every Sunday
3. **Set Yellow Caps**: For want categories, caps force intentional decisions
4. **Track 30 Days**: Build 1 month of data before making changes
5. **Cut Reds First**: Use the savings for emergency fund or debt payoff

### For Monetization

- **Price Strategy**: $4.99/mo or $49/yr (boring, fair pricing)
- **Positioning**: "The no-BS spending enforcer for people who actually want to change"
- **Acquisition Channels**:
  - Product Hunt launch
  - Finance blogs & newsletters
  - Reddit r/personalfinance
  - Indie Hackers
- **Retention**: Email reminders (1x/week Red Alert digest)

### For Future Enhancements

- Multi-currency support
- Bill reminders & autopay integration
- Budget templates (50/30/20 starter)
- Custom report exports (PDF)
- Dark mode
- Mobile app (PWA or native)

## Security & Privacy

- ✅ Read-only Plaid access (no moving money)
- ✅ Passwords hashed with Werkzeug
- ✅ No data sharing with third parties
- ✅ TOS & Privacy Policy required (add before launch)
- ✅ HTTPS enforced in production
- ✅ SQLite local (scale to PostgreSQL for production)

## Troubleshooting

### "ModuleNotFoundError: No module named 'plaid'"
```bash
pip install plaid-python stripe openpyxl
```

### Database errors
```bash
rm spendsignal.db  # Clear and recreate
python app.py
```

### Plaid test flow not working
- Ensure `PLAID_ENV=sandbox` in `.env`
- Use credentials: `user_good` / `pass_good`
- Check Client ID & Secret are correct

### Stripe webhook not firing
- Webhook requires HTTPS (works locally with test mode)
- Add webhook endpoint in Stripe dashboard
- Test with Stripe CLI: `stripe listen --forward-to localhost:5000/webhook`

## Testing Workflow

1. **Free Tier**: Upload budget, classify all expenses, view dashboard
2. **Paid Tier**: Subscribe, verify payments processed, check features unlock
3. **Edge Cases**:
   - No expenses (dashboard shows prompt to add)
   - All red expenses (Red Alert suggests options)
   - All yellow expenses (dashboard suggests converting to green)
   - Large annualized waste ($10k+ projected)

## Support

- Documentation: See README.md
- Issues: Open an issue on GitHub
- Email: derek@spendsignal.app

## License

Proprietary (MVP - sell-ready version)

---

**Built for discipline-focused users who want real results, not motivational fluff.**
