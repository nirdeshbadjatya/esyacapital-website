import json, os, html, hashlib
from urllib.parse import quote

OUT = "site"
DOMAIN = "https://www.esyacapital.com"
EMAIL = "nirdesh@arihantcapital.com"
FORM_ACTION = "https://formsubmit.co/1f332c92b411cc7a296f553bf8e1ae21"
def form_hidden(subject, source):
    return (f'<input type="hidden" name="_subject" value="{subject}">'
            '<input type="hidden" name="_template" value="table">'
            '<input type="hidden" name="_captcha" value="false">'
            f'<input type="hidden" name="_next" value="{DOMAIN}/thank-you.html">'
            f'<input type="hidden" name="source_page" value="{source}">'
            '<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">')
CITY = "Mumbai"
YEAR = "2026"
LASTMOD = "2026-12-14"
CSSV = hashlib.md5(open("site/assets/styles.css","rb").read()).hexdigest()[:8]

# ---------------- Live opportunities (edit here; set "live": False to hide) ----------------
# Only the "glimpse" and "show" values are published. "locked" holds LABELS ONLY: the real figures are
# never written into the website; they are shared by email after an NDA.
SELL = [
    {"code": "Project Mint", "live": True, "sector": "Consumer / FMCG",
     "title": "Branded confectionery manufacturer",
     "glimpse": "Profitable, fast-growing branded confectionery maker with pan-India distribution and its own plant.",
     "show": [("Revenue band", "₹100 Cr+"), ("Deal", "100% stake sale")],
     "locked": ["EBITDA (FY26)", "EBITDA (FY27P)", "Location", "Plant & capacity", "Brands & SKUs"]},
    {"code": "Project Meridian", "live": True, "sector": "Technology / IT services",
     "title": "IT services – data & application management",
     "glimpse": "Founder-led, high-growth IT services firm: India delivery, US enterprise clients.",
     "show": [("Revenue band", "US$10 mn+"), ("Deal", "100% stake sale")],
     "locked": ["EBITDA margin", "Growth (CAGR)", "Client mix", "Team size", "Founders"]},
    {"code": "Project Sterling", "live": True, "sector": "Financial services",
     "title": "RBI-registered NBFC – 100% stake",
     "glimpse": "Active, 20+ year old RBI-registered NBFC (private limited) with clean filings and no litigation, as represented.",
     "show": [("Net owned funds", "₹6 Cr+"), ("Deal", "100% stake sale")],
     "locked": ["Asking price", "NBFC category", "Location", "Vintage", "Compliance status"]},
]
BUY = [
    {"code": "Mandate B-01", "live": True, "sector": "Capital markets",
     "title": "Listed company – controlling stake",
     "glimpse": "Acquirer seeks a BSE / NSE-listed company with limited or no operations, any sector.",
     "show": [("Stake", "Controlling"), ("Sector", "Any")],
     "locked": ["Market cap range", "Compliance criteria", "Balance sheet criteria", "Budget", "Timeline"]},
    {"code": "Mandate B-02", "live": True, "sector": "Financial services",
     "title": "Listed NBFC – controlling stake",
     "glimpse": "Acquirer seeks a listed, RBI-registered non-deposit-taking NBFC.",
     "show": [("Stake", "Controlling"), ("Listing", "BSE / NSE")],
     "locked": ["NBFC category", "Net owned fund", "Loan book", "Budget", "Timeline"]},
    {"code": "Mandate B-03", "live": False, "sector": "Financial services",
     "title": "Unlisted NBFC – up to 100%",
     "glimpse": "Acquirer seeks an RBI-registered non-deposit-taking NBFC (private limited).",
     "show": [("Stake", "Up to 100%"), ("Structure", "Private limited")],
     "locked": ["NBFC category", "Net owned fund", "Loan book", "Budget", "Timeline"]},
    {"code": "Mandate B-04", "live": False, "sector": "Pharma / healthcare",
     "title": "Pharma trading company – Hyderabad",
     "glimpse": "Buyer seeks an established, profitable pharma trading company registered in Hyderabad.",
     "show": [("Location", "Hyderabad"), ("Stake", "Up to 100%")],
     "locked": ["Company age", "Turnover range", "Licences", "Track record", "Budget"]},
]
SELL = [o for o in SELL if o["live"]]
BUY = [o for o in BUY if o["live"]]

ICON = {
 "sell": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
 "buy": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 "capital": '<path d="M12 2v20"/><path d="M17 5H9.5a3.5 3.5 0 000 7h5a3.5 3.5 0 010 7H6"/>',
 "listed": '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>',
 "dd": '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11"/>',
 "succ": '<path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/>',
}
def icon(k):
    return f'<div class="icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg></div>'

e = html.escape

ORG_LD = {
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "Organization", "@id": DOMAIN + "/#org", "name": "Esya Capital Private Limited",
     "alternateName": "Esya Capital", "url": DOMAIN + "/", "logo": DOMAIN + "/assets/icon-512.png",
     "email": EMAIL,
     "description": "M&A and investment banking advisory firm in India for sell-side mandates, buy-side acquisitions and capital raising. An affiliate of Arihant Capital Markets Ltd.",
     "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": "Maharashtra", "addressCountry": "IN"},
     "contactPoint": {"@type": "ContactPoint", "email": EMAIL, "contactType": "business enquiries", "areaServed": "IN", "availableLanguage": ["en", "hi"]}},
    {"@type": "ProfessionalService", "@id": DOMAIN + "/#service", "name": "Esya Capital – M&A and Investment Banking Advisory",
     "url": DOMAIN + "/", "image": DOMAIN + "/assets/og-image.jpg", "email": EMAIL,
     "parentOrganization": {"@id": DOMAIN + "/#org"}, "areaServed": {"@type": "Country", "name": "India"},
     "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": "Maharashtra", "addressCountry": "IN"},
     "knowsAbout": ["Mergers and acquisitions", "Sell-side M&A advisory", "Buy-side acquisition advisory", "Private equity fundraising", "NBFC acquisition", "Due diligence", "Deal structuring"]},
    {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "Esya Capital", "publisher": {"@id": DOMAIN + "/#org"}, "inLanguage": "en-IN"}
  ]}

NAV = [("sell-your-business.html", "Sell a Business"), ("buy-a-business.html", "Buy a Business"),
       ("opportunities.html", "Live Opportunities"), ("services.html", "Services"), ("about.html", "About"), ("contact.html", "Contact")]

