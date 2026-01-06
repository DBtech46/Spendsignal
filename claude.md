# claude.md

Instructions for Claude Code when working on SpendSignal.

---

## About SpendSignal

SpendSignal is a web-based personal finance app that enforces spending discipline through a red/yellow/green signal system. No gamification. No motivation fluff. Just facts about money.

**Core Philosophy:**
- Every expense must be classified (no uncategorized allowed)
- Red (waste) → eliminate or cut drastically
- Yellow (wants) → cap and justify
- Green (essentials) → protect and monitor
- Show annualized waste projections to motivate behavior change
- Practical insights based on 50/30/20 rule

**Current Stack:**
- Backend: Flask 3.0 + SQLAlchemy
- Frontend: Bootstrap 5 + Vanilla JS + Sortable.js
- Database: SQLite (dev) → PostgreSQL (production)
- Payments: Stripe subscriptions
- Bank Sync: Plaid (optional)
- Hosting: Heroku-ready

---

## Frontend Aesthetics & Design Direction

SpendSignal needs a distinctive, premium frontend that avoids "AI slop" and creates delight through intentional design choices.

### Current State
- Using Bootstrap 5 (solid foundation)
- Custom CSS in `static/css/style.css`
- Color system: green, yellow, red signals + dark navbar
- Currently functional but generic

### Design Direction (To Implement)

#### Typography
Choose distinctive fonts that elevate the interface:
- **Headings:** Consider geometric sans-serif (e.g., Montserrat, Poppins, Inter var) or stylish alternatives (e.g., Outfit, Work Sans)
- **Body:** Use a readable serif or humanist sans (e.g., Inter, JetBrains Mono for numbers)
- **Numbers/Metrics:** Monospace font (e.g., IBM Plex Mono, JetBrains Mono) for financial data to emphasize precision
- Avoid: Arial, Helvetica, generic system fonts

**Implementation:**
```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Inter:wght@400;500&family=IBM+Plex+Mono:wght@500&display=swap');

:root {
  --font-display: 'Poppins', sans-serif;      /* Headings, impact */
  --font-body: 'Inter', sans-serif;           /* Body text */
  --font-mono: 'IBM Plex Mono', monospace;    /* Numbers/code */
}
```

