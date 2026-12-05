import streamlit as st
import time, re
from datetime import datetime

st.set_page_config(page_title="White & Blue Story, Shayari & Vibe Hub", page_icon="💙", layout="wide")
st.markdown("<style>.stApp{background:linear-gradient(135deg,#fff0f6,#ffe3ec,#f8f0fc);}.hub-title{color:#6a1b9a;font-size:2.4rem;font-weight:800;}.ceo-banner{border:2px solid #d63384;border-radius:30px;padding:12px 22px;background:rgba(255,255,255,0.8);color:#5c167d;font-weight:600;margin-bottom:1rem;}.story-card{background:rgba(255,255,255,0.9);border:1.5px solid #e599f7;border-radius:18px;padding:18px;margin-bottom:14px;}.comment-box{background:#fff5f8;border-left:3px solid #d63384;padding:8px 12px;border-radius:8px;margin-top:6px;}</style>", unsafe_allow_html=True)

for k, v in [("users", {}), ("current_user", None), ("last_t", 0.0), ("page", "Home"), ("draft", ""), ("q", ""), ("hist", [])]:
    if k not in st.session_state: st.session_state[k] = v

if "stories" not in st.session_state:
    st.session_state.stories = [
        {"id": 1, "author": "Anzila", "avatar": "🌸", "cat": "Shayari", "title": "Chandni Raat", "text": "Sitaron ki mehfil mein ek khwab sajaya hai,\nDil ke har kone mein bas tera hi naam aaya hai. ✨💙", "likes": 12, "comments": [{"user": "Aarav", "text": "Bahut khoobsurat shayari! 💖"}], "time": "Today"},
        {"id": 2, "author": "HubOfficial", "avatar": "👑", "cat": "Vibe", "title": "Peaceful Evening", "text": "Take a deep breath, sip some warm tea, and let positive thoughts fill your evening. 🌷☕", "likes": 19, "comments": [{"user": "Zoya", "text": "Needed this positive reminder! ✨"}], "time": "Today"}
    ]

BAD = {"hate","stupid","idiot","ugly","trash","worst","dumb","loser","shut up","kill","abuse","fake","spam","scam","bad","boring","nonsense","bakwas","ganda","bekar","pagal"}
def check_bad(t):
    c = t.strip().lower()
    if len(c) < 2: return True, "Too short."
    if any(x in c for x in ["http://","https://","www."]): return True, "No links allowed (anti-spam)."
    if any(re.search(rf"\b{re.escape(w)}\b", c) for w in BAD): return True, "Only kind, positive comments allowed! 🌸"
    return False, ""

c_title, c_dots = st.columns([11, 1])
c_title.markdown("<div class=\"hub-title\">💙 🌸 White & Blue Story, Shayari & Vibe Hub</div>", unsafe_allow_html=True)
with c_dots.popover("⋮"):
    if st.session_state.current_user:
        u = st.session_state.current_user
        st.write(f"Logged in: **{u}**")
        if st.button("🚪 Log Out"): st.session_state.current_user = None; st.rerun()
        if st.button("🗑️ Delete My Profile", type="primary"):
            st.session_state.users.pop(u, None)
            st.session_state.stories = [s for s in st.session_state.stories if s["author"] != u]
            st.session_state.current_user = None; st.rerun()
    else:
        st.info("Guest Mode")

st.markdown("<div class=\"ceo-banner\">👑 CEO Message: Welcome to our official Story, Shayari & Vibe Hub! Be kind and have fun 🌸</div>", unsafe_allow_html=True)
with st.expander("📲 Install This App on Your Phone or PC (Free)"):
    st.write("Tap **⋮** in Chrome → **Add to Home screen** or **Install app**.")

b1, b2, b3 = st.columns(3)
if b1.button("🏠 Home (Read & Scroll)", use_container_width=True): st.session_state.page = "Home"
if b2.button("👤 Create Profile & Publish", use_container_width=True): st.session_state.page = "Profile"
if b3.button("🎧 Audio Vibe Mode", use_container_width=True): st.session_state.page = "Audio"
st.divider()

