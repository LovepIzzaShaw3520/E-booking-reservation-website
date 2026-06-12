
import streamlit as st
from datetime import date, timedelta
from math import sqrt

st.set_page_config(page_title="Trip Deck | AI Travel Concierge", page_icon="🌍", layout="wide")

HERO = {
    "Business Travel": {
        "image": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=2400&q=90",
        "title": "Travel with clarity, arrive with confidence.",
        "sub": "An AI travel concierge for hotels, dining, attractions and transport — organized into one bookable journey.",
    },
    "Leisure Escape": {
        "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=2400&q=90",
        "title": "Let beauty flow through your fingertips.",
        "sub": "For travelers who want fewer lists, better choices and a smoother route from arrival to departure.",
    },
    "Family Journey": {
        "image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=2400&q=90",
        "title": "Less friction. More time together.",
        "sub": "Comfortable stays, convenient routes and family-friendly experiences in one planning flow.",
    },
}

CITIES = {
    "Xiamen": ["Zhongshan Road", "Gulangyu Ferry", "Huandao Road", "Xiamen University"],
    "Shanghai": ["The Bund", "Lujiazui", "People's Square", "Xintiandi"],
    "Guangzhou": ["Zhujiang New Town", "Canton Tower", "Tianhe", "Beijing Road"],
    "Tokyo": ["Shinjuku", "Ginza", "Asakusa", "Shibuya"],
}

CATALOG = {
    "Hotels": [
        dict(name="Harbor View Executive Hotel", location="Zhongshan Road · 8 min to ferry", price=128, score=9.3, level="Premium", x=48, y=52,
             image="https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=85",
             tags=["Breakfast", "Quiet room", "Invoice ready", "Great location"],
             summary="A stable business-friendly hotel near the core area, suitable for efficient stays and first-time visitors.",
             details="Deluxe King · 32㎡ · City view · Workspace · Walk-in shower · Flexible cancellation."),
        dict(name="Seaside Family Resort", location="Huandao Road · near coastal park", price=168, score=9.1, level="Family Choice", x=38, y=62,
             image="https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1200&q=85",
             tags=["Family room", "Sea view", "Parking", "Kids friendly"],
             summary="A relaxed resort-style stay with larger room layout and easier movement for families.",
             details="Family Twin · 42㎡ · Balcony · Breakfast included · Parking available."),
        dict(name="Urban Select Boutique Stay", location="City center · walking distance to dining", price=96, score=8.8, level="Best Value", x=55, y=45,
             image="https://images.unsplash.com/photo-1590490360182-c33d57733427?auto=format&fit=crop&w=1200&q=85",
             tags=["Value", "Walkable", "Clean", "Local food"],
             summary="A compact but well-located stay for travelers who care about budget and convenience.",
             details="Superior Queen · 26㎡ · Smart TV · Near metro · Limited room size."),
    ],
    "Restaurants": [
        dict(name="Old Harbor Seafood House", location="Near ferry terminal", price=42, score=9.2, level="Local Taste", x=58, y=48,
             image="https://images.unsplash.com/photo-1559339352-11d035aa65de?auto=format&fit=crop&w=1200&q=85",
             tags=["Seafood", "Local", "Group friendly", "Reservation"],
             summary="A classic local restaurant for seafood and relaxed group dining after sightseeing.",
             details="Best for dinner · Average $45–70 / person · Reservation recommended."),
        dict(name="Garden Terrace Bistro", location="Quiet lane near city park", price=35, score=8.9, level="Relaxed", x=63, y=41,
             image="https://images.unsplash.com/photo-1544148103-0773bf10d330?auto=format&fit=crop&w=1200&q=85",
             tags=["Brunch", "Couple", "Quiet", "Coffee"],
             summary="A slower-paced dining option for couples, solo travelers and light business meals.",
             details="Best for brunch · Terrace seating · Good coffee · $20–45 / person."),
    ],
    "Attractions": [
        dict(name="Coastal Culture Walk", location="Old town to harbor route", price=0, score=9.0, level="Signature Route", x=68, y=34,
             image="https://images.unsplash.com/photo-1500534314209-a25ddb2bd429?auto=format&fit=crop&w=1200&q=85",
             tags=["Walkable", "Culture", "Photo spots", "Low cost"],
             summary="A gentle route connecting historical streets, local shops and coastal views.",
             details="Suggested duration: 2.5 hours · Best time: late afternoon · Low walking difficulty."),
        dict(name="Island Ferry Experience", location="Harbor terminal", price=18, score=9.4, level="Must See", x=72, y=56,
             image="https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=1200&q=85",
             tags=["Scenic", "Family", "Classic", "Half-day"],
             summary="A scenic ferry-based experience that works well for family and leisure travelers.",
             details="Suggested duration: half day · Ferry ticket required · Avoid peak hours."),
    ],
    "Transport": [
        dict(name="Airport Private Transfer", location="Airport to selected hotel", price=32, score=9.1, level="Comfort", x=30, y=72,
             image="https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=1200&q=85",
             tags=["Door to door", "Family friendly", "Luggage", "Low friction"],
             summary="A comfortable arrival option for families, senior travelers or late flights.",
             details="Estimated 35–55 min · Driver waiting · Good for luggage-heavy trips."),
        dict(name="Metro + Short Taxi Combo", location="Station to hotel area", price=8, score=8.7, level="Budget", x=42, y=70,
             image="https://images.unsplash.com/photo-1519003722824-194d4455a60c?auto=format&fit=crop&w=1200&q=85",
             tags=["Budget", "Metro", "Efficient", "Light luggage"],
             summary="A value-oriented arrival plan if the guest travels light and arrives during the day.",
             details="Estimated 45–65 min · Lower cost · Not ideal for heavy luggage."),
    ],
}

