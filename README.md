# HealthBridge Connect - Static Version

## GitHub Pages Deployment

This is a static version of HealthBridge Connect that can be deployed to GitHub Pages at:
`https://Manzi-ol.github.io/HealthBridge-Connect/`

### Features
- **Responsive design** - works on mobile and desktop
- **Client-side authentication** using localStorage
- **Symptom assessment** with rule-based logic
- **Remote consultation** simulated
- **Fully static** - no backend required

### How to Deploy

1. Fork this repository
2. Go to Settings > Pages
3. Select branch: `main` (or `gh-pages` branch)
4. Folder: `/ (root)`
5. Click Save

Your site will be available at `https://Manzi-ol.github.io/HealthBridge-Connect/`

### How It Works

**Authentication:** Uses browser localStorage to store user session
- Sign in: Stores user data in localStorage
- Logged-in state persists across page reloads
- Clear localStorage to log out

**Assessment:** Rule-based symptom matching
- Checks symptom keywords (bleeding, infection, pain)
- Returns urgency level and recommended next step
- Displays "Not a diagnosis" disclaimer

**Navigation:** Single-page application with section toggling
- Hero → Login/Register → Questionnaire → Results
- Bootstrap 5.3.0 for styling and layout

### Files Structure
```
/
├── index.html          (main page)
├── style.css           (optional custom styles)
├── script.js           (optional custom JS)
└── README.md           (this file)
```

### Customization

To customize the site:
1. Edit `index.html` to change content and layout
2. Modify the assessment logic in the JavaScript section
3. Update colors by changing CSS variables (`:root { --primary: ... }`)
4. Add more symptoms by extending the symptom matching conditions