if st.session_state.page == "Home":
    with st.form("sf"):
        s1, s2, s3 = st.columns([6, 1.5, 1.2])
        sin = s1.text_input("Search", value=st.session_state.q, placeholder="Search stories, shayari, or author...", label_visibility="collapsed")
        if s2.form_submit_button("🔍 Search", use_container_width=True):
            st.session_state.q = sin.strip()
            if sin.strip() and sin.strip() not in st.session_state.hist: st.session_state.hist.insert(0, sin.strip())
            st.rerun()
        if s3.form_submit_button("✖ Clear", use_container_width=True): st.session_state.q = ""; st.rerun()
    if st.session_state.hist:
        st.caption("🕒 Search History:")
        hc = st.columns(len(st.session_state.hist[:6]) + 1)
        for i, term in enumerate(st.session_state.hist[:6]):
            if hc[i].button(f"🔎 {term}", key=f"h{i}"): st.session_state.q = term; st.rerun()
        if hc[-1].button("🗑️ Clear"): st.session_state.hist = []; st.rerun()
    cat = st.selectbox("Filter by Category", ["All", "Story", "Shayari", "Vibe"])
    items = st.session_state.stories
    if cat != "All": items = [s for s in items if s["cat"] == cat]
    if st.session_state.q:
        q = st.session_state.q.lower()
        items = [s for s in items if q in s["title"].lower() or q in s["text"].lower() or q in s["author"].lower()]
    for s in items:
        st.markdown(f"<div class=\"story-card\"><b>{s[\"avatar\"]} {s[\"author\"]} — <i>{s[\"title\"]}</i></b> ({s[\"cat\"]})<br><br>{s[\"text\"]}</div>", unsafe_allow_html=True)
        if st.button(f"❤️ Like ({s[\"likes\"]})", key=f"l{s[\"id\"]}"): s["likes"] += 1; st.rerun()
        for c in s["comments"]: st.markdown(f"<div class=\"comment-box\"><b>{c[\"user\"]}:</b> {c[\"text\"]}</div>", unsafe_allow_html=True)
        with st.form(f"cf{s[\"id\"]}", clear_on_submit=True):
            c1, c2 = st.columns([4, 1])
            cin = c1.text_input("Comment", placeholder="Write a kind comment...", label_visibility="collapsed")
            if c2.form_submit_button("Post 💬"):
                bad, msg = check_bad(cin)
                if bad: st.warning(msg)
                else: s["comments"].append({"user": st.session_state.current_user or "Guest 🌸", "text": cin.strip()}); st.rerun()

elif st.session_state.page == "Profile":
    if not st.session_state.current_user:
        with st.form("pf"):
            un = st.text_input("Username *")
            em = st.text_input("Email *")
            av = st.selectbox("Icon", ["🌸", "💙", "👑", "✨", "��"])
            chk = st.checkbox("I promise to be kind & spam-free 🌸")
            if st.form_submit_button("Create Profile ✨"):
                if un.strip() and "@" in em and chk:
                    st.session_state.users[un.strip()] = {"email": em.strip(), "avatar": av}
                    st.session_state.current_user = un.strip(); st.rerun()
                else: st.error("Fill Username, valid Email, and check the box.")
    else:
        u = st.session_state.current_user
        st.subheader(f"✍️ Publish ({st.session_state.users[u][\"avatar\"]} {u})")
        ems = ["💙","🌸","👑","✨","❤️","🌙","🦋","🌷"]
        ec = st.columns(len(ems))
        for i, e in enumerate(ems):
            if ec[i].button(e, key=f"e{i}"): st.session_state.draft += e
        cat = st.selectbox("Category", ["Story", "Shayari", "Vibe"])
        ttl = st.text_input("Title")
        txt = st.text_area("Write here", value=st.session_state.draft)
        st.session_state.draft = txt
        if st.button("🚀 Publish"):
            bad, msg = check_bad(ttl + " " + txt)
            if not ttl.strip() or not txt.strip(): st.error("Enter title and text.")
            elif bad: st.error(msg)
            else:
                st.session_state.stories.insert(0, {"id": len(st.session_state.stories)+1, "author": u, "avatar": st.session_state.users[u]["avatar"], "cat": cat, "title": ttl.strip(), "text": txt.strip(), "likes": 0, "comments": [], "time": "Now"})
                st.session_state.draft = ""; st.session_state.page = "Home"; st.rerun()

elif st.session_state.page == "Audio":
    st.subheader("🎧 Audio Vibe Mode")
    st.audio("https://soundhelix.com")
    for s in st.session_state.stories: st.info(f"**{s[\"title\"]}** by {s[\"author\"]}:\n\n{s[\"text\"]}")
