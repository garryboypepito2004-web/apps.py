import streamlit as st
import smtplib
import pandas as pd
import uuid
from datetime import datetime
from email.message import EmailMessage

# ═════════════════ CONFIGURATION ═════════════════
SENDER_EMAIL = "garryboypepito71@gmail.com"
SENDER_PASSWORD = "fhyv cimp gync wjmj"
RECEIVER_EMAILS = [
    "garryboypepito2004@gmail.com", 
    "ailyn_peps0678@yahoo.com"
] 
# ═════════════════════════════════════════════════

# Set to centered for the "normal fit" look
st.set_page_config(page_title="AILYN CONSTRUCTION PRO", layout="centered")

# --- RELIABLE NIGHT STYLING (No external image links) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap');
    
    /* Deep Night Gradient Background */
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e1b4b 100%);
        background-attachment: fixed;
    }

    /* Long Vertical Container */
    [data-testid="stVerticalBlock"] > div > [data-testid="stVerticalBlock"] {
        background: rgba(30, 41, 59, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        min-height: 900px; /* Makes the box longer */
    }

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; color: #f1f5f9 !important; }
    
    /* Header Bar */
    .pro-header {
        background: linear-gradient(90deg, #1e3a8a, #4338ca);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .logo-text { font-size: 30px; font-weight: 900; letter-spacing: 2px; color: #fff; }
    
    /* Stats Row */
    .stat-box {
        display: flex;
        justify-content: space-around;
        background: rgba(0, 0, 0, 0.3);
        padding: 15px;
        border-radius: 10px;
        margin-top: 15px;
        font-weight: bold;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* Standard Buttons */
    .stButton>button {
        background: rgba(255, 255, 255, 0.08) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 10px;
        height: 3.5em;
        font-weight: 600;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background: #3b82f6 !important;
        border-color: #3b82f6 !important;
        transform: translateY(-2px);
    }

    /* Inputs */
    input {
        background: rgba(15, 23, 42, 0.9) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: white !important;
    }
    label { color: #94a3b8 !important; font-weight: bold; }

    /* Tables */
    .stTable { background: rgba(0, 0, 0, 0.2); border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'records' not in st.session_state: st.session_state.records = []
if 'budget_money' not in st.session_state: st.session_state.budget_money = 0.0
if 'leftover_money' not in st.session_state: st.session_state.leftover_money = 0.0
if 'mode' not in st.session_state: st.session_state.mode = "entry"

now = datetime.now()
total_funds = st.session_state.budget_money + st.session_state.leftover_money
mat_total = sum(r['Total'] for r in st.session_state.records)
final_balance = total_funds - mat_total

# --- EMAIL ENGINE ---
def send_email_report():
    msg = EmailMessage()
    msg["Subject"] = f"CONSTRUCTION LOG: {now.strftime('%b %d, %Y')}"
    msg["From"] = f"AILYN PRO <{SENDER_EMAIL}>"
    msg["To"] = ", ".join(RECEIVER_EMAILS)

    rows = "".join([f"<tr><td style='padding:10px; border-bottom:1px solid #ddd;'>{r['Qty']}</td><td style='padding:10px; border-bottom:1px solid #ddd;'><b>{r['Description']}</b></td><td align='right' style='padding:10px; border-bottom:1px solid #ddd;'>{r['Total']:,.2f}</td></tr>" for r in st.session_state.records])

    html = f"""
    <div style="font-family: sans-serif; max-width: 500px; margin: auto; border: 1px solid #eee; padding: 20px; color: #333;">
        <h2 style="color: #1e3a8a; text-align: center;">AILYN CONSTRUCTION</h2>
        <table width="100%" style="border-collapse: collapse;">{rows}</table>
        <div style="background: #f1f5f9; padding: 15px; margin-top: 20px; text-align: right;">
            <b>BALANCE: PHP {final_balance:,.2f}</b>
        </div>
    </div>"""
    msg.add_alternative(html, subtype='html')
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
            smtp.send_message(msg)
        st.success("✅ REPORT SENT")
    except Exception as e: st.error(f"❌ ERROR: {e}")

# --- UI CONTENT ---
st.markdown(f"""
    <div class="pro-header">
        <div class="logo-text">AILYN CONSTRUCTION</div>
        <div class="stat-box">
            <div style="color: #fbbf24;">FUNDS: {total_funds:,.2f}</div>
            <div style="color: #60a5fa;">BALANCE: {final_balance:,.2f}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Grid for Menu
c1, c2 = st.columns(2)
with c1:
    if st.button("📊 SET FUNDS"): st.session_state.mode = "funds"
    if st.button("🔄 RESET SYSTEM"):
        st.session_state.records = []; st.session_state.budget_money = 0.0
        st.session_state.leftover_money = 0.0; st.rerun()
with c2:
    if st.button("➕ LOG MATERIAL"): st.session_state.mode = "entry"
    if st.button("✉️ SEND REPORT"): send_email_report()

if st.button("⬅️ DELETE LAST ENTRY"):
    if st.session_state.records: st.session_state.records.pop(); st.rerun()

st.write("---")

if st.session_state.mode == "funds":
    st.subheader("💰 FUND ALLOCATION")
    new_budget = st.number_input("MAIN BUDGET", value=st.session_state.budget_money)
    new_leftover = st.number_input("PREVIOUS LEFTOVER", value=st.session_state.leftover_money)
    if st.button("SAVE & PROCEED"):
        st.session_state.budget_money = new_budget
        st.session_state.leftover_money = new_leftover
        st.session_state.mode = "entry"
        st.rerun()
else:
    st.subheader("📝 ENTRY LOG")
    with st.form("entry_form", clear_on_submit=True):
        item = st.text_input("ITEM NAME").upper()
        col_q, col_p = st.columns(2)
        with col_q: q = st.number_input("QTY", min_value=1, value=1)
        with col_p: price = st.number_input("UNIT PRICE", min_value=0.0)
        
        if st.form_submit_button("PROCESS"):
            if item:
                st.session_state.records.append({"Description": item, "Qty": q, "Total": q * price})
                st.rerun()

if st.session_state.records:
    st.write("### 📜 LOG HISTORY")
    st.table(pd.DataFrame(st.session_state.records))