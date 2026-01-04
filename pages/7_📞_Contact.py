import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Contact Us - AgriMart", page_icon="📞", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .contact-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .contact-info-card {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 4px solid #10b981;
        height: 100%;
    }
    
    .form-container {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .info-box {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border: 2px solid #10b981;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="contact-header">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">📞 Contact AgriMart</h1>
    <p style="font-size: 1.2rem; margin: 0;">
        We're here to help! Reach out to us for any queries, support, or feedback
    </p>
</div>
""", unsafe_allow_html=True)

# Main content
main_col1, main_col2 = st.columns([2, 1])

with main_col1:
    st.markdown("### 📝 Send Us a Message")
    
    st.markdown("""
    <div class="form-container">
    """, unsafe_allow_html=True)
    
    with st.form("contact_form", clear_on_submit=True):
        # Personal Information
        st.markdown("#### 👤 Your Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name *", placeholder="Enter your full name")
        
        with col2:
            email = st.text_input("Email Address *", placeholder="your.email@example.com")
        
        col3, col4 = st.columns(2)
        
        with col3:
            phone = st.text_input("Phone Number", placeholder="+91 9876543210")
        
        with col4:
            location = st.text_input("Location", placeholder="City, State")
        
        st.markdown("---")
        
        # Inquiry Details
        st.markdown("#### 💬 Your Inquiry")
        
        inquiry_type = st.selectbox(
            "Inquiry Type *",
            ["General Inquiry", "Technical Support", "Feature Request", 
             "Partnership", "Media/Press", "Feedback", "Report Issue", "Other"]
        )
        
        subject = st.text_input("Subject *", placeholder="Brief subject of your message")
        
        message = st.text_area(
            "Message *",
            placeholder="Please provide details about your inquiry...",
            height=200
        )
        
        st.markdown("---")
        
        # Optional Information
        st.markdown("#### 🌾 Additional Information (Optional)")
        
        col5, col6 = st.columns(2)
        
        with col5:
            user_type = st.selectbox(
                "I am a...",
                ["Select", "Farmer", "Agricultural Expert", "Student", "Researcher", 
                 "Business Partner", "Government Official", "Other"]
            )
        
        with col6:
            hear_about = st.selectbox(
                "How did you hear about us?",
                ["Select", "Search Engine", "Social Media", "Friend/Family", 
                 "News/Article", "Agricultural Event", "Other"]
            )
        
        # Newsletter subscription
        newsletter = st.checkbox("Subscribe to our newsletter for agricultural updates")
        
        # Terms
        terms = st.checkbox("I agree to the privacy policy and terms of service *")
        
        # Submit button
        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("📤 Send Message", use_container_width=True)
        
        if submitted:
            if not name or not email or not subject or not message:
                st.error("❌ Please fill in all required fields marked with *")
            elif not terms:
                st.error("❌ Please agree to the privacy policy and terms of service")
            elif "@" not in email:
                st.error("❌ Please enter a valid email address")
            else:
                st.success(f"""
                ✅ **Thank you, {name}!**
                
                Your message has been received. We'll get back to you within 24-48 hours at {email}.
                
                **Inquiry Type:** {inquiry_type}  
                **Reference Number:** AGM{datetime.now().strftime('%Y%m%d%H%M%S')}
                """)
                
                # Additional confirmation
                st.balloons()
                
                st.info("""
                **What happens next?**
                - Our team will review your message
                - You'll receive an email confirmation shortly
                - We'll respond within 1-2 business days
                - For urgent matters, call our support line
                """)
    
    st.markdown("</div>", unsafe_allow_html=True)

with main_col2:
    st.markdown("### 📍 Contact Information")
    
    st.markdown("""
    <div class="contact-info-card">
        <h4 style="color: #065f46; margin-top: 0;">🏢 Head Office</h4>
        <p style="color: #374151; line-height: 1.8;">
            <strong>AgriMart Technologies Pvt. Ltd.</strong><br>
            123, Green Valley Complex<br>
            Agricultural Innovation Hub<br>
            Bangalore, Karnataka - 560001<br>
            India
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info-card">
        <h4 style="color: #065f46; margin-top: 0;">📞 Phone</h4>
        <p style="color: #374151; line-height: 1.8;">
            <strong>Toll-Free:</strong> 1800-123-AGRI<br>
            <strong>Support:</strong> +91 80 4567 8900<br>
            <strong>WhatsApp:</strong> +91 98765 43210
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info-card">
        <h4 style="color: #065f46; margin-top: 0;">📧 Email</h4>
        <p style="color: #374151; line-height: 1.8;">
            <strong>General:</strong> info@agrimart.com<br>
            <strong>Support:</strong> support@agrimart.com<br>
            <strong>Partnerships:</strong> partners@agrimart.com<br>
            <strong>Press:</strong> media@agrimart.com
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info-card">
        <h4 style="color: #065f46; margin-top: 0;">🕐 Business Hours</h4>
        <p style="color: #374151; line-height: 1.8;">
            <strong>Monday - Friday:</strong> 9:00 AM - 6:00 PM<br>
            <strong>Saturday:</strong> 10:00 AM - 4:00 PM<br>
            <strong>Sunday:</strong> Closed<br>
            <em style="color: #10b981;">24/7 Emergency Support Available</em>
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Quick Contact Options
st.markdown("### ⚡ Quick Contact Options")

quick_col1, quick_col2, quick_col3, quick_col4 = st.columns(4)

with quick_col1:
    st.markdown("""
    <div class="info-box" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">💬</div>
        <strong style="color: #065f46;">Live Chat</strong>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 0.5rem 0;">Chat with AgriBot</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Start Chat", key="chat", use_container_width=True):
        st.switch_page("pages/4_💬_Chatbot.py")

with quick_col2:
    st.markdown("""
    <div class="info-box" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">📱</div>
        <strong style="color: #065f46;">WhatsApp</strong>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 0.5rem 0;">Message us instantly</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Open WhatsApp", key="whatsapp", use_container_width=True):
        st.info("Opening WhatsApp... (Demo)")

with quick_col3:
    st.markdown("""
    <div class="info-box" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">📞</div>
        <strong style="color: #065f46;">Call Us</strong>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 0.5rem 0;">Speak to an expert</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View Numbers", key="call", use_container_width=True):
        st.info("📞 1800-123-AGRI | +91 80 4567 8900")

with quick_col4:
    st.markdown("""
    <div class="info-box" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">📧</div>
        <strong style="color: #065f46;">Email</strong>
        <p style="color: #6b7280; font-size: 0.9rem; margin: 0.5rem 0;">Send us an email</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Compose Email", key="email", use_container_width=True):
        st.info("✉️ info@agrimart.com")

st.markdown("---")

# FAQ Section
st.markdown("### ❓ Frequently Asked Questions")

faq_col1, faq_col2 = st.columns(2)

with faq_col1:
    with st.expander("📱 How can I use AgriMart?"):
        st.write("""
        AgriMart is a web-based platform accessible from any device with internet connectivity.
        Simply navigate through our sections to access market prices, predictions, visualizations,
        and agricultural insights. No registration required for basic features.
        """)
    
    with st.expander("💰 Is AgriMart free to use?"):
        st.write("""
        Yes! AgriMart's core features including price predictions, market data, and visualizations
        are completely free for farmers. We may introduce premium features in the future, but our
        commitment is to keep essential tools accessible to all farmers.
        """)
    
    with st.expander("📊 How accurate are price predictions?"):
        st.write("""
        Our AI model achieves 95% accuracy based on historical validation. However, actual prices
        may vary due to unforeseen market conditions, weather events, and policy changes. Use
        predictions as a guide along with other market intelligence.
        """)
    
    with st.expander("🌾 Which crops are supported?"):
        st.write("""
        We currently support 50+ major crops including wheat, rice, cotton, sugarcane, maize,
        pulses, and various vegetables. We're continuously adding more crops based on user demand.
        Check the Market Prices or Prediction sections for the complete list.
        """)

with faq_col2:
    with st.expander("🗺️ Which regions are covered?"):
        st.write("""
        AgriMart covers 30+ states across India with data from multiple agricultural markets (mandis).
        We're expanding our coverage continuously to include more regions and local markets.
        """)
    
    with st.expander("🔒 Is my data secure?"):
        st.write("""
        Absolutely! We take data security seriously. All information is encrypted and stored securely.
        We never share your personal information with third parties without your consent. Read our
        Privacy Policy for more details.
        """)
    
    with st.expander("📱 Is there a mobile app?"):
        st.write("""
        Currently, AgriMart is accessible via web browsers on all devices. A dedicated mobile app
        for Android and iOS is under development and will be launched soon. Meanwhile, you can
        access the full functionality through your mobile browser.
        """)
    
    with st.expander("🆘 How do I get technical support?"):
        st.write("""
        For technical issues, you can:
        1. Chat with AgriBot for instant help
        2. Send us an email at support@agrimart.com
        3. Call our support line during business hours
        4. Fill out the contact form on this page
        We aim to respond within 24 hours.
        """)

st.markdown("---")

# Partnership Opportunities
st.markdown("### 🤝 Partnership Opportunities")

partnership_col1, partnership_col2 = st.columns(2)

with partnership_col1:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); padding: 2rem; border-radius: 12px; border: 2px solid #f59e0b;">
        <h4 style="color: #92400e; margin-top: 0;">🏢 For Businesses</h4>
        <p style="color: #78350f; line-height: 1.7;">
            Partner with us to reach millions of farmers. We offer:
        </p>
        <ul style="color: #78350f; line-height: 1.8;">
            <li>API Integration</li>
            <li>White-label Solutions</li>
            <li>Data Analytics Services</li>
            <li>Advertising Opportunities</li>
        </ul>
        <p style="color: #78350f; margin-top: 1rem;">
            📧 partners@agrimart.com
        </p>
    </div>
    """, unsafe_allow_html=True)

with partnership_col2:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); padding: 2rem; border-radius: 12px; border: 2px solid #3b82f6;">
        <h4 style="color: #1e3a8a; margin-top: 0;">🎓 For Institutions</h4>
        <p style="color: #1e40af; line-height: 1.7;">
            Collaborate with us on research and education:
        </p>
        <ul style="color: #1e40af; line-height: 1.8;">
            <li>Research Collaborations</li>
            <li>Student Internships</li>
            <li>Data Sharing Programs</li>
            <li>Joint Publications</li>
        </ul>
        <p style="color: #1e40af; margin-top: 1rem;">
            📧 research@agrimart.com
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Feedback Section
st.markdown("### 💭 Quick Feedback")

feedback_col1, feedback_col2 = st.columns([3, 1])

with feedback_col1:
    with st.form("quick_feedback"):
        st.write("Help us improve! Share your quick feedback:")
        
        rating = st.select_slider(
            "How would you rate AgriMart?",
            options=["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"]
        )
        
        quick_feedback = st.text_area(
            "Your feedback (optional)",
            placeholder="What do you like? What can we improve?",
            height=100
        )
        
        if st.form_submit_button("Submit Feedback"):
            st.success("✅ Thank you for your feedback! It helps us improve AgriMart.")

with feedback_col2:
    st.info("""
    **Why Feedback Matters**
    
    Your input helps us:
    - Improve features
    - Fix issues
    - Add new tools
    - Serve you better
    """)

st.markdown("---")

# Call to Action
st.markdown("""
<div style="background: linear-gradient(135deg, #065f46 0%, #047857 100%); padding: 2.5rem; border-radius: 15px; text-align: center; color: white;">
    <h2 style="margin-top: 0; font-size: 2rem;">Ready to Get Started?</h2>
    <p style="font-size: 1.2rem; margin: 1rem 0;">
        Explore our platform and discover how AgriMart can help you make better farming decisions
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

cta_col1, cta_col2, cta_col3 = st.columns(3)

with cta_col1:
    if st.button("🏠 Go to Home", use_container_width=True):
        st.switch_page("Home.py")

with cta_col2:
    if st.button("📈 View Market Prices", use_container_width=True):
        st.switch_page("pages/1_📈_Market_Prices.py")

with cta_col3:
    if st.button("🤖 Try Price Prediction", use_container_width=True):
        st.switch_page("pages/3_🤖_Prediction_Model.py")

st.markdown("---")

# Footer
st.markdown("""
<div style="background: #f9fafb; padding: 2rem; border-radius: 10px; text-align: center; margin-top: 2rem;">
    <p style="color: #6b7280; font-size: 0.95rem; margin: 0;">
        📞 AgriMart Contact Center | Available Monday - Saturday, 9 AM - 6 PM IST
    </p>
    <p style="color: #9ca3af; font-size: 0.85rem; margin-top: 0.5rem;">
        We typically respond within 24 hours | Emergency support available 24/7
    </p>
</div>
""", unsafe_allow_html=True)

st.caption("📞 Contact Us | AgriMart Support Team")