FILTERS = {
    "Hotels": ["Great location", "Breakfast", "Quiet room", "Invoice ready", "Family room", "Value"],
    "Restaurants": ["Seafood", "Local", "Quiet", "Group friendly", "Coffee"],
    "Attractions": ["Walkable", "Culture", "Scenic", "Family", "Low cost"],
    "Transport": ["Door to door", "Budget", "Metro", "Luggage", "Low friction"],
}

def init():
    st.session_state.setdefault("module", "Hotels")
    st.session_state.setdefault("selected", {})
    st.session_state.setdefault("city", "Xiamen")
    st.session_state.setdefault("area", "Zhongshan Road")
    st.session_state.setdefault("style", "Business Travel")
    st.session_state.setdefault("budget", 180)

def dist(hotel, item):
    if not hotel or not item:
        return "Select a hotel first"
    km = max(0.6, sqrt((hotel["x"]-item["x"])**2 + (hotel["y"]-item["y"])**2) / 8)
    return f"{km:.1f} km from hotel · approx. {round(km*5+5)} min by car"

def css():
    st.markdown("""
<style>
:root{--ink:#111827;--muted:#667085;--gold:#9a7337;--line:rgba(17,24,39,.08)}
html,body,[data-testid="stAppViewContainer"]{background:radial-gradient(circle at 10% 0%,rgba(232,212,178,.25),transparent 30%),radial-gradient(circle at 95% 6%,rgba(198,211,223,.45),transparent 32%),linear-gradient(180deg,#f8f5ef 0%,#f2f3f4 100%)!important}
[data-testid="stHeader"]{background:rgba(248,245,239,.78);backdrop-filter:blur(18px)}
.block-container{max-width:1500px;padding-top:1.2rem;padding-bottom:3rem}
.hero{min-height:660px;border-radius:36px;overflow:hidden;background-image:linear-gradient(90deg,rgba(7,10,15,.68),rgba(7,10,15,.38) 45%,rgba(7,10,15,.18)),linear-gradient(180deg,rgba(7,10,15,.18),rgba(7,10,15,.64)),var(--hero);background-size:cover;background-position:center;box-shadow:0 34px 90px rgba(17,24,39,.18);padding:44px;color:#fff;display:flex;flex-direction:column;justify-content:space-between}
.brand{letter-spacing:.20em;font-weight:900;font-size:12px;opacity:.82}
.hero h1{max-width:820px;font-size:clamp(48px,7vw,108px);line-height:.96;letter-spacing:-.07em;font-weight:780;margin:110px 0 0;text-shadow:0 18px 48px rgba(0,0,0,.28)}
.hero p{max-width:760px;font-size:19px;line-height:1.85;opacity:.90;margin-top:24px}
.hero a{display:inline-flex;align-items:center;min-height:50px;padding:0 24px;border-radius:999px;text-decoration:none!important;font-weight:900;margin-right:12px}
.primary{background:#fff;color:#111827!important}.ghost{background:rgba(255,255,255,.10);color:#fff!important;border:1px solid rgba(255,255,255,.28);backdrop-filter:blur(12px)}
.search{margin-top:-56px;position:relative;z-index:5;background:rgba(255,255,255,.96);border-radius:28px;box-shadow:0 28px 80px rgba(17,24,39,.14);padding:20px}
.kicker{display:inline-flex;padding:7px 10px;border-radius:999px;background:rgba(154,115,55,.10);color:var(--gold);font-size:12px;font-weight:900;letter-spacing:.12em;text-transform:uppercase}
.panel{border-radius:28px;background:rgba(255,255,255,.90);border:1px solid var(--line);box-shadow:0 22px 70px rgba(17,24,39,.07);backdrop-filter:blur(18px)}
.filter{position:sticky;top:86px;padding:18px}.side{position:sticky;top:86px;padding:20px}
.map{height:220px;border-radius:22px;position:relative;overflow:hidden;background:radial-gradient(circle at 28% 25%,rgba(59,130,246,.16),transparent 24%),radial-gradient(circle at 76% 70%,rgba(154,115,55,.17),transparent 28%),linear-gradient(135deg,#eef4f8,#f8f4ed);border:1px solid var(--line)}
.pin{position:absolute;transform:translate(-50%,-50%);padding:7px 10px;border-radius:999px;color:#fff;font-size:12px;font-weight:900;z-index:3}.pin.hotel{background:#111827}.pin.active{background:var(--gold)}
.product{position:relative;display:grid;grid-template-columns:260px minmax(0,1fr) 180px;gap:18px;padding:16px;border-radius:28px;background:rgba(255,255,255,.94);border:1px solid var(--line);box-shadow:0 20px 58px rgba(17,24,39,.055);transition:.24s ease;margin-bottom:16px}
.product:hover{transform:translateY(-3px);border-color:rgba(154,115,55,.30);box-shadow:0 30px 88px rgba(17,24,39,.12)}
.img{position:relative;height:210px;overflow:hidden;border-radius:22px;background-size:cover;background-position:center}.level{position:absolute;left:12px;bottom:12px;padding:7px 10px;border-radius:999px;background:rgba(17,24,39,.78);color:#fff;font-size:12px;font-weight:900}
.product h3{margin:10px 0 8px;font-size:27px;line-height:1.22;letter-spacing:-.035em;color:#111827}.loc{color:#2563eb;font-weight:850;margin-bottom:10px}.summary{color:#667085;line-height:1.68;margin:10px 0 0}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:13px}.tags span{padding:7px 10px;border-radius:999px;color:#73572f;background:rgba(154,115,55,.10);font-size:12px;font-weight:850}.distance{display:inline-flex;padding:10px 12px;border-radius:16px;background:#111827;color:#fff;font-size:13px;font-weight:850;margin-top:12px}
.score{text-align:right}.score b{display:inline-grid;place-items:center;width:48px;height:48px;border-radius:15px;background:#111827;color:white;font-size:19px}.score span,.price small,.price span{color:#667085;display:block}.price{text-align:right}.price strong{display:block;font-size:34px;color:#111827;letter-spacing:-.04em}
.hover{opacity:0;pointer-events:none;position:absolute;right:180px;top:14px;width:310px;z-index:9;transform:translateY(8px);transition:.22s ease;padding:16px;border-radius:22px;background:rgba(17,24,39,.92);color:#fff;box-shadow:0 24px 70px rgba(0,0,0,.25)}.product:hover .hover{opacity:1;transform:translateY(0)}.hover p{margin:0;color:rgba(255,255,255,.78);line-height:1.6;font-size:13px}
.plan{padding:12px 14px;border-radius:16px;background:rgba(250,248,244,.92);border:1px solid rgba(154,115,55,.11);margin-top:10px}.plan span{display:block;color:var(--gold);font-size:12px}.plan b{display:block;color:#111827;margin-top:4px;line-height:1.35}
.total{margin-top:14px;padding:18px;border-radius:20px;background:linear-gradient(145deg,#111827,#2d2418);color:white}.total span{display:block;opacity:.70}.total strong{display:block;font-size:38px;letter-spacing:-.04em}
.footer{margin-top:28px;padding:30px;border-radius:30px;background:#111827;color:white;display:grid;grid-template-columns:1fr auto;gap:20px;align-items:center}.footer h2{margin:0;font-size:34px;letter-spacing:-.045em}.footer p{margin:8px 0 0;color:rgba(255,255,255,.76)}
@media(max-width:1200px){.product{grid-template-columns:220px minmax(0,1fr)}.sidecol{grid-column:1/-1}.hover{display:none}}
@media(max-width:900px){.hero{min-height:560px;padding:28px}.product{grid-template-columns:1fr}.img{height:240px}.footer{grid-template-columns:1fr}}
</style>
""", unsafe_allow_html=True)

