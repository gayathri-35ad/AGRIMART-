import streamlit as st
import random
from datetime import datetime

st.set_page_config(page_title="AgriBot - AgriMart", page_icon="💬", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .chat-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .chat-container {
        background: #f9fafb;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        min-height: 400px;
        max-height: 600px;
        overflow-y: auto;
    }
    
    .user-message {
        background: #10b981;
        color: white;
        padding: 1rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0;
        max-width: 70%;
        float: right;
        clear: both;
    }
    
    .bot-message {
        background: white;
        color: #1f2937;
        padding: 1rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.5rem 0;
        max-width: 70%;
        float: left;
        clear: both;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .quick-reply {
        background: #ecfdf5;
        border: 2px solid #10b981;
        color: #065f46;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        margin: 0.3rem;
        display: inline-block;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .quick-reply:hover {
        background: #10b981;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 👋 I'm AgriBot, your agricultural assistant. I can help you with:\n\n🌾 Crop recommendations\n💰 Price information\n🌱 Farming tips\n📊 Market trends\n\nHow can I assist you today?"
        }
    ]

# Knowledge base for responses
knowledge_base = {
    "price": [
        "To get the latest crop prices, please visit our Market Prices section. You can filter by crop, state, and date to see current market rates.",
        "Crop prices vary by region and season. I recommend checking our Price Prediction tool for accurate forecasts based on your area and yield.",
        "For real-time price updates, check the Market Prices dashboard. Prices are updated daily from various agricultural markets."
    ],
    "crop": [
        "Popular crops in India include wheat, rice, cotton, sugarcane, and pulses. The best crop depends on your soil type, climate, and water availability.",
        "When selecting a crop, consider: soil pH, rainfall patterns, market demand, and available irrigation facilities.",
        "Crop rotation is important for soil health. Consider alternating between cereals and legumes for better yields."
    ],
    "yield": [
        "To improve yield: use quality seeds, ensure proper irrigation, apply appropriate fertilizers, and implement pest management.",
        "Soil testing can help optimize fertilizer use. Regular monitoring of crop health is essential for maximum yield.",
        "Modern farming techniques like drip irrigation and precision farming can significantly boost yields."
    ],
    "weather": [
        "Weather plays a crucial role in agriculture. Monitor weather forecasts regularly and plan your farming activities accordingly.",
        "Protect your crops from extreme weather with proper drainage, mulching, and timely harvesting.",
        "Consider crop insurance to protect against weather-related losses."
    ],
    "fertilizer": [
        "Use fertilizers based on soil test results. Common fertilizers include Urea (nitrogen), DAP (phosphorus), and MOP (potassium).",
        "Organic fertilizers like compost and manure improve soil structure and provide nutrients gradually.",
        "Apply fertilizers at the right time - usually during sowing and at specific growth stages."
    ],
    "pest": [
        "Integrated Pest Management (IPM) combines biological, cultural, and chemical methods for pest control.",
        "Regular field inspection helps detect pest problems early. Use pest-resistant crop varieties when available.",
        "Avoid overuse of pesticides. Consider natural predators and crop rotation for pest management."
    ],
    "market": [
        "Agricultural markets (mandis) operate across India. Prices vary based on quality, demand, and supply.",
        "Consider e-NAM (National Agriculture Market) for better price discovery and transparency.",
        "Store your produce properly to get better prices. Sometimes waiting for the right season can increase profits."
    ],
    "loan": [
        "Kisan Credit Card (KCC) provides easy credit access for farmers. Interest rates are subsidized by the government.",
        "Various banks offer agricultural loans with flexible repayment terms. Check with your local bank for schemes.",
        "Government schemes like PM-KISAN provide financial support to farmers."
    ],
    "organic": [
        "Organic farming avoids synthetic chemicals and focuses on natural methods. It can fetch premium prices.",
        "Get organic certification to access better markets. The process takes 2-3 years of transition period.",
        "Vermicomposting, green manure, and bio-pesticides are key components of organic farming."
    ]
}

# Function to generate bot response
def generate_response(user_input):
    user_input_lower = user_input.lower()
    
    # Check for keywords
    for keyword, responses in knowledge_base.items():
        if keyword in user_input_lower:
            return random.choice(responses)
    
    # Check for greetings
    greetings = ["hi", "hello", "hey", "namaste"]
    if any(greeting in user_input_lower for greeting in greetings):
        return "Hello! 👋 How can I help you with your agricultural queries today?"
    
    # Check for thanks
    thanks = ["thank", "thanks", "appreciate"]
    if any(thank in user_input_lower for thank in thanks):
        return "You're welcome! Feel free to ask if you have more questions. Happy farming! 🌾"
    
    # Default response
    return """I understand you're asking about agriculture. Here are some topics I can help you with:

    🌾 **Crop Selection** - Which crops to grow
    💰 **Pricing** - Market prices and predictions
    🌱 **Farming Techniques** - Best practices and tips
    💧 **Irrigation** - Water management
    🌿 **Organic Farming** - Sustainable practices
    🏦 **Loans & Schemes** - Government support
    
    Please ask me about any specific topic!"""

# Header
st.markdown("""
<div class="chat-header">
    <h1>💬 AgriBot - Your Agricultural Assistant</h1>
    <p>Get instant answers to your farming and agricultural market questions</p>
</div>
""", unsafe_allow_html=True)

# Context selection
st.markdown("### 🎯 Chat Context (Optional)")
context_col1, context_col2, context_col3 = st.columns(3)

with context_col1:
    selected_crop = st.selectbox("Your Crop", 
                                ["Not Specified", "Wheat", "Rice", "Cotton", "Sugarcane", 
                                 "Maize", "Bajra", "Pulses", "Other"])

with context_col2:
    selected_region = st.selectbox("Your Region",
                                  ["Not Specified", "North India", "South India", 
                                   "East India", "West India", "Central India"])

with context_col3:
    farming_type = st.selectbox("Farming Type",
                               ["Not Specified", "Traditional", "Organic", "Precision Farming"])

st.markdown("---")

# Quick reply buttons
st.markdown("### 🔥 Quick Questions")
quick_col1, quick_col2, quick_col3, quick_col4 = st.columns(4)

with quick_col1:
    if st.button("💰 Current Prices", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "What are the current crop prices?"})
        response = generate_response("price")
        st.session_state.messages.append({"role": "assistant", "content": response})

with quick_col2:
    if st.button("🌾 Crop Tips", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Give me crop growing tips"})
        response = generate_response("yield")
        st.session_state.messages.append({"role": "assistant", "content": response})

with quick_col3:
    if st.button("🌧️ Weather Info", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Weather impact on crops"})
        response = generate_response("weather")
        st.session_state.messages.append({"role": "assistant", "content": response})

with quick_col4:
    if st.button("📈 Market Trends", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Tell me about market trends"})
        response = generate_response("market")
        st.session_state.messages.append({"role": "assistant", "content": response})

st.markdown("---")

# Chat interface
chat_col1, chat_col2 = st.columns([3, 1])

with chat_col1:
    st.markdown("### 💬 Chat Window")
    
    # Display chat messages
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div style="text-align: right; margin: 1rem 0;">
                    <div class="user-message">
                        <strong>👤 You</strong><br>
                        {message["content"]}
                    </div>
                </div>
                <div style="clear: both;"></div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="text-align: left; margin: 1rem 0;">
                    <div class="bot-message">
                        <strong>🤖 AgriBot</strong><br>
                        {message["content"]}
                    </div>
                </div>
                <div style="clear: both;"></div>
                """, unsafe_allow_html=True)
    
    # Chat input
    st.markdown("---")
    user_input = st.text_input("Type your message here...", key="user_input", placeholder="Ask me anything about agriculture...")
    
    send_col1, send_col2, send_col3 = st.columns([1, 1, 4])
    
    with send_col1:
        send_button = st.button("📤 Send", use_container_width=True)
    
    with send_col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Hello! 👋 I'm AgriBot, your agricultural assistant. How can I help you today?"
                }
            ]
            st.rerun()
    
    if send_button and user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Generate and add bot response
        context = f"User is growing {selected_crop} in {selected_region} using {farming_type} methods." if selected_crop != "Not Specified" else ""
        response = generate_response(user_input + " " + context)
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        st.rerun()

with chat_col2:
    st.markdown("### 📚 Help Topics")
    
    with st.expander("🌾 Crop Information"):
        st.markdown("""
        - Crop selection
        - Best practices
        - Seasonal crops
        - Yield improvement
        """)
    
    with st.expander("💰 Pricing & Market"):
        st.markdown("""
        - Current prices
        - Price predictions
        - Market trends
        - Selling strategies
        """)
    
    with st.expander("🌱 Farming Techniques"):
        st.markdown("""
        - Irrigation methods
        - Fertilizer use
        - Pest control
        - Soil management
        """)
    
    with st.expander("🏦 Schemes & Support"):
        st.markdown("""
        - Government schemes
        - Agricultural loans
        - Insurance
        - Subsidies
        """)
    
    st.markdown("---")
    
    st.markdown("### 📊 Popular Questions")
    st.markdown("""
    1. What are today's wheat prices?
    2. How to improve crop yield?
    3. Best fertilizer for rice?
    4. Organic farming tips
    5. Market trends forecast
    """)
    
    st.markdown("---")
    
    st.info("""
    **💡 Tip:** Be specific with your questions for better answers!
    
    Example: "What is the best time to sow wheat in Punjab?"
    """)

# Sample Questions Section
st.markdown("---")
st.markdown("### 💡 Try These Sample Questions")

sample_col1, sample_col2, sample_col3 = st.columns(3)

with sample_col1:
    st.markdown("""
    **🌾 Crop Related**
    - Which crop is best for summer?
    - How to increase wheat yield?
    - What is crop rotation?
    """)

with sample_col2:
    st.markdown("""
    **💰 Price & Market**
    - Current rice prices?
    - When to sell my harvest?
    - Market demand forecast?
    """)

with sample_col3:
    st.markdown("""
    **🌿 Farming Tips**
    - Organic fertilizer options?
    - Pest control methods?
    - Water conservation tips?
    """)

# Features section
st.markdown("---")
st.markdown("### 🎯 AgriBot Features")

feature_col1, feature_col2, feature_col3, feature_col4 = st.columns(4)

with feature_col1:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1rem; border-radius: 10px; text-align: center;">
        <div style="font-size: 2rem;">⚡</div>
        <strong>Instant Answers</strong>
        <p style="font-size: 0.9rem; color: #6b7280;">Get quick responses</p>
    </div>
    """, unsafe_allow_html=True)

with feature_col2:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1rem; border-radius: 10px; text-align: center;">
        <div style="font-size: 2rem;">🧠</div>
        <strong>Smart AI</strong>
        <p style="font-size: 0.9rem; color: #6b7280;">Intelligent responses</p>
    </div>
    """, unsafe_allow_html=True)

with feature_col3:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1rem; border-radius: 10px; text-align: center;">
        <div style="font-size: 2rem;">🌾</div>
        <strong>Expert Knowledge</strong>
        <p style="font-size: 0.9rem; color: #6b7280;">Agricultural expertise</p>
    </div>
    """, unsafe_allow_html=True)

with feature_col4:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1rem; border-radius: 10px; text-align: center;">
        <div style="font-size: 2rem;">🗣️</div>
        <strong>Natural Language</strong>
        <p style="font-size: 0.9rem; color: #6b7280;">Chat naturally</p>
    </div>
    """, unsafe_allow_html=True)

# Disclaimer
st.markdown("---")
st.warning("""
**ℹ️ Note:** AgriBot provides general agricultural guidance. For specific issues or critical decisions, 
please consult with agricultural experts or extension officers. Responses are based on general knowledge 
and may not apply to all situations.
""")

# Footer
st.markdown("---")
st.caption("💬 AgriBot - Powered by AI | Available 24/7 for your agricultural queries")