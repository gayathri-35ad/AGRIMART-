import streamlit as st
import pandas as pd
from pathlib import Path

# Page config
st.set_page_config(
    page_title="AgriMart - Smart Agricultural Market Platform",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-green: #10b981;
        --dark-green: #065f46;
        --light-green: #d1fae5;
        --earth-brown: #78350f;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .main-header p {
        color: #d1fae5;
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
    }
    
    /* Hero section */
    .hero-section {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        border: 2px solid #10b981;
    }
    
    .hero-title {
        color: #065f46;
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 1rem;
    }
    
    .hero-subtitle {
        color: #047857;
        font-size: 1.3rem;
        margin-bottom: 1.5rem;
    }
    
    /* Feature cards */
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-left: 4px solid #10b981;
        height: 100%;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 16px rgba(16, 185, 129, 0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        color: #065f46;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .feature-description {
        color: #6b7280;
        font-size: 1rem;
        line-height: 1.6;
    }
    
    /* Stats section */
    .stats-container {
        background: linear-gradient(135deg, #065f46 0%, #047857 100%);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        margin: 2rem 0;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #d1fae5;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #a7f3d0;
        margin-top: 0.5rem;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
    }
    
    /* Footer */
    .custom-footer {
        background: #065f46;
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-top: 3rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Header with logo and navigation
header_col1, header_col2, header_col3 = st.columns([1, 6, 2])

with header_col1:
    st.markdown("# 🌾")

with header_col2:
    st.markdown("""
    <div class="main-header">
        <h1>🌾 AGRIMART</h1>
        <p>Empowering Farmers with AI-Powered Market Intelligence</p>
    </div>
    """, unsafe_allow_html=True)

with header_col3:
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Login/Register buttons
    auth_col1, auth_col2 = st.columns(2)
    
    with auth_col1:
        if st.button("Login", key="login_btn", use_container_width=True):
            st.session_state.show_login = True
    
    with auth_col2:
        if st.button("Register", key="register_btn", use_container_width=True):
            st.session_state.show_register = True

# Login Modal
if 'show_login' in st.session_state and st.session_state.show_login:
    st.markdown("---")
    st.markdown("### 🔐 Login to AgriMart")
    
    login_col1, login_col2, login_col3 = st.columns([1, 2, 1])
    
    with login_col2:
        st.markdown("""
        <div style="background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("#### Welcome Back! 👋")
            
            email = st.text_input("Email", placeholder="your.email@example.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            
            remember = st.checkbox("Remember me")
            
            col1, col2 = st.columns(2)
            
            with col1:
                login_submit = st.form_submit_button("Login", use_container_width=True)
            
            with col2:
                if st.form_submit_button(" Cancel", use_container_width=True):
                    st.session_state.show_login = False
                    st.rerun()
            
            if login_submit:
                if email and password:
                    st.success("✅ Login successful! Welcome to AgriMart.")
                    st.balloons()
                    st.session_state.show_login = False
                    st.session_state.user_logged_in = True
                    st.session_state.user_email = email
                    st.rerun()
                else:
                    st.error("❌ Please enter both email and password")
            
            st.markdown("---")
            st.markdown("""
            <p style="text-align: center; color: #6b7280;">
                Don't have an account? Click Register above<br>
                <a href="#" style="color: #10b981;">Forgot Password?</a>
            </p>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

# Register Modal
if 'show_register' in st.session_state and st.session_state.show_register:
    st.markdown("---")
    st.markdown("### Register for AgriMart")
    
    register_col1, register_col2, register_col3 = st.columns([1, 2, 1])
    
    with register_col2:
        st.markdown("""
        <div style="background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
        """, unsafe_allow_html=True)
        
        with st.form("register_form"):
            st.markdown("#### Create Your Account 🌾")
            
            full_name = st.text_input("👤 Full Name", placeholder="Enter your full name")
            
            col1, col2 = st.columns(2)
            with col1:
                email = st.text_input("📧 Email", placeholder="your.email@example.com")
            with col2:
                phone = st.text_input("📱 Phone", placeholder="+91 9876543210")
            
            col3, col4 = st.columns(2)
            with col3:
                password = st.text_input("🔒 Password", type="password", placeholder="Create password")
            with col4:
                confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Re-enter password")
            
            user_type = st.selectbox("👥 I am a...", 
                                    ["Farmer", "Agricultural Expert", "Student", "Researcher", "Business"])
            
            location = st.text_input("📍 Location", placeholder="City, State")
            
            terms = st.checkbox("I agree to the Terms & Conditions and Privacy Policy")
            
            newsletter = st.checkbox("Subscribe to newsletter for farming tips and market updates")
            
            col1, col2 = st.columns(2)
            
            with col1:
                register_submit = st.form_submit_button("✅ Create Account", use_container_width=True)
            
            with col2:
                if st.form_submit_button("❌ Cancel", use_container_width=True):
                    st.session_state.show_register = False
                    st.rerun()
            
            if register_submit:
                if not full_name or not email or not password:
                    st.error("❌ Please fill in all required fields")
                elif password != confirm_password:
                    st.error("❌ Passwords do not match")
                elif not terms:
                    st.error("❌ Please accept the Terms & Conditions")
                elif "@" not in email:
                    st.error("❌ Please enter a valid email address")
                else:
                    st.success(f"✅ Account created successfully! Welcome, {full_name}!")
                    st.balloons()
                    st.session_state.show_register = False
                    st.session_state.user_logged_in = True
                    st.session_state.user_email = email
                    st.session_state.user_name = full_name
                    st.rerun()
            
            st.markdown("---")
            st.markdown("""
            <p style="text-align: center; color: #6b7280;">
                Already have an account? Click Login above
            </p>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

# Show user info if logged in
if 'user_logged_in' in st.session_state and st.session_state.user_logged_in:
    user_name = st.session_state.get('user_name', st.session_state.get('user_email', 'User'))
    st.success(f"👤 Logged in as: **{user_name}**")
    
    if st.button("🚪 Logout"):
        st.session_state.user_logged_in = False
        st.session_state.show_login = False
        st.session_state.show_register = False
        st.success("Logged out successfully!")
        st.rerun()

# Hero Section
st.markdown("""
<div class="hero-section">
    <div class="hero-title">Welcome to AgriMart</div>
    <div class="hero-subtitle">
        Your Smart Agricultural Companion for Market Insights, Price Predictions & Data-Driven Farming
    </div>
    <p style="color: #047857; font-size: 1.1rem; margin-top: 1rem;">
        🚜 Make Informed Decisions | 📊 Real-Time Analytics | 🤖 AI-Powered Predictions
    </p>
</div>
""", unsafe_allow_html=True)

# Platform Stats
st.markdown("""
<div class="stats-container">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 2rem;">
        <div class="stat-item">
            <div class="stat-number">50+</div>
            <div class="stat-label">Crops Tracked</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">30+</div>
            <div class="stat-label">States Covered</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">95%</div>
            <div class="stat-label">Prediction Accuracy</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">10K+</div>
            <div class="stat-label">Daily Users</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Core Features Section
st.markdown("## 🚀 Core Features")
st.markdown("Explore our comprehensive suite of agricultural tools and insights")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📈</div>
        <div class="feature-title">Market Prices</div>
        <div class="feature-description">
            Access real-time crop prices across different states and markets. 
            Track price trends and make informed selling decisions.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("View Market Prices", key="market"):
        st.switch_page("pages/1_📈_Market_Prices.py")

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Data Visualization</div>
        <div class="feature-description">
            Interactive charts and graphs showing production trends, yield analysis, 
            and comprehensive agricultural statistics.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Explore Visualizations", key="viz"):
        st.switch_page("pages/2_📊_Visualization.py")

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <div class="feature-title">Price Prediction</div>
        <div class="feature-description">
            AI-powered machine learning models predict future crop prices based on 
            historical data, yield, and production metrics.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Try Prediction Model", key="predict"):
        st.switch_page("pages/3_🤖_Prediction_Model.py")

st.markdown("<br>", unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💬</div>
        <div class="feature-title">AgriBot Assistant</div>
        <div class="feature-description">
            Get instant answers to your agricultural queries. Our AI chatbot provides 
            expert guidance on farming practices and market insights.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Chat with AgriBot", key="chat"):
        st.switch_page("pages/4_💬_Chatbot.py")

with col5:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📰</div>
        <div class="feature-title">News & Insights</div>
        <div class="feature-description">
            Stay updated with the latest agricultural news, farming tips, 
            market trends, and sustainability practices.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Read Latest News", key="news"):
        st.switch_page("pages/5_📰_Blog_News.py")

with col6:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">ℹ️</div>
        <div class="feature-title">About & Contact</div>
        <div class="feature-description">
            Learn more about our mission, meet our team, and get in touch 
            with us for support and inquiries.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("About AgriMart", key="about"):
        st.switch_page("pages/6_ℹ️_About.py")

# How It Works Section
st.markdown("---")
st.markdown("## 🔍 How AgriMart Works")

step_col1, step_col2, step_col3, step_col4 = st.columns(4)

with step_col1:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 3rem; color: #10b981;">1️⃣</div>
        <h3 style="color: #065f46;">Select Parameters</h3>
        <p style="color: #6b7280;">Choose your crop, state, and farming metrics</p>
    </div>
    """, unsafe_allow_html=True)

with step_col2:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 3rem; color: #10b981;">2️⃣</div>
        <h3 style="color: #065f46;">AI Analysis</h3>
        <p style="color: #6b7280;">Our ML models process historical data</p>
    </div>
    """, unsafe_allow_html=True)

with step_col3:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 3rem; color: #10b981;">3️⃣</div>
        <h3 style="color: #065f46;">Get Insights</h3>
        <p style="color: #6b7280;">Receive accurate price predictions</p>
    </div>
    """, unsafe_allow_html=True)

with step_col4:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 3rem; color: #10b981;">4️⃣</div>
        <h3 style="color: #065f46;">Make Decisions</h3>
        <p style="color: #6b7280;">Plan your farming strategy effectively</p>
    </div>
    """, unsafe_allow_html=True)

# Quick Tips Section
st.markdown("---")
st.markdown("## 💡 Quick Tips for Farmers")

tip_col1, tip_col2 = st.columns(2)

with tip_col1:
    st.info("""
    **📌 Maximize Your Profits**
    - Check daily price trends before selling
    - Compare prices across different markets
    - Use our prediction model for future planning
    """)
    
    st.success("""
    **🌱 Improve Yield**
    - Analyze historical yield data
    - Learn from top-performing regions
    - Implement data-driven farming techniques
    """)

with tip_col2:
    st.warning("""
    **📊 Stay Informed**
    - Subscribe to market alerts
    - Read our daily agricultural news
    - Connect with AgriBot for instant help
    """)
    
    st.info("""
    **🤝 Join Our Community**
    - Share your farming experiences
    - Learn from fellow farmers
    - Access exclusive farming resources
    """)

# Footer
st.markdown("---")
st.markdown("""
<div class="custom-footer">
    <h3>🌾 AgriMart - Cultivating Success Through Technology</h3>
    <p style="margin: 1rem 0;">Empowering farmers with AI-driven insights for a sustainable future</p>
    <div style="margin: 1.5rem 0;">
        <a href="#" style="color: #d1fae5; margin: 0 1rem; text-decoration: none; font-size: 1.5rem;">ⓕ</a>
        <a href="#" style="color: #d1fae5; margin: 0 1rem; text-decoration: none; font-size: 1.5rem;">𝕏 </a>
        <a href="#" style="color: #d1fae5; margin: 0 1rem; text-decoration: none; font-size: 1.5rem;">🅾</a>
        <a href="#" style="color: #d1fae5; margin: 0 1rem; text-decoration: none; font-size: 1.5rem;">✉</a>
    </div>
    <p style="font-size: 0.9rem; color: #a7f3d0;">
        © 2025 AgriMart. All Rights Reserved. | Committed to Sustainable Agriculture
    </p>
</div>
""", unsafe_allow_html=True)