def hero():
    h = HERO[st.session_state.style]
    st.markdown(f"""
<div class="hero" style='--hero:url("{h["image"]}")'>
  <div><div class="brand">TRIP DECK · AI TRAVEL CONCIERGE</div>
  <h1>{h["title"]}</h1><p>{h["sub"]}</p>
  <a class="primary" href="#search">Start Planning</a><a class="ghost" href="#results">Explore Options</a></div>
</div>
""", unsafe_allow_html=True)

def search():
    st.markdown('<div id="search" class="search">', unsafe_allow_html=True)
    c1,c2,c3,c4,c5 = st.columns([1.1,1.1,1.2,1.1,.9])
    with c1:
        st.caption("DESTINATION")
        city = st.selectbox("City", list(CITIES.keys()), index=list(CITIES.keys()).index(st.session_state.city), label_visibility="collapsed")
        st.session_state.city = city
        if st.session_state.area not in CITIES[city]:
            st.session_state.area = CITIES[city][0]
    with c2:
        st.caption("AREA")
        st.session_state.area = st.selectbox("Area", CITIES[st.session_state.city], index=CITIES[st.session_state.city].index(st.session_state.area), label_visibility="collapsed")
    with c3:
        st.caption("DATES")
        st.date_input("Dates", value=(date.today()+timedelta(days=10), date.today()+timedelta(days=12)), label_visibility="collapsed")
    with c4:
        st.caption("TRAVEL STYLE")
        st.session_state.style = st.selectbox("Style", list(HERO.keys()), index=list(HERO.keys()).index(st.session_state.style), label_visibility="collapsed")
    with c5:
        st.caption("BUDGET")
        st.session_state.budget = st.slider("Budget", 60, 360, st.session_state.budget, 10, label_visibility="collapsed")
    st.markdown("</div>", unsafe_allow_html=True)