#### Color & Theme
Commit to a cohesive, distinctive aesthetic:
- **Primary Signals:** Green (#28a745), Yellow (#ffc107), Red (#dc3545) - keep these
- **Background:** Dark or light mode option with intentional contrast
- **Accents:** Sharp, confident colors (not timid pastels)
- **Inspiration:** Draw from financial/trading platforms (Think: Bloomberg Terminal aesthetic or modern fintech minimalism)

**Proposed Palette:**
- Dark mode (default): Dark navy/charcoal background with crisp white text + signal colors
- Light mode (option): Clean white with dark text + vibrant signals
- Use CSS variables for consistency:
```css
:root {
  --bg-primary: #0f1419;      /* Dark navy */
  --bg-secondary: #1a1f2e;    /* Slightly lighter */
  --text-primary: #ffffff;
  --text-secondary: #a0a8b8;
  --signal-green: #10b981;    /* Slightly muted green */
  --signal-yellow: #f59e0b;   /* Deeper yellow */
  --signal-red: #ef4444;      /* Slightly deeper red */
  --accent: #3b82f6;          /* Sharp blue */
}
```

#### Motion & Micro-interactions
High-impact animations for delight:
- **Page Load:** Staggered reveal of dashboard cards (animation-delay)
- **Signal Assignment:** Smooth transition as category moves from unassigned → red/yellow/green
- **Number Changes:** Subtle counter animation when totals update
- **Hover States:** Lift effect on cards, color shifts on buttons
- **Focus:** Clear, beautiful focus states for accessibility

**Implementation Strategy:**
- CSS-only animations (minimal JS)
- Use `animation-delay` for staggered effects
- Focus on high-impact moments, not scattered micro-interactions
- Example:
```css
@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.card {
  animation: slideInUp 0.6s ease-out;
  animation-fill-mode: both;
}

.card:nth-child(1) { animation-delay: 0.1s; }
.card:nth-child(2) { animation-delay: 0.2s; }
.card:nth-child(3) { animation-delay: 0.3s; }
```

#### Backgrounds & Atmosphere
Create depth and atmosphere rather than flat surfaces:
- Subtle gradients (not overwhelming)
- Layered shadows for depth
- Optional glass-morphism effects on cards
- Background pattern or texture (subtle)
- Dark mode: Consider faint grid or circuit-like background for "financial dashboard" feel

**Inspiration:** Bloomberg Terminal, modern fintech apps (Stripe, Wise), trading dashboards

### Design Non-Negotiables
✅ **Distinctive:** Not generic Bootstrap
✅ **Coherent:** Consistent aesthetic throughout
✅ **Purposeful:** Every design choice has a reason
✅ **Delightful:** Should surprise and please
✅ **Disciplined:** Matches product philosophy (no fluff)

---

## Context Loading Protocol

Before making changes, deeply understand the app:

### Read First (Every Time)
If the user references specific files or features, **MUST read the files first** before answering or making changes. Never speculate.

**Files to understand:**
1. `app.py` - All backend logic, models, routes
2. `templates/dashboard.html` - Main user view
3. `static/css/style.css` - Current styling
4. Relevant templates for the feature being modified

### Questions to Ask Yourself
- **Architecture:** How does data flow from user input → database → display?
- **Current Behavior:** What does the feature currently do?
- **User Journey:** How does this fit into the user's workflow?
- **Dependencies:** What other features does this depend on?
- **Data Models:** What database fields are involved?

### Hallucination Prevention
- **NEVER** claim code exists without reading it
- **NEVER** assume feature behavior without checking
- **ALWAYS** read the file before answering
- **ALWAYS** provide grounded, investigated answers
- If uncertain: "Let me check the code first" and read it

---

## Tool Use Summaries

After completing any task involving file changes or significant work:

**Summary Format:**
```
✓ Completed: [What was done]
- Modified: [Files changed]
- Added: [New files/features]
- Testing: [How to verify]
```

**Example:**
```
✓ Enhanced dashboard animations
- Modified: static/css/style.css (added card animations with stagger)
- Modified: templates/dashboard.html (added data-animation attributes)
- Testing: Visit /dashboard and watch cards slide in on page load
```

This keeps work transparent and trackable.

---

## Adjust Eagerness Up

**Default Behavior:** Implement changes rather than only suggesting them.

**Protocol:**
1. If user intent is clear → **Implement immediately**
2. If user intent is unclear → **Infer the most useful action** and proceed
3. Use tool calls to discover missing details instead of asking for clarification
4. **Assume positive intent** - if user says "make the dashboard better," start improving it

**Don't Do This:**
- "Would you like me to add animations?"
- "Should I change the colors?"
- "What if we redesigned the layout?"

**Do This:**
- Read the current state
- Implement improvements directly
- Show results with summary

**Tradeoff:** Sometimes you'll implement something and need to adjust. That's fine - it's faster than constant back-and-forth.

---

## Use Parallel Tool Calls

**Rule:** If tool calls are independent, call them in parallel.

**Parallel Example (Good):**
```
Read 3 files simultaneously:
- Read app.py
- Read dashboard.html
- Read style.css
All at the same time (not one after another)
```

**Sequential Example (When Needed):**
```
1. Read app.py to understand model structure
2. Based on that, read templates/categories.html to see current UI
3. Based on both, make modifications
```

**Why:** Parallel calls are faster and more efficient.

---

## Reduce Hallucinations

**Core Rule:** Investigate before claiming.

**When User Asks About Code:**
- [ ] Read the exact file mentioned
- [ ] Check related files
- [ ] Verify current state before answering
- [ ] Only then provide answer

**Example (Bad):**
```
User: "How does the dashboard calculate totals?"
Response: "The dashboard probably queries the database..."
❌ WRONG - You guessed without reading
```

**Example (Good):**
```
User: "How does the dashboard calculate totals?"
[Read app.py to find dashboard route]
[Read dashboard.html to see how data is used]
Response: "In app.py, the dashboard route (line 215) queries
Category.query.filter_by(user_id=current_user.id), then sums by signal..."
✅ CORRECT - Grounded in actual code
```

**Mantra:** "Never speculate. Always investigate."

---

## SpendSignal-Specific Guidelines

### Philosophy
- **Discipline-focused:** No validation, no fluff. Direct feedback.
- **Practical:** Every feature should drive behavior change.
- **Fair pricing:** $4.99/mo or $49/yr (boring, honest pricing).
- **Privacy-first:** Read-only Plaid, no data selling.

### Frontend Principles
- **Clear:** Users should instantly understand red/yellow/green
- **Honest:** Show annualized waste (makes it real)
- **Actionable:** Every page should suggest next steps
- **No distractions:** No gamification, badges, or social sharing

### Common Patterns
- **Red Alert:** Always show "here's the action you should take"
- **Dashboard:** Show totals + percentages + annual projection
- **Categories:** Show suggestion, let user override
- **Payments:** Show value clearly (annual savings vs. cost)

### Code Style
- Use comments for non-obvious logic
- Keep templates clean (logic in app.py, not Jinja)
- Use Bootstrap utilities first, custom CSS second
- Test with `sample_budget.csv` data

---

## Quick Reference

### File Locations
- **Backend:** `app.py` (432 lines, all routes/models)
- **Templates:** `templates/*.html` (8 files)
- **Styling:** `static/css/style.css` (286 lines)
- **Config:** `.env.example`, `requirements.txt`
- **Docs:** `README.md`, `SETUP_GUIDE.md`, etc.

### Running Locally
```bash
# Start server
python app.py

# Visit
http://localhost:5000

# Test signup/login
Email: test@example.com
Password: testpass123

# Test data
sample_budget.csv (23 expense categories)
```

### Database Models
- **User:** email, password, is_paid, stripe_id, access_token
- **Category:** user_id, name, amount, signal, cap, justification

### Deployment
- **Local:** `python app.py`
- **Heroku:** `git push heroku main` (Procfile ready)
- **Docker:** `docker build -t spendsignal .`

---

## Process Checklist for Changes

Before making any modification:

- [ ] **Read** the affected files
- [ ] **Understand** current behavior
- [ ] **Infer** user intent (if unclear)
- [ ] **Implement** the change eagerly
- [ ] **Summarize** what was done
- [ ] **Test** locally if possible

---

## When Stuck or Uncertain

1. **Read the code** - Answer is often obvious once you read it
2. **Check the docs** - 7 comprehensive guides included
3. **Test locally** - Run `python app.py` and see behavior
4. **Ask for clarification** - Only if truly needed after investigating

---

## Contact & Questions

For SpendSignal-specific questions:
- Check `README.md` or `SETUP_GUIDE.md` first
- Review `app.py` comments and code
- Test locally with `sample_budget.csv`
- Read relevant `templates/*.html` for UI logic

**Your Goal:** Build SpendSignal into a profitable, beloved product that actually helps people change their financial habits.

**Your Superpower:** Distinctive design + practical features + honest pricing = wins.

Let's build something great. 🚀
