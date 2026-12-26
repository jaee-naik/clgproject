import streamlit as st
import database
import os
import utils

st.set_page_config(
    page_title="AI Grievance System",
    page_icon="🏙️", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

utils.render_sidebar()


# Initialize database and models on startup
with st.spinner("Initializing System..."):
    try:
        database.setup_database()
        os.makedirs('uploads', exist_ok=True)

        # Automatically escalate overdue complaints
        database.escalate_black_zone_complaints(days_threshold=3)

    except Exception as e:
        st.error(f"System initialization error: {e}")


# Initialize session state for user
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_info" not in st.session_state:
    st.session_state.user_info = None

# If user is logged in, show a welcome and prompt to use sidebar
if st.session_state.logged_in:
    st.title(f"Welcome to AI Grievance System, {st.session_state.user_info.get('name', st.session_state.user_info.get('ward_name', 'User'))}!")
    st.success(f"You are logged in as {st.session_state.user_info['role']}.")
    st.write("Please use the sidebar to navigate to your dashboard.")
    if st.button("Log Out"):
        st.session_state.logged_in = False
        st.session_state.user_info = None
        st.rerun()
else:
    st.markdown("""
    <div style="display:flex; justify-content:space-between; align-items:center; margin: 0.2rem 0 1.8rem;">
      <div style="max-width:760px;">
        <div style="display:inline-flex; align-items:center; gap:8px; background:#edf3ff; color:#3157d5;
                    border:1px solid #dce7ff; border-radius:999px; padding:7px 12px; font-size:0.82rem; font-weight:700;">
          <span style="width:8px;height:8px;border-radius:50%;background:#16866f;"></span>
          AI-powered civic governance
        </div>
        <h1 style="margin:18px 0 12px;">Better reporting.<br><span style="color:#3157d5;">Faster resolutions.</span></h1>
        <p style="max-width:690px; font-size:1.08rem; line-height:1.75; margin:0;">
          Submit civic issues with image and location proof. Our system verifies evidence,
          identifies the concern, and routes it to the right authority.
        </p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("""
        <div style="height:118px; background:#fff; border:1px solid #e6edf5; border-radius:16px; padding:18px;
                    box-shadow:0 8px 28px rgba(31,48,88,.06);">
          <div style="font-size:24px; margin-bottom:8px;">🔎</div>
          <div style="font-family:'Manrope'; font-weight:800; color:#17233c;">AI Image Verification</div>
          <div style="color:#667085; font-size:.88rem; margin-top:5px;">Evidence matched to your complaint</div>
        </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
        <div style="height:118px; background:#fff; border:1px solid #e6edf5; border-radius:16px; padding:18px;
                    box-shadow:0 8px 28px rgba(31,48,88,.06);">
          <div style="font-size:24px; margin-bottom:8px;">⚡</div>
          <div style="font-family:'Manrope'; font-weight:800; color:#17233c;">Smart Prioritization</div>
          <div style="color:#667085; font-size:.88rem; margin-top:5px;">Urgent issues surfaced automatically</div>
        </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
        <div style="height:118px; background:#fff; border:1px solid #e6edf5; border-radius:16px; padding:18px;
                    box-shadow:0 8px 28px rgba(31,48,88,.06);">
          <div style="font-size:24px; margin-bottom:8px;">📍</div>
          <div style="font-family:'Manrope'; font-weight:800; color:#17233c;">Transparent Tracking</div>
          <div style="color:#667085; font-size:.88rem; margin-top:5px;">Follow every stage to resolution</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("""
        <div style="background:#fff; border:1px solid #e6edf5; border-radius:18px; padding:24px;
                    box-shadow:0 12px 36px rgba(31,48,88,.07);">
        """, unsafe_allow_html=True)
        st.subheader("Welcome back")
        st.caption("Sign in to continue to your workspace")
        role = st.selectbox("Login As", ["User", "Sevak", "Admin", "Officer"])
        login_username = st.text_input("Username", key="login_user")
        login_password = st.text_input("Password", type="password", key="login_pass")
        
        if st.button("Sign In", use_container_width=True):
            if role == "Sevak":
                user = database.authenticate_sevak(login_username, login_password)
                if user:
                    st.session_state.logged_in = True
                    user['role'] = 'Sevak'
                    st.session_state.user_info = user
                    if hasattr(st, "switch_page"):
                        st.switch_page("pages/2_Nagar_Sevak.py")
                    else:
                        st.rerun()
                else:
                    st.error("Invalid credentials for Sevak.")
            else:
                user = database.authenticate_user(login_username, login_password, role)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_info = user
                    if hasattr(st, "switch_page"):
                        if role == "Admin":
                            st.switch_page("pages/3_Admin_Dashboard.py")
                        else:
                            st.switch_page("pages/1_User_Portal.py")
                    else:
                        st.rerun()
                else:
                    st.error(f"Invalid credentials for {role}.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="background:#fff; border:1px solid #e6edf5; border-radius:18px; padding:24px;
                    box-shadow:0 12px 36px rgba(31,48,88,.07);">
        """, unsafe_allow_html=True)
        st.subheader("Create citizen account")
        st.caption("Register to submit and track civic complaints")
        reg_name = st.text_input("Full Name *")
        reg_username = st.text_input("Choose Username *")
        reg_password = st.text_input("Choose Password *", type="password")
        reg_email = st.text_input("Email Address")
        reg_phone = st.text_input("Phone Number")
        reg_address = st.text_area("Home Address")
        
        if st.button("Register & Sign Up", use_container_width=True):
            if reg_name and reg_username and reg_password:
                success = database.register_user(reg_name, reg_username, reg_password, reg_email, reg_phone, reg_address, role="User")
                if success:
                    st.success(f"Registered successfully! Please sign in on the left.")
                else:
                    st.error("Username already exists. Please choose a different one.")
            else:
                st.warning("Please fill the mandatory fields (*) to register.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("© 2026 AI Governance Systems. All rights reserved.")
