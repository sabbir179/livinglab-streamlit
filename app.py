import os
import streamlit as st

st.set_page_config(page_title="livingLab", page_icon="✅", layout="wide")

# st.markdown(
#     """
#     <style>
#       .fixed-logo {
#         position: fixed;
#         top: 20px;
#         right: 20px;
#         z-index: 1000;
#       }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

st.markdown(
    """
    <style>
      .hero { padding: 20px 10px 10px 10px; }
      .hero h1 { font-size: 3rem; margin-bottom: 0.2rem; }
      .hero p { font-size: 1.15rem; opacity: 0.85; }
      .card { border: 1px solid rgba(49, 51, 63, 0.2); border-radius: 16px; padding: 18px; height: 100%; }
      .footer { opacity: 0.7; font-size: 0.9rem; margin-top: 30px; }
    </style>
    """,
    unsafe_allow_html=True
)

left, right = st.columns([6, 1])

with left:
    st.markdown('<div class="hero">', unsafe_allow_html=True)
    st.markdown("# Welcome to livingLab")
    #st.markdown("We help you do **X** faster, smarter, and cheaper.")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    logo_path = "logo.png"
    if os.path.exists(logo_path):
        st.image(logo_path, use_container_width=True)
    else:
        st.caption("Put your logo file in this folder named `logo.png`")



st.markdown("---")


st.markdown("## 🎯 Get Started")
#st.page_link("pages/1_Chatbot.py", label="Open Chatbot", icon="💬")

if st.button("💬 Open Chatbot", type="primary"):
    st.switch_page("pages/1_Chatbot.py")


#st.write("Click below to request access or contact us.")

# cta1, cta2 = st.columns([1, 1])
# with cta1:
#     st.button("Request Demo", type="primary")
# with cta2:
#     st.button("Contact Sales")

st.markdown('<div class="footer">© 2026 circular bioeconomy alliance. All rights reserved.</div>', unsafe_allow_html=True)