def filters(module):
    st.markdown('<div class="panel filter">', unsafe_allow_html=True)
    st.markdown(f'<div class="map"><div class="pin hotel" style="left:42%;top:55%">Hotel</div><div class="pin active" style="left:62%;top:38%">{st.session_state.area}</div></div>', unsafe_allow_html=True)
    st.markdown("#### Refine search")
    for m in CATALOG:
        if st.button(m, key=f"m_{m}", use_container_width=True):
            st.session_state.module = m
            st.rerun()
    st.markdown('<br><span class="kicker">Details</span>', unsafe_allow_html=True)
    chosen = []
    for tag in FILTERS[module]:
        if st.checkbox(tag, key=f"f_{module}_{tag}"):
            chosen.append(tag)
    st.markdown("</div>", unsafe_allow_html=True)
    return chosen

def product(item, module):
    hotel = st.session_state.selected.get("Hotels")
    d = f'<div class="distance">{dist(hotel,item)}</div>' if module != "Hotels" else ""
    st.markdown(f"""
<div class="product">
  <div class="img" style='background-image:url("{item["image"]}")'><div class="level">{item["level"]}</div></div>
  <div>
    <span class="kicker">{module}</span><h3>{item["name"]}</h3><div class="loc">{item["location"]}</div>{d}
    <p class="summary">{item["summary"]}</p>
    <div class="tags">{''.join([f'<span>{t}</span>' for t in item["tags"]])}</div>
  </div>
  <div class="sidecol">
    <div class="score"><b>{item["score"]}</b><span>Quality score</span></div>
    <div class="price"><small>from</small><strong>${item["price"]}</strong><span>reference price</span></div>
  </div>
  <div class="hover"><h4>Concierge details</h4><p>{item["details"]}</p><br><p><b>AI reason:</b> matched to {st.session_state.style.lower()} needs around location, comfort and route efficiency.</p></div>
</div>
""", unsafe_allow_html=True)
    label = "Selected" if st.session_state.selected.get(module, {}).get("name") == item["name"] else "Select this option"
    if st.button(label, key=f"s_{module}_{item['name']}", use_container_width=True):
        st.session_state.selected[module] = item
        st.rerun()

