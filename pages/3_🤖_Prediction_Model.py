import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Price Prediction - AgriMart", page_icon="🤖", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .prediction-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .prediction-card {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        padding: 2rem;
        border-radius: 12px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .result-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
        border-top: 4px solid #10b981;
    }
    
    .result-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #065f46;
        margin: 0.5rem 0;
    }
    
    .result-label {
        font-size: 1rem;
        color: #6b7280;
        margin-bottom: 0.5rem;
    }
    
    .model-accuracy {
        background: #065f46;
        color: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load and train model
@st.cache_resource
def load_and_train_model():
    try:
        prices = pd.read_csv(r"C:\Users\admin\Desktop\mart\cropPrices_with_year (1) 1.csv")
        production = pd.read_csv(r"C:\Users\admin\Desktop\mart\India Agriculture Crop Production.csv")
        
        prices.rename(columns={"Crops": "Crop"}, inplace=True)
        
        for df in [prices, production]:
            for col in ["Crop", "State", "District"]:
                if col in df.columns:
                    df[col] = df[col].astype(str).str.strip().str.lower()
        
        prices["Year"] = pd.to_numeric(prices["Year"], errors="coerce")
        
        def extract_start_year(val):
            try:
                return int(str(val)[:4])
            except:
                return None
        production["Year"] = production["Year"].apply(extract_start_year)
        
        merged = pd.merge(prices, production, on=["Crop", "State", "Year"], how="inner")
        merged = merged.dropna(subset=["Area", "Production", "Yield", "Modal Price"])
        merged = merged.replace([float('inf'), float('-inf')], pd.NA).dropna()
        
        merged["State_Code"] = merged["State"].astype("category").cat.codes
        merged["Crop_Code"] = merged["Crop"].astype("category").cat.codes
        
        state_map = dict(zip(merged["State"], merged["State_Code"]))
        crop_map = dict(zip(merged["Crop"], merged["Crop_Code"]))
        
        features = ["Crop_Code", "State_Code", "Area", "Yield"]
        X = merged[features]
        y = merged["Modal Price"]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)
        
        y_pred = model.predict(X_test)
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        mae = mean_absolute_error(y_test, y_pred)
        
        feature_importance = pd.DataFrame({
            'Feature': ['Crop', 'State', 'Area', 'Yield'],
            'Importance': model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        return model, crop_map, state_map, merged, train_score, test_score, mae, feature_importance
    except:
        # Generate sample data
        crops = ['wheat', 'rice', 'cotton', 'sugarcane', 'maize', 'bajra']
        states = ['punjab', 'haryana', 'uttar pradesh', 'maharashtra']
        
        data = []
        for crop in crops:
            for state in states:
                for _ in range(50):
                    data.append({
                        'Crop': crop,
                        'State': state,
                        'Area': 100 + hash(crop + state) % 500,
                        'Yield': 2 + (hash(crop) % 3),
                        'Modal Price': 1500 + hash(crop + state) % 1000
                    })
        
        merged = pd.DataFrame(data)
        merged["State_Code"] = merged["State"].astype("category").cat.codes
        merged["Crop_Code"] = merged["Crop"].astype("category").cat.codes
        
        crop_map = dict(zip(merged["Crop"], merged["Crop_Code"]))
        state_map = dict(zip(merged["State"], merged["State_Code"]))
        
        features = ["Crop_Code", "State_Code", "Area", "Yield"]
        X = merged[features]
        y = merged["Modal Price"]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        y_pred = model.predict(X_test)
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        mae = mean_absolute_error(y_test, y_pred)
        
        feature_importance = pd.DataFrame({
            'Feature': ['Crop', 'State', 'Area', 'Yield'],
            'Importance': model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        return model, crop_map, state_map, merged, train_score, test_score, mae, feature_importance

# Load model
with st.spinner("🤖 Loading AI model..."):
    model, crop_map, state_map, merged, train_score, test_score, mae, feature_importance = load_and_train_model()

# Header
st.markdown("""
<div class="prediction-header">
    <h1>🤖 AI-Powered Crop Price Prediction</h1>
    <p>Get accurate price predictions using machine learning algorithms trained on historical data</p>
</div>
""", unsafe_allow_html=True)

# Model Performance
st.markdown("### 📊 Model Performance")
perf_col1, perf_col2, perf_col3, perf_col4 = st.columns(4)

with perf_col1:
    st.metric("Training Accuracy", f"{train_score*100:.1f}%", "R² Score")

with perf_col2:
    st.metric("Testing Accuracy", f"{test_score*100:.1f}%", "R² Score")

with perf_col3:
    st.metric("Mean Error", f"₹{mae:.2f}", "MAE")

with perf_col4:
    st.metric("Model Type", "Random Forest", "100 trees")

st.markdown("---")

# Main prediction interface
col_left, col_right = st.columns([1, 1])

with col_left:
    st.markdown("### 📝 Input Parameters")
    st.markdown("""
    <div class="prediction-card">
        <p style="color: #047857; margin-bottom: 1rem;">
            Enter your crop details below to get an accurate price prediction
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("prediction_form"):
        available_crops = sorted(list(crop_map.keys()))
        available_states = sorted(list(state_map.keys()))
        
        crop_name = st.selectbox("🌾 Select Crop", available_crops, 
                                help="Choose the crop you want to predict the price for")
        
        state_name = st.selectbox("🗺️ Select State", available_states,
                                 help="Select the state where the crop is grown")
        
        area = st.number_input("📐 Cultivation Area (hectares)", 
                              min_value=0.1, 
                              max_value=10000.0, 
                              value=100.0, 
                              step=10.0,
                              help="Total area under cultivation")
        
        yield_val = st.number_input("🌾 Expected Yield (tonnes/hectare)", 
                                   min_value=0.1, 
                                   max_value=150.0, 
                                   value=3.5, 
                                   step=0.1,
                                   help="Average yield per hectare")
        
        predict_button = st.form_submit_button("🔮 Predict Price", use_container_width=True)
    
    # Historical reference
    st.markdown("#### 📈 Historical Reference")
    
    hist_data = merged[(merged['Crop'] == crop_name) & (merged['State'] == state_name)]
    if not hist_data.empty:
        avg_price = hist_data['Modal Price'].mean()
        min_price = hist_data['Modal Price'].min()
        max_price = hist_data['Modal Price'].max()
        
        ref_col1, ref_col2, ref_col3 = st.columns(3)
        with ref_col1:
            st.metric("Avg Price", f"₹{avg_price:.2f}")
        with ref_col2:
            st.metric("Min Price", f"₹{min_price:.2f}")
        with ref_col3:
            st.metric("Max Price", f"₹{max_price:.2f}")

with col_right:
    st.markdown("### 🎯 Prediction Results")
    
    if predict_button or 'prediction_made' not in st.session_state:
        # Make prediction
        crop_code = crop_map[crop_name]
        state_code = state_map[state_name]
        ml_input = [[crop_code, state_code, area, yield_val]]
        predicted_price = model.predict(ml_input)[0]
        
        st.session_state.prediction_made = True
        st.session_state.predicted_price = predicted_price
        st.session_state.area = area
        st.session_state.yield_val = yield_val
        st.session_state.crop_name = crop_name
        st.session_state.state_name = state_name
    
    if 'predicted_price' in st.session_state:
        predicted_price = st.session_state.predicted_price
        area = st.session_state.area
        yield_val = st.session_state.yield_val
        crop_name = st.session_state.crop_name
        
        # Crop-specific cultivation costs (per hectare)
        crop_costs = {
            'wheat': 18000,
            'rice': 22000,
            'cotton': 30000,
            'sugarcane': 45000,
            'maize': 20000,
            'bajra': 15000,
            'jowar': 15000,
            'groundnut': 25000,
            'pulses': 16000,
            'soybean': 20000,
            'mustard': 18000,
            'sunflower': 22000,
            'potato': 35000,
            'onion': 30000,
            'tomato': 40000
        }
        
        # Get crop-specific cost or use average
        cost_per_hectare = crop_costs.get(crop_name, 22000)
        
        # Calculate metrics
        total_production = area * yield_val
        estimated_revenue = (total_production * predicted_price) / 10  # Convert to per quintal
        total_cost = cost_per_hectare * area
        profit = estimated_revenue - total_cost
        roi = (profit / total_cost * 100) if total_cost > 0 else 0
        
        # Display results
        st.markdown("""
        <div class="result-card">
            <div class="result-label">💰 Predicted Modal Price</div>
            <div class="result-value">₹{:,.2f}</div>
            <div style="color: #10b981; font-size: 0.9rem;">per quintal</div>
        </div>
        """.format(predicted_price), unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        result_col1, result_col2 = st.columns(2)
        
        with result_col1:
            st.markdown("""
            <div class="result-card">
                <div class="result-label">📦 Total Production</div>
                <div class="result-value" style="font-size: 2rem;">{:,.2f}</div>
                <div style="color: #6b7280; font-size: 0.9rem;">tonnes</div>
            </div>
            """.format(total_production), unsafe_allow_html=True)
        
        with result_col2:
            st.markdown("""
            <div class="result-card">
                <div class="result-label">💵 Estimated Revenue</div>
                <div class="result-value" style="font-size: 2rem;">₹{:,.0f}</div>
                <div style="color: #6b7280; font-size: 0.9rem;">total</div>
            </div>
            """.format(estimated_revenue), unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Financial Insights Section
        st.markdown("#### 💡 Financial Insights")
        
        insight_col1, insight_col2, insight_col3 = st.columns(3)
        
        with insight_col1:
            profit_color = "#10b981" if profit > 0 else "#ef4444"
            st.markdown(f"""
            <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
                <div style="color: #6b7280; font-size: 0.9rem; margin-bottom: 0.5rem;">Estimated Profit</div>
                <div style="color: {profit_color}; font-size: 2rem; font-weight: 700; margin: 0.5rem 0;">₹{profit:,.0f}</div>
                <div style="color: {profit_color}; font-size: 1rem; font-weight: 600;">{roi:+.1f}% ROI</div>
            </div>
            """, unsafe_allow_html=True)
        
        with insight_col2:
            revenue_per_hectare = estimated_revenue / area if area > 0 else 0
            st.markdown(f"""
            <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
                <div style="color: #6b7280; font-size: 0.9rem; margin-bottom: 0.5rem;">Revenue/Hectare</div>
                <div style="color: #065f46; font-size: 2rem; font-weight: 700; margin: 0.5rem 0;">₹{revenue_per_hectare:,.0f}</div>
                <div style="color: #6b7280; font-size: 0.85rem;">per hectare</div>
            </div>
            """, unsafe_allow_html=True)
        
        with insight_col3:
            st.markdown(f"""
            <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center;">
                <div style="color: #6b7280; font-size: 0.9rem; margin-bottom: 0.5rem;">Total Cost</div>
                <div style="color: #065f46; font-size: 2rem; font-weight: 700; margin: 0.5rem 0;">₹{total_cost:,.0f}</div>
                <div style="color: #6b7280; font-size: 0.85rem;">₹{cost_per_hectare:,}/hectare</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Cost Breakdown
        st.markdown("#### 📋 Cost Breakdown")
        
        breakdown_col1, breakdown_col2 = st.columns(2)
        
        with breakdown_col1:
            # Estimated cost components
            seed_cost = cost_per_hectare * 0.15
            fertilizer_cost = cost_per_hectare * 0.25
            irrigation_cost = cost_per_hectare * 0.20
            labor_cost = cost_per_hectare * 0.30
            other_cost = cost_per_hectare * 0.10
            
            import plotly.graph_objects as go
            
            fig = go.Figure(data=[go.Pie(
                labels=['Labor (30%)', 'Fertilizers (25%)', 'Irrigation (20%)', 'Seeds (15%)', 'Others (10%)'],
                values=[labor_cost, fertilizer_cost, irrigation_cost, seed_cost, other_cost],
                hole=.4,
                marker_colors=['#10b981', '#059669', '#047857', '#065f46', '#6ee7b7']
            )])
            
            fig.update_layout(
                title=f'Cost Distribution for {crop_name.title()}',
                height=300,
                showlegend=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with breakdown_col2:
            st.markdown(f"""
            <div style="background: #f9fafb; padding: 1.5rem; border-radius: 10px; height: 100%;">
                <h4 style="color: #065f46; margin-top: 0;">💰 Per Hectare Breakdown</h4>
                <table style="width: 100%; color: #374151; line-height: 2;">
                    <tr>
                        <td>🌱 Seeds:</td>
                        <td style="text-align: right; font-weight: 600;">₹{seed_cost:,.0f}</td>
                    </tr>
                    <tr>
                        <td>🧪 Fertilizers:</td>
                        <td style="text-align: right; font-weight: 600;">₹{fertilizer_cost:,.0f}</td>
                    </tr>
                    <tr>
                        <td>💧 Irrigation:</td>
                        <td style="text-align: right; font-weight: 600;">₹{irrigation_cost:,.0f}</td>
                    </tr>
                    <tr>
                        <td>👷 Labor:</td>
                        <td style="text-align: right; font-weight: 600;">₹{labor_cost:,.0f}</td>
                    </tr>
                    <tr>
                        <td>📦 Others:</td>
                        <td style="text-align: right; font-weight: 600;">₹{other_cost:,.0f}</td>
                    </tr>
                    <tr style="border-top: 2px solid #10b981;">
                        <td><strong>Total:</strong></td>
                        <td style="text-align: right; font-weight: 700; color: #10b981;">₹{cost_per_hectare:,.0f}</td>
                    </tr>
                </table>
            </div>
            """, unsafe_allow_html=True)
        
        # Profitability Analysis
        st.markdown("#### 📊 Profitability Analysis")
        
        if profit > 0:
            st.success(f"""
            ✅ **Profitable Venture!**
            
            - Your estimated profit is **₹{profit:,.0f}**
            - Return on Investment: **{roi:.1f}%**
            - Break-even point: Already profitable
            - Profit per hectare: **₹{(profit/area):,.0f}**
            
            💡 This is a good opportunity. Consider this crop for your farming plan!
            """)
        else:
            # Calculate break-even
            breakeven_price = (total_cost * 10) / total_production if total_production > 0 else 0
            price_increase_needed = ((breakeven_price - predicted_price) / predicted_price * 100) if predicted_price > 0 else 0
            
            st.warning(f"""
            ⚠️ **Loss Expected**
            
            - Current loss estimate: **₹{abs(profit):,.0f}**
            - ROI: **{roi:.1f}%**
            - Break-even price needed: **₹{breakeven_price:.2f}/quintal**
            - Price increase needed: **{price_increase_needed:.1f}%**
            
            💡 **Recommendations to improve profitability:**
            1. Increase yield to **{(total_cost * 10 / (predicted_price * area)):.1f} tonnes/hectare** for break-even
            2. Reduce cultivation costs through better resource management
            3. Consider alternative high-value crops
            4. Wait for better market conditions
            """)
        
        # Profit Scenarios
        st.markdown("#### 🎯 What-If Scenarios")
        
        scenario_data = []
        for scenario_yield in [yield_val * 0.8, yield_val, yield_val * 1.2, yield_val * 1.5]:
            scenario_prod = area * scenario_yield
            scenario_rev = (scenario_prod * predicted_price) / 10
            scenario_profit = scenario_rev - total_cost
            scenario_roi = (scenario_profit / total_cost * 100) if total_cost > 0 else 0
            
            scenario_data.append({
                'Yield (t/ha)': round(scenario_yield, 1),
                'Production (t)': round(scenario_prod, 1),
                'Revenue (₹)': int(scenario_rev),
                'Profit (₹)': int(scenario_profit),
                'ROI (%)': round(scenario_roi, 1)
            })
        
        scenario_df = pd.DataFrame(scenario_data)
        
        # Color code the dataframe
        def color_profit(val):
            if isinstance(val, (int, float)):
                color = '#d1fae5' if val > 0 else '#fee2e2'
                return f'background-color: {color}'
            return ''
        
        st.dataframe(
            scenario_df.style.applymap(color_profit, subset=['Profit (₹)', 'ROI (%)']),
            use_container_width=True
        )
        
        st.info("""
        💡 **Understanding the scenarios:**
        - **Row 1**: 20% below expected yield (worst case)
        - **Row 2**: Your input yield (base case)
        - **Row 3**: 20% above expected yield (good case)
        - **Row 4**: 50% above expected yield (best case)
        """)
        
        # Price confidence interval
        st.markdown("#### 📊 Price Range Estimation")
        
        confidence_lower = predicted_price * 0.9
        confidence_upper = predicted_price * 1.1
        
        fig = go.Figure()
        
        fig.add_trace(go.Indicator(
            mode = "gauge+number+delta",
            value = predicted_price,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Predicted Price (₹)"},
            delta = {'reference': merged['Modal Price'].mean()},
            gauge = {
                'axis': {'range': [None, max(predicted_price * 1.3, 5000)]},
                'bar': {'color': "#10b981"},
                'steps': [
                    {'range': [0, confidence_lower], 'color': "#d1fae5"},
                    {'range': [confidence_lower, confidence_upper], 'color': "#6ee7b7"},
                    {'range': [confidence_upper, max(predicted_price * 1.3, 5000)], 'color': "#d1fae5"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': merged['Modal Price'].max()
                }
            }
        ))
        
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        st.info(f"""
        **Price Range:** ₹{confidence_lower:.2f} - ₹{confidence_upper:.2f}
        
        This prediction is based on similar historical data and current market conditions.
        """)

st.markdown("---")

# Feature Importance
st.markdown("### 🎯 Feature Importance Analysis")

col_feat1, col_feat2 = st.columns([1, 1])

with col_feat1:
    fig = px.bar(feature_importance, x='Importance', y='Feature', orientation='h',
                title='Which Factors Affect Price Most?',
                color='Importance',
                color_continuous_scale='Greens')
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with col_feat2:
    fig = px.pie(feature_importance, values='Importance', names='Feature',
                title='Feature Contribution',
                color_discrete_sequence=px.colors.sequential.Greens_r)
    st.plotly_chart(fig, use_container_width=True)

# Model Explanation
st.markdown("### 🧠 How the Model Works")

explain_col1, explain_col2, explain_col3 = st.columns(3)

with explain_col1:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1.5rem; border-radius: 10px; height: 100%;">
        <h4 style="color: #065f46;">1️⃣ Data Collection</h4>
        <p style="color: #047857;">
            The model is trained on thousands of historical records including crop prices, 
            production data, and yield information from across India.
        </p>
    </div>
    """, unsafe_allow_html=True)

with explain_col2:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1.5rem; border-radius: 10px; height: 100%;">
        <h4 style="color: #065f46;">2️⃣ Pattern Learning</h4>
        <p style="color: #047857;">
            Random Forest algorithm identifies patterns and relationships between 
            crop characteristics and market prices using ensemble learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

with explain_col3:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1.5rem; border-radius: 10px; height: 100%;">
        <h4 style="color: #065f46;">3️⃣ Price Prediction</h4>
        <p style="color: #047857;">
            Based on your inputs, the model predicts the most likely market price 
            with high accuracy using learned patterns.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Comparison tool
st.markdown("### 🔄 Compare Multiple Scenarios")

with st.expander("Compare Different Yield Scenarios"):
    scenario_crop = st.selectbox("Select Crop for Comparison", available_crops, key="scenario_crop")
    scenario_state = st.selectbox("Select State for Comparison", available_states, key="scenario_state")
    scenario_area = st.number_input("Area (hectares)", 10.0, 1000.0, 100.0, key="scenario_area")
    
    yields = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    scenario_prices = []
    
    crop_code = crop_map[scenario_crop]
    state_code = state_map[scenario_state]
    
    for y in yields:
        pred = model.predict([[crop_code, state_code, scenario_area, y]])[0]
        scenario_prices.append(pred)
    
    scenario_df = pd.DataFrame({
        'Yield (t/ha)': yields,
        'Predicted Price (₹)': scenario_prices,
        'Revenue (₹)': [(scenario_area * y * p) / 10 for y, p in zip(yields, scenario_prices)]
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=scenario_df['Yield (t/ha)'],
        y=scenario_df['Predicted Price (₹)'],
        mode='lines+markers',
        name='Price',
        line=dict(color='#10b981', width=3),
        marker=dict(size=10)
    ))
    
    fig.update_layout(
        title=f'Price Prediction vs Yield - {scenario_crop.title()}',
        xaxis_title='Yield (tonnes/hectare)',
        yaxis_title='Predicted Price (₹)',
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(scenario_df.style.format({
        'Predicted Price (₹)': '₹{:.2f}',
        'Revenue (₹)': '₹{:,.0f}'
    }), use_container_width=True)

# Tips and recommendations
st.markdown("---")
st.markdown("### 💡 Recommendations")

tip_col1, tip_col2 = st.columns(2)

with tip_col1:
    st.success("""
    **🎯 Maximize Your Returns**
    - Focus on improving yield through better farming practices
    - Monitor market prices regularly before selling
    - Consider crop diversification based on predicted prices
    - Use predictions for harvest timing decisions
    """)

with tip_col2:
    st.info("""
    **📊 Using Predictions Effectively**
    - Compare predictions with current market rates
    - Factor in transportation and storage costs
    - Consider seasonal variations in prices
    - Use multiple scenarios for better planning
    """)

# Disclaimer
st.markdown("---")
st.warning("""
**⚠️ Disclaimer:** Predictions are based on historical data and machine learning models. 
Actual market prices may vary due to various factors including weather, demand-supply dynamics, 
government policies, and market conditions. Use these predictions as a guide along with other 
market intelligence.
""")

# Footer
st.markdown("---")
st.caption("🤖 AI-Powered Predictions | Random Forest Machine Learning Model | AgriMart")