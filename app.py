import streamlit as st
import re
from urllib.parse import urlparse

st.set_page_config(page_title="SentinelGuard - Fraud URL Detector", page_icon="🛡️")
st.title("🛡️ SentinelGuard")
st.subheader("Fake / Phishing URL na hidiyiri!")

url = st.text_input("URL hakki (Example: http://free-iphone-win.xyz/login)", placeholder="https://example.com")

def check_url(url):
    score = 0
    reasons = []
    if not url.startswith("http"):
        url = "http://" + url
    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    # 1. HTTPS check
    if not url.startswith("https://"):
        score += 30
        reasons.append("❌ HTTPS illa - Secure alla")
    else:
        reasons.append("✅ HTTPS ide - Secure")

    # 2. IP address check
    if re.match(r"^\d+\.\d+\.\d+\.\d+", domain):
        score += 30
        reasons.append("❌ Domain bagge IP address ide - Fraud sign")

    # 3. Suspicious keywords
    suspicious = ["free", "win", "lottery", "offer", "click", "verify", "login-free", "gift", "prize"]
    for word in suspicious:
        if word in url.lower():
            score += 15
            reasons.append(f"❌ Suspicious word sikkide: '{word}'")
            break

    # 4. URL Shortener
    shorteners = ["bit.ly", "tinyurl", "goo.gl", "t.co", "shorturl"]
    if any(s in domain for s in shorteners):
        score += 20
        reasons.append("❌ URL Shortener - Hide madidare")

    # 5. Too long / Many dots
    if len(url) > 75:
        score += 10
        reasons.append("❌ URL tumba udda ide")
    if url.count(".") > 4:
        score += 10
        reasons.append("❌ Tumba dots ide - Fake subdomain irbahudu")

    # 6. @ symbol
    if "@" in url:
        score += 20
        reasons.append("❌ '@' ide - Redirect madbahudu")

    return min(score, 100), reasons

if st.button("🔍 CHECK NOW"):
    if url:
        risk, reasons = check_url(url)
        st.markdown("---")
        st.write("### Result:")
        if risk < 30:
            st.success(f"✅ SAFE - Risk Score: {risk}/100")
            st.write("Ee link safe anisutthe.")
        elif risk < 60:
            st.warning(f"⚠️ SUSPICIOUS - Risk Score: {risk}/100")
            st.write("Jagratha! Click madoke munche yochane madi.")
        else:
            st.error(f"🚨 FRAUD / PHISHING - Risk Score: {risk}/100")
            st.write("Ee link na click MADBEDI!")

        st.progress(risk)
        st.write("### Yake ee result?")
        for r in reasons:
            st.write(r)
    else:
        st.warning("Dayavittu URL hakki!")

st.markdown("---")
st.caption("Made by Sinchana Ravikumar | SentinelGuard Minor Project")