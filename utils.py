import streamlit as st

def render_sidebar():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

            html, body, [class*="css"] {
                font-family: 'DM Sans', sans-serif;
            }

            :root {
                --ink: #17233c;
                --muted: #667085;
                --line: #e6edf5;
                --blue: #3157d5;
                --blue-dark: #213f9f;
                --blue-soft: #edf3ff;
                --green: #16866f;
                --surface: #ffffff;
            }

            .stApp {
                background:
                    radial-gradient(circle at 82% 8%, rgba(49, 87, 213, 0.08), transparent 26rem),
                    linear-gradient(180deg, #f8fafc 0%, #ffffff 42%, #f7f9fc 100%);
                color: var(--ink);
            }

            [data-testid="stHeader"] {
                background: transparent;
            }

            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #18264a 0%, #101b35 100%);
                border-right: 1px solid rgba(255, 255, 255, 0.08);
            }

            [data-testid="stSidebar"] * {
                color: #eef3ff;
            }

            [data-testid="stSidebar"] hr {
                border-color: rgba(255, 255, 255, 0.12);
            }

            [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
                color: #bfcaf0;
            }

            [data-testid="stSidebarNav"] {
                display: none;
            }

            .block-container {
                max-width: 1180px;
                padding-top: 2rem;
                padding-bottom: 3rem;
            }

            h1, h2, h3 {
                font-family: 'Manrope', sans-serif;
                color: var(--ink);
                letter-spacing: -0.035em;
            }

            h1 {
                font-size: clamp(2rem, 4vw, 3.35rem);
                line-height: 1.08;
                font-weight: 800;
            }

            h2 {
                font-size: 1.55rem;
            }

            h3 {
                font-size: 1.15rem;
            }

            p, label, .stMarkdown {
                color: var(--muted);
            }

            [data-testid="stMetric"] {
                background: var(--surface);
                border: 1px solid var(--line);
                border-radius: 16px;
                padding: 18px;
                box-shadow: 0 8px 28px rgba(31, 48, 88, 0.06);
            }

            [data-testid="stMetricLabel"] {
                color: var(--muted);
            }

            [data-testid="stMetricValue"] {
                color: var(--ink);
                font-family: 'Manrope', sans-serif;
                font-weight: 800;
            }

            div[data-testid="stTextInput"] input,
            div[data-testid="stTextArea"] textarea,
            div[data-testid="stSelectbox"] > div > div {
                border-radius: 10px;
                border-color: #dfe6ef;
                background: #fff;
                color: var(--ink);
            }

            div[data-testid="stTextInput"] input:focus,
            div[data-testid="stTextArea"] textarea:focus {
                border-color: var(--blue);
                box-shadow: 0 0 0 3px rgba(49, 87, 213, 0.10);
            }

            .stButton > button,
            [data-testid="baseButton-primary"] {
                border-radius: 10px;
                border: 1px solid transparent;
                min-height: 44px;
                font-weight: 700;
                transition: all 180ms ease;
            }

            .stButton > button:hover {
                transform: translateY(-1px);
                box-shadow: 0 8px 18px rgba(49, 87, 213, 0.15);
            }

            .stButton > button[kind="primary"],
            [data-testid="baseButton-primary"] {
                background: var(--blue);
                color: #fff;
            }

            [data-testid="stAlert"] {
                border-radius: 12px;
                border: 1px solid var(--line);
            }

            [data-testid="stDataFrame"],
            [data-testid="stTable"] {
                border: 1px solid var(--line);
                border-radius: 14px;
                overflow: hidden;
            }

            [data-testid="stExpander"] {
                border: 1px solid var(--line);
                border-radius: 14px;
                background: #fff;
            }

            [data-testid="stFileUploader"] {
                border: 1px dashed #cbd5e1;
                border-radius: 14px;
                background: #fbfdff;
                padding: 8px;
            }

            hr {
                border-color: var(--line);
            }

            @media (max-width: 768px) {
                .block-container {
                    padding-left: 1rem;
                    padding-right: 1rem;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    
    with st.sidebar:
        st.title("🏙️ Navigation")
        
        if not st.session_state.get("logged_in"):
            if st.button("🏠 Home / Login", use_container_width=True):
                st.switch_page("app.py")
        else:
            role = st.session_state.user_info.get("role")
            
            st.markdown(f"**Logged in as: {role}**")
            st.divider()
            
            if role == "User":
                if st.button("📝 Submit Complaint", use_container_width=True):
                    st.switch_page("pages/1_User_Portal.py")
                if st.button("📦 My Complaints", use_container_width=True):
                    st.switch_page("pages/5_My_Complaints.py")
                if st.button("⭐ Feedback", use_container_width=True):
                    st.switch_page("pages/4_Feedback.py")
                    
            elif role == "Sevak":
                if st.button("👨‍💼 Sevak Dashboard", use_container_width=True):
                    st.switch_page("pages/2_Nagar_Sevak.py")
                    
            elif role in ["Admin", "Officer"]:
                if st.button("📈 Admin Dashboard", use_container_width=True):
                    st.switch_page("pages/3_Admin_Dashboard.py")
            
            st.divider()
            if st.button("Log Out", use_container_width=True, type="primary"):
                st.session_state.logged_in = False
                st.session_state.user_info = None
                st.switch_page("app.py")