def results(module, chosen):
    st.markdown('<div id="results"></div>', unsafe_allow_html=True)
    items = CATALOG[module]
    if chosen:
        items = [i for i in items if any(t in i["tags"] or t in i["summary"] or t in i["details"] for t in chosen)]
    st.markdown(f'<span class="kicker">{module}</span>', unsafe_allow_html=True)
    st.markdown(f"## {st.session_state.city} {st.session_state.area}: {len(items)} curated options")
    st.caption("A wider booking page for international users: filters, route-aware details and hover insights.")
    for it in items:
        product(it, module)

def concierge():
    selected = st.session_state.selected
    total = sum(i["price"] for i in selected.values())
    st.markdown('<div class="panel side">', unsafe_allow_html=True)
    st.markdown('<span class="kicker">AI Concierge</span>', unsafe_allow_html=True)
    st.markdown("### Your Trip Deck")
    st.caption("Selected products are combined into one travel plan.")
    for m in CATALOG:
        name = selected.get(m, {}).get("name", "Not selected yet")
        st.markdown(f'<div class="plan"><span>{m}</span><b>{name}</b></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="total"><span>Estimated total</span><strong>${total}</strong></div>', unsafe_allow_html=True)
    st.button("Continue Booking", type="primary", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

init()
css()
hero()
search()
st.write("")
left, center, right = st.columns([.25,.53,.22], gap="large")
with left:
    chosen_filters = filters(st.session_state.module)
with center:
    results(st.session_state.module, chosen_filters)
with right:
    concierge()
st.markdown('<div class="footer"><div><h2>Ready to make this a real booking engine?</h2><p>This prototype can later connect to hotel inventory, payment, maps, flight/train APIs and CRM workflow.</p></div><div><span class="primary" style="padding:14px 22px;border-radius:999px;font-weight:900;">Shareable Web Prototype</span></div></div>', unsafe_allow_html=True)