def crumbs_ld(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": DOMAIN + "/" + path}]}

def page(path, title, desc, body, lds=(), robots="index, follow"):
    canon = DOMAIN + "/" + ("" if path == "index.html" else path)
    cur = ' aria-current="page"'
    nav = "".join(f'<li><a href="{h}"{cur if h == path else ""}>{t}</a></li>' for h, t in NAV)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#1F5E33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Esya Capital">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{DOMAIN}/assets/og-image.jpg">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="assets/icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="stylesheet" href="assets/styles.css?v={CSSV}">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Esya Capital home">
      <img src="assets/esya-wordmark.png" alt="Esya Capital" width="265" height="96">
      <span>An affiliate of Arihant Capital Markets Ltd.</span>
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu" aria-label="Open menu">&#9776;</button>
    <ul class="menu" id="menu">{nav}<li><a class="btn sm ghost" href="referral-partners.html">Refer a deal</a></li><li><a class="btn sm" href="contact.html">Discuss a mandate</a></li></ul>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid foot4">
      <div>
        <div class="foot-logo"><img src="assets/esya-wordmark.png" alt="Esya Capital" width="94" height="34" loading="lazy"></div>
        <p>Esya Capital Private Limited advises promoters, corporates and investors on mergers, acquisitions and capital raising across India. An affiliate of Arihant Capital Markets Ltd.</p>
      </div>
      <div>
        <h3>Explore</h3>
        <ul>
          <li><a href="sell-your-business.html">Sell your business</a></li>
          <li><a href="buy-a-business.html">Buy a business</a></li>
          <li><a href="nbfc-acquisition.html">Buy or sell an NBFC</a></li>
          <li><a href="listed-company-acquisition.html">Acquire a listed company</a></li>
          <li><a href="referral-partners.html">Refer a deal (CAs, CSs, bankers)</a></li>
          <li><a href="insights.html">Insights</a></li>
          <li><a href="how-to-sell-a-business-in-india.html">Guide: selling a business in India</a></li>
          <li><a href="ma-advisor-mumbai.html">M&amp;A advisor in Mumbai</a></li>
          <li><a href="opportunities.html">Live opportunities</a></li>
          <li><a href="about.html">About us</a></li>
          <li><a href="legal.html">Disclaimer &amp; privacy</a></li>
        </ul>
      </div>
      <div>
        <h3>Sectors</h3>
        <ul>
          <li><a href="sell-fmcg-food-business.html">FMCG &amp; food</a></li>
          <li><a href="sell-pharma-company.html">Pharma</a></li>
          <li><a href="sell-it-services-company.html">IT services</a></li>
          <li><a href="sell-manufacturing-company.html">Manufacturing</a></li>
          <li><a href="nbfc-acquisition.html">NBFCs</a></li>
          <li><a href="register-as-buyer.html">Register as a buyer</a></li>
          <li><a href="referral-partners.html">Referral partners</a></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{CITY}, Maharashtra, India</li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <p>Opportunities are presented on a no-names basis and are indicative only. Nothing on this website is an offer or solicitation to buy or sell any security or business. Detailed information is shared only with qualified parties after a non-disclosure agreement.</p>
      <p>&copy; {YEAR} Esya Capital Private Limited. All rights reserved.</p>
    </div>
  </div>
</footer>
<script>
(function(){{var b=document.querySelector('.menu-toggle'),m=document.getElementById('menu');
if(b&&m)b.addEventListener('click',function(){{var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');}});}})();
</script>
</body>
</html>
'''

def mailto(subject):
    return f"mailto:{EMAIL}?subject={quote(subject)}"

def opp_card(o, kind):
    shown = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in o["show"])
    masked = "".join(f"<dt>{e(k)}</dt><dd>&#9608;&#9608;.&#9608;&#9608; &#9608;&#9608;&#9608;</dd>" for k in o["locked"])
    label = "Sell-side" if kind == "sell" else "Buy-side"
    subj = f"{o['code']} – request details under NDA"
    cta = "Request details" if kind == "sell" else "Propose a matching company"
    return f'''<article class="opp {'buy' if kind == 'buy' else ''}" id="{o['code'].lower().replace(' ', '-')}">
  <div class="opp-top"><span class="tag {'buy' if kind == 'buy' else ''}">{label} · {e(o['code'])}</span><span class="live"><span class="dot" aria-hidden="true"></span>Live</span></div>
  <span class="glimpse">Glimpse</span>
  <h3>{e(o['title'])}</h3>
  <p class="sector">{e(o['sector'])}</p>
  <p class="glimpse-line">{e(o['glimpse'])}</p>
  <dl>{shown}</dl>
  <div class="locked">
    <dl aria-hidden="true">{masked}</dl>
    <div class="lock-over">
      <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/></svg>
      <b>Name &amp; full details after NDA</b>
      <a class="btn sm" href="{mailto(subj)}">{cta}</a>
    </div>
  </div>
</article>'''

def cta_band(h="Have a business to sell, or a company to buy?", p="Start with a confidential conversation."):
    return f'''<section><div class="wrap"><div class="cta-band">
  <div><h2>{h}</h2><p>{p}</p></div>
  <a class="btn light" href="contact.html">Discuss a mandate</a>
</div></div></section>'''

SERVICES = [
 ("sell", "sell-side", "Sell-side M&A advisory",
  "Full or partial sale of your company, run as a confidential, competitive process with strategic and financial buyers.",
  ["Valuation positioning and buyer mapping", "Teaser, information memorandum and data room", "Bid management, term sheet and SPA negotiation"]),
 ("buy", "buy-side", "Buy-side acquisition advisory",
  "Target search, screening and approach for corporates, family offices and investors with a clear acquisition brief.",
  ["Proprietary target identification", "Promoter approach and NDA management", "Diligence coordination and deal structuring"]),
 ("capital", "capital-raising", "Private equity & growth capital",
  "Equity and structured capital for growing businesses from private equity funds, family offices and strategic investors.",
  ["Investment readiness and business plan", "Investor outreach and pitch support", "Term sheet negotiation through closing"]),
 ("listed", "listed-nbfc", "Listed company & NBFC transactions",
  "Acquisition and divestment of controlling stakes in listed companies and RBI-registered NBFCs.",
  ["Target identification and preliminary diligence", "Regulatory approval roadmap (RBI / SEBI)", "Coordination with SEBI-registered intermediaries where required"]),
 ("dd", "due-diligence", "Due diligence & deal structuring",
  "Chartered accountant-led financial, tax and compliance review so that surprises surface before signing, not after.",
  ["Financial and tax due diligence", "Quality of earnings and working capital review", "Tax-efficient transaction structures"]),
 ("succ", "promoter-exits", "Promoter exits & succession",
  "Planned exits, family separations and succession transitions for promoter-run companies.",
  ["Exit readiness review", "Partial stake sale or full exit options", "Management transition planning"]),
]

SECTOR_LINKS = {"Consumer & FMCG": "sell-fmcg-food-business.html", "Food processing": "sell-fmcg-food-business.html", "Technology & IT services": "sell-it-services-company.html", "Financial services & NBFCs": "nbfc-acquisition.html", "Pharma & healthcare": "sell-pharma-company.html", "Manufacturing & industrials": "sell-manufacturing-company.html"}
SECTORS = ["Consumer & FMCG", "Food processing", "Technology & IT services", "Financial services & NBFCs",
           "Pharma & healthcare", "Manufacturing & industrials", "Renewable energy"]

def services_grid(n=None, link=False):
    items = SERVICES[:n] if n else SERVICES
    out = []
    for k, anchor, t, d, pts in items:
        lis = "".join(f"<li>{e(x)}</li>" for x in pts)
        h = f'<a href="services.html#{anchor}">{e(t)}</a>' if link else e(t)
        out.append(f'<article class="card" id="{anchor}">{icon(k)}<h3>{h}</h3><p>{e(d)}</p><ul>{lis}</ul></article>')
    return "".join(out)

STEPS = [
 ("Assess and position", "We review the business, its numbers and the promoter's objectives, and agree on valuation expectations and the right buyer or investor universe."),
 ("Prepare the materials", "A no-names teaser, an information memorandum and a data room built on clean, reconciled financials."),
 ("Market confidentially", "Curated outreach to strategic buyers and investors. The company is named only after an NDA is signed."),
 ("Negotiate and close", "Term sheet, due diligence, definitive agreements and closing, with Esya managing the process end to end."),
]

def steps_html():
    return '<ol class="steps grid g2">' + "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in STEPS) + "</ol>"

# ---------------- Pages ----------------
# ---------------- Insights (1-minute reads; every fact links to its source) ----------------
INSIGHTS = [
 {"slug": "insight-rbi-draft-nbfc-acquisition-norms-2026.html", "seo": "RBI Draft NBFC Acquisition Norms 2026 | Esya Capital", "date": "2026-12-14", "date_disp": "14/12/2026",
  "title": "RBI's draft NBFC acquisition norms: a 25% trigger and tighter fit-and-proper checks",
  "desc": "RBI's draft 2026 amendment on NBFC shareholding or control: 25% significant holding, 60-day forwarding, one-year approval validity and ongoing checks.",
  "body": """<p>On 10/12/2026 the Reserve Bank of India released for public comment the draft <b>RBI (Non-Banking Financial Companies – Acquisition of Shareholding or Control) Amendment Directions, 2026</b>. It would amend the 2025 Directions dated 28/11/2025.</p>
<h2>Key proposals</h2>
<ul><li>A defined <b>"significant holding" of 25% or more</b> of paid-up equity, with convertibles counted as converted. Acquiring a significant holding or control needs RBI's prior approval.</li>
<li>Each NBFC must adopt Board-approved fit-and-proper criteria covering integrity, source of funds and the acquirer's plans for the NBFC.</li>
<li>The NBFC must forward the application to RBI through the PRAVAAH portal <b>within 60 days</b>; if it does not, the acquirer may apply directly.</li>
<li>Approval is normally valid for <b>one year</b>. Holding below the threshold for more than six months needs fresh approval.</li>
<li>Existing holders who never obtained prior approval face a one-time fit-and-proper review within six months.</li>
<li>Unlisted NBFCs must give at least 30 days' public notice before the acquisition takes effect.</li></ul>
<h2>What it means</h2>
<p><i>Our view:</i> this is a draft, not yet law. If finalised as drafted, the trigger would sit at 25% rather than 26% under the 2025 Directions, so a 25–26% minority stake would also need approval. Acquirers should prepare CA-certified source-of-funds evidence and full ownership disclosures early.</p>""",
  "sources": [("Reserve Bank of India – Draft NBFC (Acquisition of Shareholding or Control) Amendment Directions, 2026", "https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=5254"),
              ("Reserve Bank of India – Press release, 10/12/2026", "https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64171")]},
 {"slug": "insight-tata-steel-apl-apollo-deal-restructured.html", "seo": "Tata Steel–APL Apollo: Deal Restructured | Esya Capital", "date": "2026-12-14", "date_disp": "14/12/2026",
  "title": "Tata Steel–APL Apollo: what a restructured deal teaches selling promoters",
  "desc": "Tata Steel cut its APL Apollo promoter purchase to 16.47% and dropped the business transfers, but kept the 26% open offer at ₹2,301.40 per share.",
  "body": """<p>On 23/11/2026 Tata Steel agreed to buy 26.38% of APL Apollo Tubes from promoter entity S Gupta Holding Pvt Ltd at <b>₹2,100 per share</b> in three tranches. This triggered a mandatory open offer under SEBI's Takeover Regulations for 26% at <b>₹2,301.40 per share</b>, up to ₹16,755.66 crore. The first 9.91% was bought by block deal the same day. The package also included transferring Tata Steel's tubes and colour-coated steel businesses to APL Apollo.</p>
<h2>What changed</h2>
<ul><li>After stakeholder feedback, Tata Steel's board on 01/12/2026 dropped the business transfers and cut the promoter purchase to 16.47% in total; the third tranche is gone.</li>
<li>The 26% open offer is unchanged and is scheduled to run from 15/01/2027 to 29/01/2027. Full acceptance would take Tata Steel to about 42.47%.</li>
<li>Sanjay Gupta keeps 9.91% through S Gupta Holding with a three-year lock-in, becomes non-executive vice-chairman for three years and accepts a four-year non-compete.</li></ul>
<p>Tata Steel's CEO said "only the structuring has changed".</p>
<h2>What it means</h2>
<p><i>Our view:</i> the open offer price, set under Regulations 8(1) and 8(2), is about 9.6% above the promoter's negotiated price. Promoters selling listed companies should model that gap, and keep the share sale separable from side arrangements that minority shareholders may question.</p>""",
  "sources": [("SEBI – Public Announcement, open offer for APL Apollo Tubes Ltd, 23/11/2026", "https://www.sebi.gov.in/sebi_data/commondocs/nov-2026/APL%20Apollo%20Tubes%20Limited-PA_p.pdf"),
              ("Business Standard – Tata Steel reworks APL Apollo deal, 01/12/2026", "https://www.business-standard.com/amp/companies/news/tata-steel-reworks-apl-apollo-deal-drops-asset-transfer-trims-stake-buy-126120101338_1.html"),
              ("Business Today – Open offer to begin on 15 January, 08/12/2026", "https://www.businesstoday.in/markets/stocks/story/tata-steels-open-offer-for-apl-apollo-tubes-to-begin-on-january-15-571926-2026-12-08")]},
 {"slug": "insight-india-deal-activity-november-2026.html", "seo": "India Deal Activity Nov 2026: PE at 2026 High | Esya", "date": "2026-12-14", "date_disp": "14/12/2026",
  "title": "India's deal activity in November 2026: PE money at its 2026 high",
  "desc": "November 2026 saw 65 M&A deals worth US$5.4 bn and 112 PE deals worth US$4.5 bn, the highest monthly PE value of the year. What it means for promoters.",
  "body": """<p>According to Grant Thornton Bharat's <i>Dealtracker</i> for November 2026, India recorded <b>65 M&amp;A transactions worth US$5.4 billion</b>. M&amp;A volumes fell 7% and values fell 21% compared with October.</p>
<p>Private equity moved the other way: November saw <b>112 PE transactions worth US$4.5 billion</b>, the highest monthly PE investment value between January and November 2026.</p>
<h2>What it means for promoters</h2>
<p><i>Our view:</i> with PE capital being deployed at the year's highest monthly pace, promoters considering a partial exit or growth capital have an active pool of financial investors to approach, alongside strategic buyers.</p>""",
  "sources": [("Grant Thornton Bharat – Monthly Dealtracker, November 2026", "https://www.grantthornton.in/insights/thought-leadership/monthly-dealtracker-november-2026/")]},
 {"slug": "insight-rbi-nbfc-change-of-control-rules.html", "seo": "NBFC Acquisition: RBI Approval Rules 2025 | Esya Capital", "date": "2026-12-14", "date_disp": "14/12/2026",
  "title": "Buying an NBFC? The RBI approval rules that apply now",
  "desc": "RBI's 2025 Directions on acquisition of shareholding or control of NBFCs: when prior approval is needed, the 26% trigger, and the 30-day public notice.",
  "body": """<p>The Reserve Bank of India consolidated its rules in the <b>RBI (Non-Banking Financial Companies – Acquisition of Shareholding or Control) Directions, 2025</b>, dated 28/11/2025 and effective from the date of issue.</p>
<h2>When prior RBI approval is needed</h2>
<ul><li>Any takeover or acquisition of control of an NBFC, whether or not management changes.</li>
<li>Any change in shareholding, including progressive increases over time, that results in holding <b>26% or more</b> of the paid-up equity. Increases caused by a court-approved buyback or capital reduction are exempt, but must be reported to the RBI within one month.</li></ul>
<h2>Public notice</h2>
<p>After RBI's permission, a public notice must appear in at least one leading national and one leading local vernacular newspaper, <b>at least 30 days</b> before the transfer of ownership or control takes effect.</p>
<p><i>Our view:</i> structure the deal so that consideration moves only after RBI approval and the notice period, and build both into the timeline from day one.</p>""",
  "sources": [("Reserve Bank of India – NBFC (Acquisition of Shareholding or Control) Directions, 2025", "https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12964")]},
]

def insight_page(it):
    src = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in it["sources"])
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / <a href="insights.html">Insights</a></div>
  <h1>{e(it['title'])}</h1>
  <p class="note mt0">1-minute read · {it['date_disp']} · Esya Capital</p>
</div></section>
<section><div class="wrap prose">{it['body']}
<div class="card" style="margin-top:24px"><b>Source</b><ul>{src}</ul></div>
<p style="margin-top:24px"><a href="insights.html">More insights</a> · <a href="sell-your-business.html">Sell a business</a> · <a href="buy-a-business.html">Buy a business</a></p>
</div></section>
{cta_band()}"""
    ld = [crumbs_ld("Insights", "insights.html"), {"@context": "https://schema.org", "@type": "NewsArticle", "headline": it["title"],
          "description": it["desc"], "datePublished": it["date"], "dateModified": it["date"], "inLanguage": "en-IN",
          "author": {"@id": DOMAIN + "/#org"}, "publisher": {"@id": DOMAIN + "/#org"}, "image": DOMAIN + "/assets/og-image.jpg",
          "mainEntityOfPage": DOMAIN + "/" + it["slug"], "citation": [u for _, u in it["sources"]]}]
    return body, ld

def insight_cards(items):
    return "".join(f'<article class="card"><p class="note mt0">{it["date_disp"]} · 1-minute read</p><h3><a href="{it["slug"]}">{e(it["title"])}</a></h3><p>{e(it["desc"])}</p></article>' for it in items)

insights_index = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Insights</div>
  <h1>M&amp;A insights: 1-minute reads on Indian deals and regulation</h1>
  <p class="lead">Short, sourced updates on deal activity, regulation and transaction practice in India. Every fact links to its original source.</p>
</div></section>
<section><div class="wrap"><div class="grid g2">{insight_cards(INSIGHTS)}</div></div></section>
{cta_band()}"""


home = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">Investment banking · M&amp;A advisory · India</span>
      <h1>M&amp;A and investment banking advisory for India's mid-market</h1>
      <p class="lead">Esya Capital advises promoters, corporates and investors on selling businesses, acquiring companies and raising growth capital, confidentially and from first meeting to closing.</p>
      <div class="cta-row">
        <a class="btn" href="sell-your-business.html">Sell your business</a>
        <a class="btn ghost" href="buy-a-business.html">Buy a business</a>
      </div>
    </div>
    <aside class="live-panel" aria-label="Live opportunities summary">
      <h2><span class="dot" aria-hidden="true"></span>Live right now</h2>
      <div class="stat-row">
        <div class="stat"><b>{len(SELL)}</b><small>Sell-side mandates</small></div>
        <div class="stat"><b>{len(BUY)}</b><small>Buy-side requirements</small></div>
      </div>
      <ul>{"".join(f"<li>{e(o['title'])}</li>" for o in (SELL + BUY)[:4])}</ul>
      <a class="btn" href="opportunities.html">See all opportunities</a>
    </aside>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">What we do</span>
      <h2>Investment banking services</h2>
      <p>Transaction advisory for businesses that need senior attention, rigorous numbers and access to the right buyers and investors.</p>
    </div>
    <div class="grid g3">{services_grid(link=True)}</div>
  </div>
</section>

<section>
  <div class="wrap grid g2">
    <article class="card"><h2 style="font-size:1.5rem">Selling your company?</h2><p>Confidential, competitive sale process for promoters: valuation positioning, curated buyers, negotiation and closing.</p><p style="margin-top:14px"><a class="btn sm" href="sell-your-business.html">How we sell businesses</a> &nbsp;<a href="how-to-sell-a-business-in-india.html">Read the guide</a></p></article>
    <article class="card"><h2 style="font-size:1.5rem">Looking to acquire?</h2><p>Target search, confidential promoter approach and diligence for companies, <a href="nbfc-acquisition.html">NBFCs</a> and <a href="listed-company-acquisition.html">listed companies</a>.</p><p style="margin-top:14px"><a class="btn sm" href="buy-a-business.html">How we find acquisitions</a></p></article>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Live opportunities</span>
      <h2>Companies for sale and acquisition requirements</h2>
      <p>Current sell-side mandates and buy-side requirements, shown on a no-names basis. Details are shared after an NDA.</p>
    </div>
    <div class="grid g2">{"".join(opp_card(o, "sell") for o in SELL[:2])}</div>
    <p class="center" style="margin-top:28px"><a class="btn ghost" href="opportunities.html">View all {len(SELL) + len(BUY)} live opportunities</a></p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">How we work</span>
      <h2>A disciplined, confidential deal process</h2>
    </div>
    {steps_html()}
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Why Esya Capital</span>
      <h2>Built for promoters who want a clean, confidential process</h2>
    </div>
    <div class="grid g4">
      <article class="card"><h3>Chartered accountant-led</h3><p>Financials are reconciled and diligence-ready before a buyer sees them, which shortens diligence and protects value.</p></article>
      <article class="card"><h3>Confidential by design</h3><p>No-names marketing, NDA before disclosure, and a controlled data room.</p></article>
      <article class="card"><h3>Both sides of the table</h3><p>Active sell-side mandates and buy-side requirements give us a live view of buyers, sellers and pricing.</p></article>
      <article class="card"><h3>Group backing</h3><p>An affiliate of Arihant Capital Markets Ltd., with access to its network of investors and market intermediaries.</p></article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Insights</span><h2>Latest from Indian deal markets</h2><p>1-minute reads, every fact sourced.</p></div>
    <div class="grid g2">{insight_cards(INSIGHTS[:2])}</div>
    <p style="margin-top:20px"><a href="insights.html">All insights</a></p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Sectors</span><h2>Sectors we cover</h2></div>
    <div class="chips">{"".join((f'<a href="{SECTOR_LINKS[x]}">{e(x)}</a>' if x in SECTOR_LINKS else f"<span>{e(x)}</span>") for x in SECTORS)}</div>
  </div>
</section>
{cta_band()}
'''

FAQ = [
 ("What does a sell-side M&A advisor do?", "A sell-side advisor prepares the company for sale, positions its valuation, identifies and approaches suitable buyers, runs a competitive process and negotiates the transaction through closing, so the promoter can stay focused on running the business."),
 ("How is confidentiality maintained during a sale?", "The company is marketed on a no-names basis using a short teaser. Its name, financials and documents are shared only after a buyer signs a non-disclosure agreement, and access to the data room is controlled and logged."),
 ("Do you work with listed companies and NBFCs?", "Yes. We advise on the acquisition and sale of controlling stakes in listed companies and RBI-registered NBFCs. Where a transaction requires a SEBI-registered merchant banker, such as an open offer, we work alongside one."),
 ("What size of transactions do you advise on?", "Our focus is promoter-run and mid-market companies, along with acquisitions of listed companies and NBFCs."),
 ("How do I share a company for sale or an acquisition requirement?", "Email us with a brief, no-names description. We sign an NDA before any confidential information is exchanged."),
]
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

services = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Services</div>
  <h1>Investment banking and M&amp;A advisory services</h1>
  <p class="lead">Sell-side and buy-side M&amp;A, growth capital, listed company and NBFC transactions, and CA-led due diligence for Indian businesses.</p>
</div></section>
<section><div class="wrap"><div class="grid g3">{services_grid()}</div></div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Process</span><h2>From mandate to closing</h2></div>
  {steps_html()}
</div></section>
<section><div class="wrap prose">
  <h2 class="mt0">Frequently asked questions</h2>
  {"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)}
</div></section>
{cta_band()}
'''

opps = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Live Opportunities</div>
  <h1>Live M&amp;A opportunities: companies for sale and acquisition requirements</h1>
  <p class="lead">Current sell-side mandates and buy-side requirements handled by Esya Capital. All opportunities are on a no-names basis; details are shared after an NDA.</p>
  <nav class="tabs" aria-label="Opportunity type" style="margin-top:22px;margin-bottom:0">
    <a href="#sell-side">Sell-side · {len(SELL)}</a><a href="#buy-side">Buy-side · {len(BUY)}</a>
  </nav>
</div></section>
<section id="sell-side"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Sell-side</span><h2>Companies for sale</h2>
  <p>Businesses whose promoters or shareholders have mandated a sale. Strategic buyers and investors are invited to express interest.</p></div>
  <div class="grid g2">{"".join(opp_card(o, "sell") for o in SELL)}</div>
</div></section>
<section id="buy-side" class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Buy-side</span><h2>Acquisition requirements</h2>
  <p>Our clients are looking to acquire companies that match these profiles. Promoters and advisors of matching companies are invited to get in touch.</p></div>
  <div class="grid g2">{"".join(opp_card(o, "buy") for o in BUY)}</div>
  <p class="note">Each listing shows only a glimpse. The company name, financials and full criteria are shared by email after a non-disclosure agreement is signed. Figures are indicative and not independently verified. This page is not an offer or solicitation to buy or sell any security.</p>
</div></section>
<section><div class="wrap"><div class="card" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap">
  <div><h2 class="mt0" style="font-size:1.4rem">Get new deals first</h2><p>Acquirers, PE funds and family offices: register your criteria and receive a glimpse of every matching company.</p></div>
  <a class="btn" href="register-as-buyer.html">Register as a buyer</a></div></div></section>
{cta_band("Want your company or requirement listed here?", "Share your mandate in confidence. We list opportunities only on a no-names basis, with the client's consent.")}
'''

about = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / About</div>
  <h1>About Esya Capital</h1>
  <p class="lead">An M&amp;A and investment banking advisory firm based in {CITY}, serving promoters, corporates and investors across India. An affiliate of Arihant Capital Markets Ltd.</p>
</div></section>
<section><div class="wrap grid g2" style="align-items:start">
  <div class="prose">
    <h2 class="mt0">Who we are</h2>
    <p>Esya Capital Private Limited advises on the sale and acquisition of businesses and on raising capital. We work with promoter-run and mid-market companies that need a confidential, well-run process and an advisor who understands their numbers.</p>
    <p>Every mandate starts with the financials. Our chartered accountant-led team reconciles and tests the numbers before a buyer or investor sees them, which shortens diligence and protects value at the negotiating table.</p>
    <h2>Our approach</h2>
    <p>We run a small number of mandates at a time, with senior involvement from first meeting to closing. Opportunities are marketed on a no-names basis, and information is released only under an NDA.</p>
  </div>
  <article class="card">
    <img src="assets/esya-arihant-logo.png" alt="Esya Capital, an affiliate of Arihant Capital Markets Ltd." width="320" height="272" loading="lazy" style="max-width:220px;margin-bottom:18px">
    <h3>Leadership</h3>
    <p><b style="color:var(--ink)">CA Nirdesh Badjatya</b><br>Chartered Accountant. Leads deal origination and execution at Esya Capital, drawing on his practice in statutory audit, taxation and corporate restructuring.</p>
  </article>
</div></section>
{cta_band()}
'''

contact = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Contact</div>
  <h1>Contact Esya Capital</h1>
  <p class="lead">Selling a business, looking for an acquisition or raising capital? Start with a confidential conversation.</p>
</div></section>
<section><div class="wrap contact-grid">
  <div>
    <ul class="contact-list">
      <li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><b>Office</b>{CITY}, Maharashtra, India</li>
    </ul>
    <p class="note">Confidential information is exchanged only after an NDA.</p>
  </div>
  <div class="card">
    <h2 class="mt0" style="font-size:1.35rem">Send an enquiry</h2>
    <form id="enquiry" action="{FORM_ACTION}" method="POST">{form_hidden("Esya website – contact enquiry", "contact.html")}
      <label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required>
      <label for="f-email">Your email</label><input id="f-email" name="email" type="email" autocomplete="email" required>
      <label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization">
      <label for="f-phone">Your phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel">
      <label for="f-type">I want to</label>
      <select id="f-type" name="type">
        <option>Sell my company / a stake</option><option>Acquire a company</option>
        <option>Raise capital</option><option>Discuss a live opportunity</option><option>Something else</option>
      </select>
      <label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Brief description – no confidential details needed at this stage"></textarea>
      <button class="btn" type="submit">Send enquiry</button>
    </form>
  </div>
</div></section>

'''

legal = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Disclaimer &amp; Privacy</div>
  <h1>Disclaimer and privacy</h1>
</div></section>
<section><div class="wrap prose">
  <h2 class="mt0">Disclaimer</h2>
  <p>The information on this website is for general information only. Opportunities are presented on a no-names basis with figures that are indicative and rounded, based on information provided by companies or clients, and are not independently verified.</p>
  <p>Nothing on this website is an offer, invitation or solicitation to buy or sell any security, business or asset, or investment advice. Any transaction is subject to due diligence, definitive agreements and applicable approvals. Detailed information is shared only with qualified parties after a non-disclosure agreement.</p>
  <h2>Privacy</h2>
  <p>When you contact us by email or through a form on this website, we use the information you share only to respond to your enquiry and to evaluate a potential engagement. Website forms are delivered to our inbox through the FormSubmit email service. We do not sell your information. This website does not use advertising cookies.</p>
  <p>To ask about, correct or delete information you have shared with us, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
'''

notfound = '''
<section class="page-hero"><div class="wrap">
  <h1>Page not found</h1>
  <p class="lead">The page you are looking for has moved or does not exist.</p>
  <div class="cta-row"><a class="btn" href="index.html">Go to home</a><a class="btn ghost" href="opportunities.html">Live opportunities</a></div>
</div></section>'''

# ---------------- SEO landing pages (spliced into build.py before PAGES) ----------------
REV_BANDS = ["Below ₹10 Cr", "₹10–50 Cr", "₹50–100 Cr", "₹100–250 Cr", "₹250–500 Cr", "Above ₹500 Cr", "Not applicable"]

def mandate_form(default, fid, page="website"):
    opts = ["Sell my company / a stake", "Acquire a company", "Buy or sell an NBFC", "Acquire a listed company",
            "Raise capital", "Discuss a live opportunity", "Something else"]
    o = "".join(f'<option{" selected" if x == default else ""}>{e(x)}</option>' for x in opts)
    b = "".join(f"<option>{e(x)}</option>" for x in REV_BANDS)
    return f'''<div class="card" id="mandate">
  <h2 class="mt0" style="font-size:1.35rem">Share your mandate in confidence</h2>
  <p>No-names details are enough at this stage. We sign an NDA before anything confidential is exchanged.</p>
  <form class="mandate-form" id="{fid}" action="{FORM_ACTION}" method="POST">{form_hidden("Esya website – new mandate enquiry", page)}
    <label for="{fid}-name">Name</label><input id="{fid}-name" name="name" autocomplete="name" required>
    <label for="{fid}-email">Your email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required>
    <label for="{fid}-company">Company</label><input id="{fid}-company" name="company" autocomplete="organization">
    <label for="{fid}-type">I want to</label><select id="{fid}-type" name="type">{o}</select>
    <label for="{fid}-sector">Sector</label><input id="{fid}-sector" name="sector" placeholder="e.g. FMCG, pharma, IT services, NBFC">
    <label for="{fid}-rev">Revenue / deal size</label><select id="{fid}-rev" name="rev">{b}</select>
    <label for="{fid}-msg">Brief</label><textarea id="{fid}-msg" name="message" placeholder="What you want to achieve and by when"></textarea>
    <button class="btn" type="submit">Send to Esya Capital</button>
    <p class="note">Goes straight to our team. Or email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </form>
</div>'''

FORM_JS = ""

def faq_html(faq):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)

def faq_schema(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def service_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "serviceType": name, "url": DOMAIN + "/" + path, "provider": {"@id": DOMAIN + "/#org"},
            "areaServed": {"@type": "Country", "name": "India"}}

def landing(path, crumb, h1, lead, blocks, faq, form_default, opp_kind=None, related=()):
    opps = ""
    if opp_kind:
        items = SELL if opp_kind == "sell" else BUY
        lbl = "Companies currently for sale" if opp_kind == "sell" else "Current acquisition requirements"
        opps = f'''<section class="alt"><div class="wrap"><div class="section-head"><span class="eyebrow">Live now</span><h2>{lbl}</h2></div>
<div class="grid g2">{"".join(opp_card(o, opp_kind) for o in items)}</div>
<p style="margin-top:22px"><a href="opportunities.html">See all live opportunities</a></p></div></section>'''
    rel = ""
    if related:
        rel = '<h2>Related</h2><ul>' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in related) + "</ul>"
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / {e(crumb)}</div>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  <div class="cta-row"><a class="btn" href="#mandate">Share your mandate</a><a class="btn ghost" href="opportunities.html">Live opportunities</a></div>
</div></section>
<section><div class="wrap contact-grid" style="align-items:start">
  <div class="prose">{blocks}
    <h2>Frequently asked questions</h2>{faq_html(faq)}{rel}
  </div>
  <div style="position:sticky;top:90px">{mandate_form(form_default, "mf", path)}</div>
</div></section>
{opps}
{cta_band()}
{FORM_JS}'''
    return body

def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

# ---- Sell your business ----
SELL_FAQ = [
 ("How long does it take to sell a business in India?", "A well-prepared sale of a mid-sized private company typically takes six to nine months from mandate to closing: about six to eight weeks to prepare materials, two to three months of buyer outreach and negotiation, and the rest for due diligence and definitive agreements."),
 ("How is my company valued?", "Buyers usually price a business on a multiple of EBITDA, cross-checked against discounted cash flows and recent comparable deals. Quality of earnings, customer concentration, growth visibility and clean compliance move the multiple more than any single number."),
 ("Will my employees, customers or competitors find out?", "Not from us. The business is marketed on a no-names basis with a short teaser, and the company's name is disclosed only to buyers who sign an NDA. Data room access is controlled and logged."),
 ("Can I sell only part of my stake?", "Yes. Promoters often sell a majority stake and keep a minority, or bring in a private equity investor for a partial exit. We structure the transaction around your objective."),
 ("What documents are needed to start?", "Three years of audited financial statements, the latest management accounts, a short business overview and the shareholding pattern are enough for an initial assessment."),
]
SELL_BODY = f'''
<h2 class="mt0">Sell your company to the right buyer, at the right value</h2>
<p>Selling a business is usually a one-time event for a promoter, and the price achieved depends as much on preparation and process as on the business itself. Esya Capital runs a confidential, competitive sale process for promoter-owned and mid-market companies across India, from valuation positioning to closing.</p>
<h2>When promoters come to us</h2>
{ul(["Full exit and retirement, or no family successor", "Sale of a non-core subsidiary or business division", "Partial stake sale to a strategic buyer or private equity fund", "Consolidation: selling to a larger player in the same sector", "Separation between promoter families or partners"])}
<h2>How we run a sell-side mandate</h2>
<ol>
<li><b>Valuation and readiness.</b> We review three years of financials, normalise EBITDA and flag the diligence issues a buyer would find, so they are fixed or explained upfront.</li>
<li><b>Materials.</b> A no-names teaser, an information memorandum and a structured data room.</li>
<li><b>Buyer outreach.</b> A targeted list of strategic acquirers, listed companies, private equity funds and family offices, approached confidentially.</li>
<li><b>Negotiation.</b> Competitive bids, term sheet, price and structure, including earn-outs and promoter transition.</li>
<li><b>Closing.</b> Due diligence management and definitive agreements through completion.</li>
</ol>
<h2>What makes a business sell at a better multiple</h2>
{ul(["Reconciled, audit-ready financials and clean tax and GST records", "Low customer and supplier concentration", "A management team that can run the business without the promoter", "Clear growth levers and spare capacity", "Owned or long-lease assets and valid licences"])}
<p>As a chartered accountant-led firm, we get the numbers right before a buyer sees them. That shortens diligence and protects the agreed price.</p>
'''

# ---- Buy a business ----
BUY_FAQ = [
 ("How do you find companies that are not publicly for sale?", "Most good acquisitions are not advertised. We screen companies against your brief, approach promoters directly and confidentially, and test their interest in a sale before introducing you."),
 ("Do you only work on listed or large targets?", "No. We search for private companies of all sizes, as well as listed companies and RBI-registered NBFCs where control is available."),
 ("Who pays your fee on a buy-side mandate?", "On a buy-side mandate the acquirer engages us and pays our fee, typically a retainer plus a success fee on completion. Terms are agreed in a written mandate."),
 ("Can you help with due diligence after we find a target?", "Yes. We coordinate financial, tax and compliance due diligence, and help structure the transaction and negotiate definitive agreements."),
]
BUY_BODY = f'''
<h2 class="mt0">Acquire the right company, with diligence you can trust</h2>
<p>Esya Capital helps corporates, family offices, private equity funds and first-time acquirers find, evaluate and close acquisitions in India. We work from your brief: sector, geography, size, licences and the profile of the business you want to own.</p>
<h2>What we search for</h2>
{ul(["Operating companies for strategic or bolt-on acquisitions", "Companies with specific licences, approvals or operating history", "Listed companies with a controlling stake available", "RBI-registered NBFCs, listed and unlisted", "Distressed or turnaround assets"])}
<h2>Our buy-side process</h2>
<ol>
<li><b>Acquisition brief.</b> Sector, size, geography, must-have criteria and budget.</li>
<li><b>Target screening.</b> Long-list from databases, filings and our network, then a scored shortlist.</li>
<li><b>Confidential approach.</b> We contact promoters on your behalf and test their willingness to sell.</li>
<li><b>Evaluation.</b> Preliminary financial review and valuation range before you commit time.</li>
<li><b>Deal execution.</b> Term sheet, due diligence, structuring and definitive agreements.</li>
</ol>
<h2>Promoters and advisors: have a company that fits?</h2>
<p>If you own or advise a company that matches one of our <a href="opportunities.html#buy-side">live acquisition requirements</a>, share a no-names summary. We respond to every relevant submission.</p>
'''

# ---- NBFC ----
NBFC_FAQ = [
 ("Is RBI approval required to buy an NBFC?", "Yes. Under the RBI (Non-Banking Financial Companies – Acquisition of Shareholding or Control) Directions, 2025, any takeover or acquisition of control of an NBFC, and any change in shareholding that results in holding 26% or more of its paid-up equity, needs the prior written permission of the Reserve Bank. After approval, a public notice must be published at least 30 days before the transfer."),
 ("What does a buyer check before acquiring an NBFC?", "A valid certificate of registration and its category, net owned fund, loan book quality, RBI returns and inspection history, ROC filings, tax records, pending litigation, and the fit and proper status of the incoming promoters and directors."),
 ("What about a listed NBFC?", "A listed NBFC brings both RBI and SEBI requirements. Acquiring 25% or more of the voting rights, or control, also triggers an open offer under the SEBI takeover regulations, which must be managed by a SEBI-registered merchant banker."),
 ("How long does an NBFC transaction take?", "Allow for the RBI approval timeline in addition to diligence and documentation. Transactions are usually structured so that money and shares change hands only after approval is received."),
]
NBFC_BODY = f'''
<h2 class="mt0">NBFC acquisitions and sales, handled end to end</h2>
<p>Buying a registered NBFC can be faster than applying for a fresh certificate of registration, and selling a dormant or small NBFC can unlock value for its promoters. Esya Capital advises buyers and sellers of listed and unlisted, non-deposit-taking NBFCs across India.</p>
<h2>For buyers</h2>
{ul(["Search for NBFCs matching your category, net owned fund and geography", "Diligence on the certificate of registration, loan book, RBI returns and compliance history", "Preparation of the RBI prior-approval application and the 30-day public notice", "Structuring so that consideration moves only after approval"])}
<h2>For sellers</h2>
{ul(["Valuation and buyer positioning for clean, compliant NBFCs", "Confidential outreach to pre-qualified acquirers", "Clean-up of filings and records before diligence", "Management of the approval and closing process"])}
<h2>Live NBFC requirements</h2>
<p>We currently hold mandates from clients looking to acquire both <a href="opportunities.html#mandate-b-02">listed</a> and <a href="opportunities.html#mandate-b-03">unlisted</a> RBI-registered NBFCs. If you are a promoter or director of an NBFC considering a sale, write to us.</p>
'''

# ---- Listed company ----
LISTED_FAQ = [
 ("Does acquiring a listed company trigger an open offer?", "Yes. Under the SEBI (Substantial Acquisition of Shares and Takeovers) Regulations, 2011, acquiring 25% or more of the voting rights, or control, of a listed company triggers a mandatory open offer to public shareholders. The open offer is managed by a SEBI-registered merchant banker, whom we work alongside."),
 ("What makes a listed company a good acquisition target?", "Trading that is not suspended, up-to-date LODR filings, minimum public shareholding met, a clean balance sheet without material contingent liabilities, and no pending SEBI or exchange action."),
 ("Why acquire a listed company instead of listing through an IPO?", "An acquisition can give an operating business access to the capital markets with a known shareholder base. It also carries the target's history, so diligence on past compliance, litigation and liabilities is critical."),
 ("Do you help promoters who want to sell a listed company?", "Yes. We find and qualify acquirers for promoter stakes in listed companies, and coordinate with the merchant banker, legal counsel and exchanges through the open offer and closing."),
]
LISTED_BODY = f'''
<h2 class="mt0">Acquire or sell a controlling stake in a listed company</h2>
<p>Esya Capital advises acquirers seeking control of companies listed on BSE or NSE, including companies with limited operations, and promoters looking to sell their listed company stake. We identify and qualify targets, run diligence and coordinate the regulatory process with the SEBI-registered merchant banker and legal counsel.</p>
<h2>What we check in a listed target</h2>
{ul(["Trading status on BSE / NSE, and any suspension history", "LODR compliance, shareholding pattern and minimum public shareholding", "Balance sheet quality, contingent liabilities and tax demands", "Pending litigation and SEBI, exchange or ROC actions", "Promoter group structure and pledged shares"])}
<h2>Live requirement</h2>
<p>We currently hold a <a href="opportunities.html#mandate-b-01">mandate to acquire a controlling stake</a> in a listed company with limited operations, in any sector. Promoters considering an exit are invited to write to us in confidence.</p>
'''

# ---- Mumbai ----
INDORE_FAQ = [
 ("Do you only work with companies in Mumbai?", "No. We are based in Mumbai and work with promoters and companies across India, and with acquirers and investors from India and abroad."),
 ("Can we meet in person?", "Yes. For businesses in Mumbai we can meet at your office. For companies elsewhere in India we meet in person or by video. Write to us to set up a confidential first meeting."),
 ("What kinds of businesses do you advise?", "Manufacturing, FMCG and food processing, pharma, technology and IT services, financial services and NBFCs, and other promoter-run businesses looking to sell, acquire or raise capital."),
]
INDORE_BODY = f'''
<h2 class="mt0">An M&amp;A and investment banking advisor based in Mumbai</h2>
<p>Mumbai is where India's deal-making happens: strategic acquirers, private equity funds, family offices, listed companies and their advisors are concentrated here. Esya Capital works from Mumbai to connect promoter-run and mid-market businesses from across India with these buyers and investors.</p>
<h2>What we do</h2>
{ul(['<a href="sell-your-business.html">Sale of a company or a stake</a> to strategic buyers or private equity', '<a href="buy-a-business.html">Acquisitions</a> of companies, <a href="nbfc-acquisition.html">NBFCs</a> and <a href="listed-company-acquisition.html">listed companies</a>', "Growth capital from private equity funds and family offices", "Promoter exits, family separations and succession planning", "CA-led financial and tax due diligence"])}
<h2>Why work with a Mumbai-based advisor</h2>
<p>Being close to the buyers and investors means faster introductions, in-person meetings with decision-makers, and a current view of how deals are being priced. We pair that with chartered accountant-led preparation, so your financials meet the standard these buyers expect.</p>
'''

# ---- Guide ----
GUIDE_FAQ = [
 ("Should I approach buyers myself?", "Approaching one buyer directly usually removes competitive tension and weakens your price. A managed process with several qualified buyers produces better terms and keeps the sale confidential."),
 ("What is a teaser and an information memorandum?", "A teaser is a one-page, no-names summary used to test interest. An information memorandum is a detailed document on the business, shared only after an NDA is signed."),
 ("Share sale or business transfer – which is better?", "A share sale transfers the company with its licences, contracts and history. A business transfer or slump sale moves selected assets and liabilities. The right choice depends on tax, licences, liabilities and what the buyer wants, so it should be decided with your tax advisor early."),
]
GUIDE_BODY = f'''
<h2 class="mt0">1. Decide what you want from the sale</h2>
<p>Be clear on the objective before talking to anyone: a full exit, a majority sale with a retained stake, or a partial exit to fund growth. It also helps to fix your walk-away price, your timeline and your role after the sale. These answers decide which buyers to approach and how to structure the deal.</p>
<h2>2. Get the numbers buyer-ready</h2>
<p>Buyers value a business on its normalised earnings, so start with three years of audited accounts and current management accounts. Separate one-off and promoter-related expenses, reconcile GST and tax records, and resolve open compliance points. Problems found by the buyer's diligence team cost far more in price than problems fixed in advance.</p>
<h2>3. Understand how buyers will value you</h2>
<p>Most buyers use an EBITDA multiple, cross-checked against discounted cash flows and comparable transactions. Growth visibility, margins, customer concentration, management depth and asset ownership move the multiple. A realistic valuation range at the start avoids a failed process later.</p>
<h2>4. Prepare confidential materials</h2>
<p>A no-names teaser tests interest without revealing the company. Interested buyers sign an NDA and then receive the information memorandum. A structured data room follows for shortlisted bidders.</p>
<h2>5. Run a competitive process</h2>
<p>Approach a curated list of strategic buyers, private equity funds and family offices together, so that bids can be compared on price, structure and certainty. Competition is the strongest lever a seller has.</p>
<h2>6. Negotiate the term sheet</h2>
<p>Beyond price, negotiate the structure (cash, earn-out, retained stake), the working capital and net debt adjustments, the representations and warranties, the indemnities and the promoter's transition role. These terms often matter as much as the headline value.</p>
<h2>7. Due diligence and closing</h2>
<p>Expect financial, tax, legal and commercial diligence, followed by the share purchase agreement and any regulatory approvals your sector needs. A well-prepared seller moves through this stage in weeks rather than months.</p>
<p><b>Thinking of selling?</b> <a href="sell-your-business.html">See how Esya Capital runs a sell-side mandate</a>, or share a no-names brief using the form.</p>
'''

LANDING = [
 ("sell-your-business.html", "Sell Your Business in India | Sell-Side M&A Advisor | Esya",
  "Sell your company in India with a confidential, competitive process. CA-led sell-side M&A advisory for promoters: valuation, buyers, negotiation, closing.",
  "Sell a Business", "Sell your business in India with a confidential, competitive process",
  "Esya Capital is a sell-side M&amp;A advisor for promoters and shareholders. We position your company, find the right buyers and negotiate the best terms, while keeping the sale confidential.",
  SELL_BODY, SELL_FAQ, "Sell my company / a stake", "sell", "Sell-side M&A advisory", 0.9,
  [("how-to-sell-a-business-in-india.html", "How to sell a business in India: a step-by-step guide"), ("nbfc-acquisition.html", "Selling an NBFC"), ("listed-company-acquisition.html", "Selling a listed company stake")]),
 ("buy-a-business.html", "Buy a Business in India | Acquisition Advisory | Esya Capital",
  "Looking to acquire a company in India? Esya Capital finds, screens and approaches targets confidentially, and runs diligence through closing.",
  "Buy a Business", "Buy a business in India: target search, diligence and deal execution",
  "Esya Capital finds acquisition targets that match your brief, including companies that are not publicly for sale, and takes the deal through due diligence to closing.",
  BUY_BODY, BUY_FAQ, "Acquire a company", "buy", "Buy-side acquisition advisory", 0.9,
  [("opportunities.html#sell-side", "Companies currently for sale"), ("nbfc-acquisition.html", "Buying an NBFC"), ("listed-company-acquisition.html", "Acquiring a listed company")]),
 ("nbfc-acquisition.html", "NBFC for Sale & NBFC Acquisition in India | Esya Capital",
  "Buy or sell an RBI-registered NBFC in India. Target search, diligence, RBI prior-approval support and closing for listed and unlisted NBFCs.",
  "NBFC Acquisition", "Buy or sell an NBFC in India",
  "Advisory on the acquisition and sale of RBI-registered, non-deposit-taking NBFCs, listed and unlisted, including diligence and the RBI prior-approval process.",
  NBFC_BODY, NBFC_FAQ, "Buy or sell an NBFC", None, "NBFC acquisition advisory", 0.8,
  [("listed-company-acquisition.html", "Acquiring a listed company"), ("buy-a-business.html", "Buy-side acquisition advisory")]),
 ("listed-company-acquisition.html", "Acquire a Listed Company in India | Takeover Advisory | Esya",
  "Acquire a controlling stake in a BSE / NSE listed company, or sell a promoter stake. Target search, diligence and coordination of the SEBI open offer.",
  "Listed Company Acquisition", "Acquire or sell a controlling stake in a listed company",
  "Target search, diligence and transaction management for acquisitions of companies listed on BSE and NSE, with the open offer coordinated alongside a SEBI-registered merchant banker.",
  LISTED_BODY, LISTED_FAQ, "Acquire a listed company", None, "Listed company acquisition advisory", 0.8,
  [("nbfc-acquisition.html", "Buying a listed NBFC"), ("buy-a-business.html", "Buy-side acquisition advisory")]),
 ("ma-advisor-mumbai.html", "M&A Advisor in Mumbai | Investment Banking Advisory | Esya",
  "Esya Capital is an M&A and investment banking advisor in Mumbai helping promoters across India sell businesses, acquire companies and raise capital.",
  "M&A Advisor in Mumbai", "M&amp;A and investment banking advisor in Mumbai",
  "Sell-side and buy-side M&amp;A, growth capital and due diligence for promoter-run and mid-market businesses, from Mumbai.",
  INDORE_BODY, INDORE_FAQ, "Sell my company / a stake", "sell", "M&A advisory in Mumbai", 0.8,
  [("sell-your-business.html", "Sell your business"), ("buy-a-business.html", "Buy a business")]),
 ("how-to-sell-a-business-in-india.html", "How to Sell a Business in India: Step-by-Step Guide | Esya",
  "A practical guide for promoters on selling a company in India: objectives, financial readiness, valuation, teaser and IM, buyer process, term sheet and closing.",
  "Guide: Selling a Business", "How to sell a business in India: a step-by-step guide for promoters",
  "Seven steps that decide whether a sale closes, and at what price, written for owners of promoter-run and mid-market companies.",
  GUIDE_BODY, GUIDE_FAQ, "Sell my company / a stake", None, None, 0.8,
  [("sell-your-business.html", "Sell-side M&A advisory"), ("opportunities.html", "Live opportunities")]),
]

# ---- Sector sell-side pages and buyer registration (spliced before LANDING_PAGES) ----
def sector_body(intro, drivers, buyers, note):
    return f'''
<h2 class="mt0">{intro[0]}</h2>
<p>{intro[1]}</p>
<h2>What buyers pay for in this sector</h2>
{ul(drivers)}
<h2>Who typically buys</h2>
{ul(buyers)}
<h2>How Esya Capital runs the sale</h2>
<p>A confidential, competitive process: valuation positioning, a no-names teaser, an information memorandum after NDA, targeted outreach to the buyers above, and negotiation through to closing. {note}</p>
<p>See the full <a href="sell-your-business.html">sell-side process</a> or read <a href="how-to-sell-a-business-in-india.html">how to sell a business in India</a>.</p>
'''

FMCG_FAQ = [
 ("What multiple do FMCG and food businesses sell at?", "It depends on brand strength, growth, margins and distribution reach. Branded businesses with pan-India or strong regional distribution command higher multiples than private-label or contract manufacturers. We give you a realistic range after reviewing your financials."),
 ("Will a buyer keep my brand?", "Strategic buyers usually acquire a regional brand to add it to their portfolio and distribution. Brand continuity, and your role after the sale, can be negotiated as part of the deal."),
 ("Is my distributor network an asset in the sale?", "Yes. A wide, diversified distributor base with low concentration is one of the main reasons FMCG acquirers buy rather than build."),
]
PHARMA_FAQ = [
 ("Which licences transfer with a pharma company?", "In a share sale the company keeps its drug licences, manufacturing approvals and product registrations, subject to any intimation or approval conditions in each licence. In a business transfer, many licences have to be obtained afresh. The structure should be chosen with this in mind."),
 ("Do buyers acquire small pharma trading and distribution companies?", "Yes. Established trading and distribution companies with clean licences, GST and banking history are sought by buyers who want an operating platform quickly. We currently hold such a buy-side requirement."),
 ("What do pharma buyers check most closely?", "Licence validity and compliance, regulatory inspection history, product registrations, quality systems, pending notices, and the consistency of reported turnover with GST and bank records."),
]
IT_FAQ = [
 ("How are IT services companies valued?", "Buyers look at revenue growth, EBITDA margin, client concentration, contract tenure, offshore delivery mix and employee retention. Recurring, multi-year client relationships raise the multiple."),
 ("Can founders stay on after the sale?", "Usually yes, and buyers often require it for a transition period. Earn-outs linked to client retention and growth are common in IT services deals."),
 ("Do you work with companies serving US clients?", "Yes. India-delivery companies with US or European clients are attractive to Indian IT firms and to international buyers seeking offshore capacity. We currently hold such a sell-side mandate."),
]
MFG_FAQ = [
 ("Do buyers pay for idle capacity?", "Buyers value capacity headroom when they can fill it with their own products or customers. Spare capacity that allows growth with limited capex supports a higher valuation."),
 ("What if the land and building are owned by the promoter?", "This is common. The property can be transferred into the company, sold separately or leased to the buyer. The choice affects price, tax and stamp duty, so it should be decided early."),
 ("Can I sell only one plant or division?", "Yes, through a business transfer or by first restructuring the division into a separate company. We help you choose the structure buyers prefer."),
]

FMCG_BODY = sector_body(
 ("Sell your FMCG or food business to the right acquirer", "India's packaged food and consumer sector is consolidating. Large FMCG companies, listed mid-caps and consumer-focused private equity funds are buying regional brands, manufacturing capacity and distribution reach rather than building them. Esya Capital runs confidential sale processes for promoters of confectionery, snacks, staples, beverages and other consumer businesses."),
 ["Brand recall and repeat purchase in core markets", "Breadth and quality of the distributor and retail network", "Gross margin and EBITDA trend over three years", "Owned, compliant manufacturing with spare capacity", "Export presence and new-product pipeline"],
 ["Listed FMCG and packaged-food companies adding categories", "Regional snack and food companies expanding nationally", "Consumer-focused private equity funds and family offices", "Diversified conglomerates entering consumer"],
 "We currently hold a live sell-side mandate in branded confectionery.")
PHARMA_BODY = sector_body(
 ("Sell or acquire a pharma company in India", "Pharma transactions turn on licences, compliance and the quality of the records. Esya Capital advises promoters selling pharmaceutical manufacturing, trading and distribution companies, and acquirers looking for an operating pharma platform with clean approvals and history."),
 ["Valid drug licences, approvals and product registrations", "Inspection and compliance history without material observations", "Brand portfolio and doctor or channel reach (for branded generics)", "Consistent turnover supported by GST and bank records", "Debt-free, litigation-free balance sheet"],
 ["Indian pharma companies seeking brands, capacity or licences", "Trading and import groups needing an established licensed entity", "Private equity funds focused on healthcare", "International companies entering India"],
 "We also hold a live buy-side requirement for an established pharma trading company in Hyderabad.")
IT_BODY = sector_body(
 ("Sell your IT services company to a strategic or financial buyer", "IT services companies with steady client relationships and offshore delivery are in demand from Indian IT firms building capabilities, global companies adding delivery capacity and private equity funds building platforms. Esya Capital advises founders on full and partial exits."),
 ["Revenue growth and EBITDA margin", "Long-standing, diversified client relationships", "Share of recurring or multi-year contract revenue", "Delivery capability in data, cloud, applications or niche technologies", "Low attrition and a management team beyond the founders"],
 ["Indian IT services companies, listed and unlisted", "Global IT companies seeking India delivery", "Private equity-backed IT services platforms", "Strategic buyers acquiring niche technology skills"],
 "We currently hold a live sell-side mandate for an India-delivery IT services company with US clients.")
MFG_BODY = sector_body(
 ("Sell your manufacturing company at full value", "Manufacturing businesses are bought for capacity, customer approvals, location and know-how. Esya Capital helps promoters of engineering, packaging, chemicals, components and other manufacturing companies find buyers who value these assets, and structure the sale around land, plant and people."),
 ["Approved-vendor status with large customers", "Capacity utilisation and room to grow with limited capex", "Owned or long-lease land and building with clear title", "Environmental, factory and other approvals in order", "Stable workforce and second-line management"],
 ["Larger players in the same industry consolidating capacity", "Customers integrating backwards into supply", "Private equity funds building manufacturing platforms", "International companies setting up in India through acquisition"],
 "")

BUYER_REG_FAQ = [
 ("What happens after I register?", "We record your acquisition criteria and send you a no-names glimpse when a matching opportunity comes in. The company's name and details follow after you sign an NDA."),
 ("Is there a fee to register?", "No fee is charged for registering your acquisition criteria. Fees, if any, are agreed in writing before a specific transaction."),
 ("Can you also search for targets that are not for sale?", "Yes. For a proactive search, we take a buy-side mandate and approach promoters on your behalf. See buy-side acquisition advisory."),
]
BUYER_REG_BODY = '''
<h2 class="mt0">Get new deals before they are widely marketed</h2>
<p>Register your acquisition criteria with Esya Capital and receive a confidential, no-names glimpse whenever a matching company comes in: sector, size band and deal type. Names and financials are shared after an NDA.</p>
<h2>Who should register</h2>
<ul><li>Corporates looking for strategic or bolt-on acquisitions</li><li>Private equity funds and family offices</li><li>Listed companies seeking growth through acquisition</li><li>Individuals and groups looking to acquire NBFCs or listed companies</li></ul>
<h2>What to tell us</h2>
<ul><li>Sectors and sub-sectors of interest</li><li>Revenue or deal-size range</li><li>Geography and stake (majority, 100%, minority)</li><li>Any must-have licences, approvals or assets</li></ul>
<p>See the <a href="opportunities.html">opportunities live right now</a>.</p>
'''

LANDING += [
 ("sell-fmcg-food-business.html", "Sell an FMCG or Food Business in India | Esya Capital",
  "Sell your FMCG, food or confectionery company to listed FMCG players and consumer PE funds. Confidential sell-side M&A advisory in India.",
  "Sell an FMCG / Food Business", "Sell an FMCG or food business in India",
  "Confidential sell-side advisory for promoters of packaged food, confectionery, snacks, beverages and consumer brands.",
  FMCG_BODY, FMCG_FAQ, "Sell my company / a stake", "sell", "Sell-side M&A advisory for FMCG and food businesses", 0.8,
  [("sell-your-business.html", "Sell your business"), ("opportunities.html#sell-side", "Companies currently for sale")]),
 ("sell-pharma-company.html", "Sell or Buy a Pharma Company in India | Esya Capital",
  "Sell or acquire a pharmaceutical manufacturing, trading or distribution company in India. Licence-focused diligence and confidential M&A advisory.",
  "Pharma M&A", "Sell or buy a pharma company in India",
  "M&amp;A advisory for pharmaceutical manufacturing, trading and distribution companies, with diligence built around licences and compliance.",
  PHARMA_BODY, PHARMA_FAQ, "Sell my company / a stake", "buy", "Pharma M&A advisory", 0.8,
  [("sell-your-business.html", "Sell your business"), ("buy-a-business.html", "Buy a business")]),
 ("sell-it-services-company.html", "Sell an IT Services Company in India | Esya Capital",
  "Sell your IT services or software services company to Indian IT firms, global buyers or PE platforms. Confidential M&A advisory for founders.",
  "Sell an IT Services Company", "Sell an IT services company in India",
  "Full and partial exits for founders of IT services, data, cloud and application management companies with Indian or offshore delivery.",
  IT_BODY, IT_FAQ, "Sell my company / a stake", "sell", "Sell-side M&A advisory for IT services companies", 0.8,
  [("sell-your-business.html", "Sell your business"), ("opportunities.html#project-meridian", "Live IT services mandate")]),
 ("sell-manufacturing-company.html", "Sell a Manufacturing Company in India | Esya Capital",
  "Sell your manufacturing company or plant to strategic buyers and PE funds. Advisory on valuation, land and plant structuring, and closing.",
  "Sell a Manufacturing Company", "Sell a manufacturing company in India",
  "Sell-side M&amp;A for promoters of engineering, packaging, chemicals, components and other manufacturing businesses.",
  MFG_BODY, MFG_FAQ, "Sell my company / a stake", None, "Sell-side M&A advisory for manufacturing companies", 0.8,
  [("sell-your-business.html", "Sell your business"), ("how-to-sell-a-business-in-india.html", "Guide: selling a business in India")]),
 ("register-as-buyer.html", "Register as a Buyer: Companies for Sale in India | Esya",
  "Acquirers, PE funds and family offices: register your criteria to receive confidential glimpses of companies for sale in India that match.",
  "Register as a Buyer", "Register as a buyer and get matching companies for sale",
  "Tell us what you want to acquire. We send you a no-names glimpse of every matching opportunity, with full details after an NDA.",
  BUYER_REG_BODY, BUYER_REG_FAQ, "Acquire a company", "sell", "Buyer registration for M&A opportunities", 0.8,
  [("buy-a-business.html", "Buy-side acquisition advisory"), ("opportunities.html", "Live opportunities")]),
]

LANDING_PAGES = []
for (lp, lt, ld_, lc, lh, llead, lbody, lfaq, ldef, lopp, lsvc, lpr, lrel) in LANDING:
    lds = [crumbs_ld(lc, lp), faq_schema(lfaq)]
    if lsvc:
        lds.append(service_schema(lsvc, ld_, lp))
    else:
        lds.append({"@context": "https://schema.org", "@type": "Article", "headline": lh.replace("&amp;", "&"),
                    "description": ld_, "datePublished": LASTMOD, "dateModified": LASTMOD,
                    "author": {"@id": DOMAIN + "/#org"}, "publisher": {"@id": DOMAIN + "/#org"},
                    "mainEntityOfPage": DOMAIN + "/" + lp, "image": DOMAIN + "/assets/og-image.jpg", "inLanguage": "en-IN"})
    LANDING_PAGES.append((lp, lt, ld_, landing(lp, lc, lh, llead, lbody, lfaq, ldef, lopp, lrel), lds, lpr))


# ---------------- Referral partners page ----------------
def referral_form():
    prof = "".join(f"<option>{x}</option>" for x in ["Chartered Accountant", "Company Secretary", "Banker", "Wealth manager / MFD", "Lawyer", "Valuer", "Other"])
    kind = "".join(f"<option>{x}</option>" for x in ["Client wants to sell the company / a stake", "Client wants to acquire a company", "Buy or sell an NBFC", "Acquire or sell a listed company", "Client wants to raise capital"])
    band = "".join(f"<option>{e(x)}</option>" for x in REV_BANDS)
    return f"""<div class="card" id="refer">
  <h2 class="mt0" style="font-size:1.35rem">Refer a deal</h2>
  <p>A no-names description is enough. We will not contact your client without your go-ahead.</p>
  <form action="{FORM_ACTION}" method="POST">{form_hidden("Esya website – new referral", "referral-partners.html")}
    <label for="r-name">Your name</label><input id="r-name" name="referrer_name" autocomplete="name" required>
    <label for="r-email">Your email</label><input id="r-email" name="email" type="email" autocomplete="email" required>
    <label for="r-prof">You are a</label><select id="r-prof" name="profession">{prof}</select>
    <label for="r-firm">Firm / organisation</label><input id="r-firm" name="firm" autocomplete="organization">
    <label for="r-kind">The opportunity</label><select id="r-kind" name="opportunity">{kind}</select>
    <label for="r-sector">Client's sector</label><input id="r-sector" name="sector" placeholder="e.g. FMCG, pharma, IT services, NBFC">
    <label for="r-band">Client's revenue / deal size</label><select id="r-band" name="size">{band}</select>
    <label for="r-msg">Brief (no client name needed)</label><textarea id="r-msg" name="message" placeholder="What the client wants and by when"></textarea>
    <button class="btn" type="submit">Send referral</button>
    <p class="note">Or email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </form>
</div>"""

REF_FAQ = [
 ("Will Esya Capital take over my client relationship?", "No. You stay the client's advisor. We bring your client to the right buyers or investors and run the transaction process, and you remain involved throughout."),
 ("Is there a referral fee?", "Where your professional rules and your employer's policies allow it, a referral fee is discussed case by case and agreed in writing before we engage your client. For practising chartered accountants and company secretaries, whose codes restrict sharing in a non-member's fees, we offer no fee; instead your client's tax, accounting, compliance and diligence-support work on the deal stays with you, if the client wishes."),
 ("Will my client's information stay confidential?", "Yes. You can refer on a no-names basis. We contact your client only with your consent and sign an NDA before any confidential information is exchanged."),
 ("What kinds of deals can I refer?", "Promoters looking to sell their company or a stake, acquirers looking for targets, NBFC and listed-company transactions, and businesses raising growth capital."),
]

referral_body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Referral Partners</div>
  <h1>Referral partners: refer an M&amp;A deal to Esya Capital</h1>
  <p class="lead">Chartered accountants, company secretaries, bankers, wealth managers and lawyers often hear first when a client wants to sell, buy or raise capital. Refer the deal to us and stay part of it.</p>
  <div class="cta-row"><a class="btn" href="#refer">Refer a deal</a><a class="btn ghost" href="opportunities.html">Live opportunities</a></div>
</div></section>
<section><div class="wrap contact-grid" style="align-items:start">
  <div class="prose">
    <h2 class="mt0">Who we work with</h2>
    {ul(["Chartered accountants and company secretaries", "Bankers and credit teams", "Wealth managers, family-office advisors and mutual fund distributors", "Lawyers and valuers", "Industry consultants and senior executives"])}
    <h2>What you can refer</h2>
    {ul(['<a href="sell-your-business.html">Promoters planning to sell</a> their company or a stake', '<a href="buy-a-business.html">Acquirers looking for a target</a>', '<a href="nbfc-acquisition.html">NBFC</a> and <a href="listed-company-acquisition.html">listed-company</a> transactions', "Businesses raising growth capital from private equity or family offices"])}
    <h2>How it works</h2>
    <ol>
      <li><b>Share a brief.</b> Use the form or email us. No client name is needed at this stage.</li>
      <li><b>We assess fit.</b> We revert with our view on buyer or investor interest and the likely process.</li>
      <li><b>Introduction, with your consent.</b> We meet your client together with you and sign an NDA.</li>
      <li><b>We run the deal; you stay involved.</b> You are kept informed through to closing.</li>
    </ol>
    <h2>What you get</h2>
    {ul(["Your client relationship stays yours", "A confidential, professionally run process for your client", "Where permitted, a referral fee agreed case by case, in writing, before we engage your client", "For practising CAs and CSs: no fee sharing; the client's tax, accounting, compliance and diligence-support work on the deal stays with you, if the client wishes"])}
    <h2>Frequently asked questions</h2>{faq_html(REF_FAQ)}
  </div>
  <div style="position:sticky;top:90px">{referral_form()}</div>
</div></section>
"""

PAGES = [
 ("index.html", "Esya Capital | M&A & Investment Banking Advisory, India",
  "Esya Capital advises on selling businesses, acquisitions and growth capital in India. See live sell-side mandates and buy-side requirements.", home, [ORG_LD], 1.0),
 ("services.html", "Investment Banking & M&A Advisory Services | Esya Capital",
  "Sell-side and buy-side M&A, private equity fundraising, listed company and NBFC transactions, and CA-led due diligence for Indian businesses.",
  services, [crumbs_ld("Services", "services.html"), faq_ld], 0.9),
 ("opportunities.html", "Live M&A Opportunities: Companies for Sale in India | Esya",
  "Live sell-side mandates and acquisition requirements in India: consumer, IT services, listed companies, NBFCs and pharma. No-names; NDA-based.",
  opps, [crumbs_ld("Live Opportunities", "opportunities.html")], 0.9),
 ("about.html", "About Esya Capital | M&A Advisory Firm in Mumbai, India",
  "Esya Capital is a CA-led M&A and investment banking advisory firm in Mumbai, an affiliate of Arihant Capital Markets Ltd., serving clients across India.",
  about, [crumbs_ld("About", "about.html")], 0.7),
 ("contact.html", "Contact Esya Capital | Discuss an M&A Mandate",
  "Selling a business, acquiring a company or raising capital? Contact Esya Capital, Mumbai, for a confidential M&A discussion.",
  contact, [crumbs_ld("Contact", "contact.html")], 0.7),
 ("legal.html", "Disclaimer & Privacy | Esya Capital",
  "Disclaimer and privacy policy of Esya Capital Private Limited.", legal, [crumbs_ld("Disclaimer & Privacy", "legal.html")], 0.3),
]

PAGES += LANDING_PAGES
PAGES.append(("referral-partners.html", "Referral Partners: Refer an M&A Deal | Esya Capital",
  "CAs, CSs, bankers and wealth managers: refer clients who want to sell, buy or raise capital. You stay involved; terms agreed case by case.",
  referral_body, [crumbs_ld("Referral Partners", "referral-partners.html"), faq_schema(REF_FAQ)], 0.8))
PAGES.append(("insights.html", "M&A Insights India: 1-Minute Reads | Esya Capital",
  "Short, sourced updates on Indian M&A, private equity and deal regulation for promoters, acquirers and investors.", insights_index,
  [crumbs_ld("Insights", "insights.html")], 0.8))
for _it in INSIGHTS:
    _b, _l = insight_page(_it)
    PAGES.append((_it["slug"], _it["seo"], _it["desc"], _b, _l, 0.6))
os.makedirs(OUT, exist_ok=True)
for path, title, desc, body, lds, _ in PAGES:
    open(os.path.join(OUT, path), "w").write(page(path, title, desc, body, lds))
thanks = '''
<section class="page-hero"><div class="wrap">
  <h1>Thank you – we have received your enquiry</h1>
  <p class="lead">Our team will review it and reply by email. Confidential details are exchanged only after an NDA.</p>
  <div class="cta-row"><a class="btn" href="opportunities.html">Live opportunities</a><a class="btn ghost" href="index.html">Home</a></div>
</div></section>'''
open(os.path.join(OUT, "thank-you.html"), "w").write(page("thank-you.html", "Thank you | Esya Capital", "Enquiry received.", thanks, (), robots="noindex"))
open(os.path.join(OUT, "404.html"), "w").write(page("404.html", "Page not found | Esya Capital", "Page not found.", notfound, (), robots="noindex"))

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, *_rest, pr in PAGES:
    loc = DOMAIN + "/" + ("" if path == "index.html" else path)
    sm.append(f"  <url><loc>{loc}</loc><lastmod>{LASTMOD}</lastmod><priority>{pr}</priority></url>")
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({
    "name": "Esya Capital", "short_name": "Esya Capital", "start_url": "/", "display": "standalone",
    "background_color": "#ffffff", "theme_color": "#1F5E33",
    "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
print("built", [p[0] for p in PAGES])
