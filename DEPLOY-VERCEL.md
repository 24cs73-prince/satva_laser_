# Deploying Satva Laser to Vercel (Free)

This site is a Vite multi-page static site. Vercel builds it and serves it for free on a
`https://your-project.vercel.app` address. No credit card, no server to manage.

---

## Quick answer on the ".com for free" question

A real `.com` domain is **never truly free** — someone always pays the yearly registration
(usually ~₹800–₹1200 / year). What *is* free is the **hosting** and a **free subdomain**:

- **100% free:** Host on Vercel and use the address it gives you, e.g.
  `satva-laser.vercel.app`. Fully working, HTTPS included, good enough to share with customers.
- **Free hosting + paid domain (recommended for a business):** Keep Vercel hosting (free) and
  buy `satvalaser.com` once a year from a registrar (Namecheap, GoDaddy, Hostinger, Cloudflare).
  Then point it at Vercel (Step 5). Hosting stays free; you only pay for the name.

So: getting the site live and working = **₹0**. A custom `.com` name = a small yearly fee.

---

## Before you start

You need (all free):
1. A **GitHub account** — the repo is already at `github.com/Patelprincekumar2007/satva_laser`.
2. A **Vercel account** — sign up at https://vercel.com using "Continue with GitHub".

---

## Method A — Deploy from GitHub (easiest, recommended)

This gives you automatic re-deploys: every time you push a change to GitHub, the live site updates.

### Step 1 — Push the latest code to GitHub
Open a terminal in the `satva_laser` folder and run:

```
git add -A
git commit -m "Prepare for Vercel deploy: fix nav init, add vercel.json, remove dead 3D assets"
git push origin main
```

### Step 2 — Import the project on Vercel
1. Go to https://vercel.com/new
2. Under "Import Git Repository", find **satva_laser** and click **Import**.
   (If you don't see it, click "Adjust GitHub App Permissions" and grant access to the repo.)

### Step 3 — Confirm the build settings
Vercel auto-detects Vite. The screen should show:

- **Framework Preset:** Vite
- **Build Command:** `npm run build`
- **Output Directory:** `dist`
- **Install Command:** `npm install`
- **Root Directory:** `./` (leave as-is — package.json is at the repo root)

You don't need to change anything (the included `vercel.json` already sets these). No environment
variables are needed — the site has no secrets.

### Step 4 — Deploy
Click **Deploy**. Wait ~1–2 minutes. When it finishes you'll get a live URL like
`https://satva-laser.vercel.app`. Click **Visit** to open it.

### Step 5 (optional) — Add your own domain
Only if you bought a `.com`:
1. In your project on Vercel: **Settings → Domains → Add**.
2. Type your domain (e.g. `satvalaser.com`) and follow the on-screen DNS instructions
   (you'll add a couple of records at your registrar). HTTPS is set up automatically.

---

## Method B — Deploy with the Vercel CLI (no GitHub needed)

```
npm install -g vercel      # one time
cd satva_laser
vercel                     # first run: answer the prompts, it links & deploys a preview
vercel --prod              # publish to your production .vercel.app URL
```

The CLI auto-detects Vite too, so accept the defaults when prompted.

---

## Important: if the build ever fails with a "rollup" error

If you see `Cannot find module @rollup/rollup-linux-x64-gnu` (a known npm bug when a lockfile
was generated on Windows), fix it locally once and push:

```
rm -rf node_modules package-lock.json
npm install
git add package-lock.json
git commit -m "Regenerate lockfile"
git push origin main
```

(As of this deploy the committed lockfile already includes the Linux binaries, so this
shouldn't happen — this is just the fix if it ever does.)

---

## Function checklist — verify these on the live site

Open the deployed `.vercel.app` URL and confirm each works. Test on a phone too (or use the
browser's device toolbar) for the mobile-only items.

**Navigation**
- [ ] Top nav links go to the right pages (Home, Products, Gallery, Studio, Services, Contact)
- [ ] The current page is highlighted in the nav
- [ ] Nav bar condenses/changes slightly after you scroll down
- [ ] **Mobile:** the ☰ hamburger opens the menu; tapping a link closes it; the dark overlay closes it
- [ ] "Back to top" arrow appears after scrolling and works
- [ ] Scroll-progress bar at the very top fills as you scroll

**Cart / Inquiry list** (works across pages via browser storage)
- [ ] "Add to Inquiry" on Products and Gallery adds the item (badge count goes up, toast shows)
- [ ] Cart icon opens the drawer; shows the items you added
- [ ] Changing finish (Matte/Glossy/Brushed) before adding is reflected in the item
- [ ] "Clear all items" empties the cart
- [ ] Item count survives moving between pages
- [ ] "Send Inquiry via WhatsApp" opens WhatsApp with all items pre-filled

**WhatsApp buttons** (all should open WhatsApp to +91 97370 72805 with a pre-written message)
- [ ] Floating green WhatsApp button (bottom corner, every page)
- [ ] Home "WhatsApp Us" CTA
- [ ] Products "Discuss Custom Order" + per-product WhatsApp enquire button
- [ ] Services: each "Request Quote" and "Discuss Your Project"
- [ ] Studio "Book a Studio Visit"
- [ ] Contact form: fill it, submit → opens WhatsApp with the details formatted

**Products page**
- [ ] Category filter buttons (All / Partitions / Murals / …) filter the grid
- [ ] All product images load

**Gallery page**
- [ ] Category filter works
- [ ] Clicking an item opens the lightbox
- [ ] Lightbox prev/next arrows, close button, Esc key, and click-outside all work
- [ ] "Add to Inquiry" inside a gallery item does NOT open the lightbox (adds to cart instead)

**Contact page**
- [ ] Map loads
- [ ] Phone/email/Instagram links work
- [ ] FAQ accordion opens/closes (only one open at a time)

**General**
- [ ] Every image loads (no broken images) on all 6 pages
- [ ] Loader animation plays briefly then reveals the page
- [ ] Page looks correct on both desktop and mobile widths
