import streamlit as st

st.set_page_config(page_title="About Us - AgriMart", page_icon="ℹ️", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .about-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .mission-card {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        padding: 2rem;
        border-radius: 12px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .team-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s ease;
        height: 100%;
    }
    
    .team-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 16px rgba(16, 185, 129, 0.2);
    }
    
    .value-card {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-top: 4px solid #10b981;
        height: 100%;
    }
    
    .stat-box {
        background: #065f46;
        color: white;
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="about-header">
    <h1 style="font-size: 3rem; margin-bottom: 1rem;">🌾 About AgriMart</h1>
    <p style="font-size: 1.3rem; margin: 0;">
        Empowering Farmers Through Technology and Innovation
    </p>
</div>
""", unsafe_allow_html=True)

# Mission and Vision
st.markdown("## 🎯 Our Mission & Vision")

mission_col1, mission_col2 = st.columns(2)

with mission_col1:
    st.markdown("""
    <div class="mission-card">
        <h3 style="color: #065f46; margin-top: 0;">🚀 Our Mission</h3>
        <p style="color: #047857; font-size: 1.1rem; line-height: 1.8;">
            To empower farmers with AI-powered insights, real-time market data, and 
            data-driven decision-making tools that enhance productivity, profitability, 
            and sustainability in agriculture.
        </p>
    </div>
    """, unsafe_allow_html=True)

with mission_col2:
    st.markdown("""
    <div class="mission-card">
        <h3 style="color: #065f46; margin-top: 0;">👁️ Our Vision</h3>
        <p style="color: #047857; font-size: 1.1rem; line-height: 1.8;">
            To become the most trusted agricultural technology platform in India, 
            bridging the gap between traditional farming and modern technology to 
            create a prosperous farming community.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Our Story
st.markdown("## 📖 Our Story")

st.markdown("""
<div style="background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
    <p style="font-size: 1.1rem; line-height: 1.8; color: #374151;">
        AgriMart was founded in 2023 with a simple yet powerful vision: to leverage technology 
        for the benefit of farmers across India. Born from the realization that farmers often lack 
        access to crucial market information and predictive tools, our platform was designed to 
        democratize agricultural intelligence.
    </p>
    <p style="font-size: 1.1rem; line-height: 1.8; color: #374151; margin-top: 1rem;">
        What started as a small initiative has now grown into a comprehensive platform serving 
        thousands of farmers daily. We combine cutting-edge machine learning, real-time data 
        analytics, and user-friendly interfaces to provide farmers with the insights they need 
        to make informed decisions about what to plant, when to sell, and how to optimize their yields.
    </p>
    <p style="font-size: 1.1rem; line-height: 1.8; color: #374151; margin-top: 1rem;">
        Today, AgriMart stands at the intersection of agriculture and technology, committed to 
        building a sustainable future for Indian farming while honoring traditional agricultural 
        wisdom.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Key Statistics
st.markdown("## 📊 Our Impact")

stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

with stat_col1:
    st.markdown("""
    <div class="stat-box">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">10K+</div>
        <div style="font-size: 1.1rem; color: #d1fae5;">Active Users</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col2:
    st.markdown("""
    <div class="stat-box">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">50+</div>
        <div style="font-size: 1.1rem; color: #d1fae5;">Crops Tracked</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col3:
    st.markdown("""
    <div class="stat-box">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">95%</div>
        <div style="font-size: 1.1rem; color: #d1fae5;">Accuracy Rate</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col4:
    st.markdown("""
    <div class="stat-box">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">30+</div>
        <div style="font-size: 1.1rem; color: #d1fae5;">States Covered</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Core Values
st.markdown("## 💎 Our Core Values")

value_col1, value_col2, value_col3 = st.columns(3)

with value_col1:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🤝</div>
        <h3 style="color: #065f46; text-align: center;">Farmer First</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            Every decision we make prioritizes the needs and welfare of farmers. 
            Their success is our success.
        </p>
    </div>
    """, unsafe_allow_html=True)

with value_col2:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🔬</div>
        <h3 style="color: #065f46; text-align: center;">Innovation</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            We continuously explore and implement cutting-edge technologies 
            to solve agricultural challenges.
        </p>
    </div>
    """, unsafe_allow_html=True)

with value_col3:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🌱</div>
        <h3 style="color: #065f46; text-align: center;">Sustainability</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            We promote environmentally responsible farming practices 
            for a greener future.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

value_col4, value_col5, value_col6 = st.columns(3)

with value_col4:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">📊</div>
        <h3 style="color: #065f46; text-align: center;">Data-Driven</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            Our recommendations are backed by comprehensive data analysis 
            and proven methodologies.
        </p>
    </div>
    """, unsafe_allow_html=True)

with value_col5:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🎓</div>
        <h3 style="color: #065f46; text-align: center;">Education</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            We believe in empowering farmers through knowledge sharing 
            and continuous learning opportunities.
        </p>
    </div>
    """, unsafe_allow_html=True)

with value_col6:
    st.markdown("""
    <div class="value-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🤲</div>
        <h3 style="color: #065f46; text-align: center;">Integrity</h3>
        <p style="color: #6b7280; text-align: center; line-height: 1.6;">
            We maintain transparency and honesty in all our operations 
            and recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Team Section
st.markdown("## 👥 Meet Our Team")

st.markdown("""
<p style="text-align: center; font-size: 1.1rem; color: #6b7280; margin-bottom: 2rem;">
    Our diverse team of agricultural experts, data scientists, and technology professionals 
    work together to bring you the best agricultural intelligence platform.
</p>
""", unsafe_allow_html=True)

team_col1, team_col2, team_col3, team_col4 = st.columns(4)

with team_col1:
    st.markdown("""
    <div class="team-card">
        <div style="font-size: 5rem; margin-bottom: 1rem;">👩‍💻</div>
        <h3 style="color: #065f46; margin: 0.5rem 0;">Ashis Jenisha R</h3>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 1rem 0;">
            Btech- AI&DS<br>
            Done Prediction-Model and Analysis
        </p>
        <div style="margin-top: 1rem;">
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">ⓕ</a>
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">✉</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

with team_col2:
    st.markdown("""
    <div class="team-card">
        <div style="font-size: 5rem; margin-bottom: 1rem;">👩‍💼</div>
        <h3 style="color: #065f46; margin: 0.5rem 0;">Bhavadharini P</h3>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 1rem 0;">
            Btech- AI&DS<br>
            Done-Chatbot and integration
        </p>
        <div style="margin-top: 1rem;">
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">ⓕ</a>
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">✉</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

with team_col3:
    st.markdown("""
    <div class="team-card">
        <div style="font-size: 5rem; margin-bottom: 1rem;">👩‍💻</div>
        <h3 style="color: #065f46; margin: 0.5rem 0;">Gayathri R M</h3>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 1rem 0;">
            Btech- AI&DS<br>
            Visualization and Market-Price Analysis
        </p>
        <div style="margin-top: 1rem;">
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">ⓕ</a>
            <a href="#" style="color: #10b981; margin: 0 0.5rem; font-size: 1.2rem; text-decoration: none;">✉</a>
        </div>
    </div>
    """, unsafe_allow_html=True)



st.markdown("---")

# What We Offer
st.markdown("## 🎁 What We Offer")

offer_col1, offer_col2 = st.columns(2)

with offer_col1:
    st.markdown("""
    <div style="background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); height: 100%;">
        <h3 style="color: #065f46;">🚀 Platform Features</h3>
        <ul style="color: #374151; line-height: 2; font-size: 1.05rem;">
            <li><strong>AI Price Prediction:</strong> ML models with 95% accuracy</li>
            <li><strong>Real-Time Market Data:</strong> Updated daily from multiple sources</li>
            <li><strong>Interactive Visualizations:</strong> Easy-to-understand charts and graphs</li>
            <li><strong>AgriBot Assistant:</strong> 24/7 agricultural query support</li>
            <li><strong>Expert Insights:</strong> Articles from agricultural professionals</li>
            <li><strong>Multi-Crop Support:</strong> Coverage for 50+ crop varieties</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with offer_col2:
    st.markdown("""
    <div style="background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); height: 100%;">
        <h3 style="color: #065f46;">🌟 Benefits for Farmers</h3>
        <ul style="color: #374151; line-height: 2; font-size: 1.05rem;">
            <li><strong>Better Planning:</strong> Make informed crop selection decisions</li>
            <li><strong>Increased Profits:</strong> Sell at the right time for maximum returns</li>
            <li><strong>Risk Reduction:</strong> Minimize losses through predictive insights</li>
            <li><strong>Knowledge Access:</strong> Learn best practices from experts</li>
            <li><strong>Time Saving:</strong> Quick access to market information</li>
            <li><strong>Free Access:</strong> Core features available at no cost</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Technology Stack
st.markdown("## 🔧 Our Technology")

tech_col1, tech_col2, tech_col3 = st.columns(3)

with tech_col1:
    st.info("""
    **🤖 Machine Learning**
    - Random Forest Algorithm
    - Neural Networks
    - Time Series Analysis
    - Predictive Modeling
    """)

with tech_col2:
    st.info("""
    **📊 Data Analytics**
    - Real-time Data Processing
    - Big Data Management
    - Statistical Analysis
    - Data Visualization
    """)

with tech_col3:
    st.info("""
    **☁️ Cloud Infrastructure**
    - Scalable Architecture
    - Secure Data Storage
    - Fast Performance
    - 99.9% Uptime
    """)

st.markdown("---")


# Social Responsibility
st.markdown("## 💚 Our Commitment")

commit_col1, commit_col2, commit_col3 = st.columns(3)

with commit_col1:
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">🌍</div>
        <h4 style="color: #065f46;">Environmental</h4>
        <p style="color: #6b7280;">
            Promoting sustainable farming practices and reducing carbon footprint
        </p>
    </div>
    """, unsafe_allow_html=True)

with commit_col2:
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">👨‍👩‍👧‍👦</div>
        <h4 style="color: #065f46;">Social</h4>
        <p style="color: #6b7280;">
            Empowering small farmers and supporting rural communities
        </p>
    </div>
    """, unsafe_allow_html=True)

with commit_col3:
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">💼</div>
        <h4 style="color: #065f46;">Economic</h4>
        <p style="color: #6b7280;">
            Helping farmers increase income and achieve financial stability
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Contact CTA
st.markdown("## 📞 Get In Touch")

st.markdown("""
<div style="background: linear-gradient(135deg, #065f46 0%, #047857 100%); padding: 3rem 2rem; border-radius: 15px; text-align: center; color: white;">
    <h2 style="margin-top: 0; font-size: 2rem;">Have Questions? We're Here to Help!</h2>
    <p style="font-size: 1.2rem; margin: 1.5rem 0;">
        Whether you're a farmer looking for assistance or a partner interested in collaboration,<br>
        we'd love to hear from you.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

contact_cta_col1, contact_cta_col2, contact_cta_col3 = st.columns(3)

with contact_cta_col1:
    if st.button("📧 Contact Us", use_container_width=True):
        st.switch_page("pages/7_📞_Contact.py")

with contact_cta_col2:
    if st.button("💬 Chat with AgriBot", use_container_width=True):
        st.switch_page("pages/4_💬_Chatbot.py")

with contact_cta_col3:
    if st.button("🏠 Back to Home", use_container_width=True):
        st.switch_page("Home.py")

st.markdown("---")

# Social Media
st.markdown("### 🌐 Connect With Us")

st.markdown("""
<div style="text-align: center; margin: 2rem 0;">
    <a href="#" style="color: #10b981; margin: 0 1.5rem; text-decoration: none; font-size: 2rem;">
        <span title="Facebook">ⓕ</span>
    </a>
    <a href="#" style="color: #10b981; margin: 0 1.5rem; text-decoration: none; font-size: 2rem;">
        <span title="Twitter">𝕏</span>
    </a>
    <a href="#" style="color: #10b981; margin: 0 1.5rem; text-decoration: none; font-size: 2rem;">
        <span title="Instagram">🅾</span>
    </a>
    <a href="#" style="color: #10b981; margin: 0 1.5rem; text-decoration: none; font-size: 2rem;">
        <span title="LinkedIn">✉</span>
    </a>
    <a href="#" style="color: #10b981; margin: 0 1.5rem; text-decoration: none; font-size: 2rem;">
        <span title="YouTube"></span>
    </a>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("ℹ️ AgriMart - Cultivating Success Through Technology | Est. 2023")