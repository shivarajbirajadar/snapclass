import streamlit as st

def header_home():
    
    logo_url = "https://cdn-icons-png.flaticon.com/512/2436/2436874.png"

    st.markdown(f"""

<div style="display:flex; flex-direction:column;align-items:center;justify-content:center;margin-bottom:30px; margin-top:30px;">
                <img src='{logo_url}' style='height:100px;'/>
                <h1 style='text-align:center; color:#E0E3FF'>SNAP<br/>CLASS</h1>
""",unsafe_allow_html=True)