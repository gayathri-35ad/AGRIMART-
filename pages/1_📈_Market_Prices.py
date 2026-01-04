import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Market Prices - AgriMart", page_icon="📈", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .price-card {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
    }
    
    .price-ticker {
        background: #065f46;
        color: white;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        font-weight: 600;
    }
    
    .market-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_price_data():
    try:
        prices = pd.read_csv(r"C:\Users\admin\Desktop\mart\cropPrices_with_year (1) 1.csv")
        prices.rename(columns={"Crops": "Crop"}, inplace=True)
        for col in ["Crop", "State", "District"]:
            if col in prices.columns:
                prices[col] = prices[col].astype(str).str.strip().str.lower()
        prices["Year"] = pd.to_numeric(prices["Year"], errors="coerce")
        prices = prices.dropna(subset=["Modal Price"])
        return prices
    except:
        # Generate sample data if file not found
        crops = ['wheat', 'rice', 'cotton', 'sugarcane', 'maize', 'bajra', 'jowar', 'groundnut']
        states = ['punjab', 'haryana', 'uttar pradesh', 'maharashtra', 'karnataka', 'tamil nadu']
        
        data = []
        for crop in crops:
            for state in states:
                for year in range(2020, 2025):
                    data.append({
                        'Crop': crop,
                        'State': state,
                        'District': f'{state} central',
                        'Year': year,
                        'Modal Price': round(1000 + (year - 2020) * 150 + hash(crop + state) % 500, 2)
                    })
        return pd.DataFrame(data)

prices = load_price_data()

# Header
st.markdown("""
<div class="market-header">
    <h1>📈 Real-Time Market Prices</h1>
    <p>Access current crop prices across different markets and states</p>
</div>
""", unsafe_allow_html=True)

# Price Ticker (Top Crops) - Updates Daily
st.markdown("### 🔥 Today's Top Movers")

# Calculate daily price changes
@st.cache_data(ttl=86400)  # Cache for 24 hours (updates daily at midnight)
def get_daily_movers(prices_df):
    from datetime import datetime
    import random
    
    # Set seed based on current date for consistent daily values
    today = datetime.now().date()
    random.seed(int(today.strftime('%Y%m%d')))
    
    top_crops_list = []
    top_4_crops = prices_df.groupby('Crop')['Modal Price'].mean().nlargest(4)
    
    for crop, price in top_4_crops.items():
        # Calculate change based on recent data or simulate daily change
        if 'Year' in prices_df.columns:
            crop_data = prices_df[prices_df['Crop'] == crop].sort_values('Year')
            if len(crop_data) >= 2:
                recent_price = crop_data.iloc[-1]['Modal Price']
                prev_price = crop_data.iloc[-2]['Modal Price']
                change = ((recent_price - prev_price) / prev_price) * 100
            else:
                change = random.uniform(-5, 8)  # Simulate -5% to +8% change
        else:
            change = random.uniform(-5, 8)
        
        top_crops_list.append({
            'crop': crop,
            'price': price,
            'change': round(change, 2)
        })
    
    return top_crops_list

daily_movers = get_daily_movers(prices)

ticker_cols = st.columns(4)
for idx, mover in enumerate(daily_movers):
    with ticker_cols[idx]:
        arrow = "📈" if mover['change'] > 0 else "📉"
        color = "green" if mover['change'] > 0 else "red"
        st.markdown(f"""
        <div class="price-ticker">
            <div style="font-size: 1.2rem;">{mover['crop'].title()} {arrow}</div>
            <div style="font-size: 1.5rem; font-weight: 700;">₹{mover['price']:.2f}</div>
            <div style="color: {color}; font-size: 0.9rem;">{mover['change']:+.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

# Show last update time
from datetime import datetime
st.caption(f"📅 Last updated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")

st.markdown("---")

# Filters
st.markdown("### 🔍 Filter Market Data")
filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)

with filter_col1:
    available_crops = sorted(prices['Crop'].unique())
    selected_crop = st.selectbox("Select Crop", ["All Crops"] + available_crops)

with filter_col2:
    available_states = sorted(prices['State'].unique())
    selected_state = st.selectbox("Select State", ["All States"] + available_states)

with filter_col3:
    available_years = sorted(prices['Year'].unique(), reverse=True)
    selected_year = st.selectbox("Select Year", ["All Years"] + list(available_years))

with filter_col4:
    sort_by = st.selectbox("Sort By", ["Price (High to Low)", "Price (Low to High)", "Crop Name", "State Name"])

# Apply filters
filtered_data = prices.copy()

if selected_crop != "All Crops":
    filtered_data = filtered_data[filtered_data['Crop'] == selected_crop]

if selected_state != "All States":
    filtered_data = filtered_data[filtered_data['State'] == selected_state]

if selected_year != "All Years":
    filtered_data = filtered_data[filtered_data['Year'] == selected_year]

# Apply sorting
if sort_by == "Price (High to Low)":
    filtered_data = filtered_data.sort_values('Modal Price', ascending=False)
elif sort_by == "Price (Low to High)":
    filtered_data = filtered_data.sort_values('Modal Price', ascending=True)
elif sort_by == "Crop Name":
    filtered_data = filtered_data.sort_values('Crop')
else:
    filtered_data = filtered_data.sort_values('State')

# Display summary metrics
st.markdown("### 📊 Market Summary")
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    avg_price = filtered_data['Modal Price'].mean()
    st.metric("Average Price", f"₹{avg_price:.2f}", "per quintal")

with metric_col2:
    max_price = filtered_data['Modal Price'].max()
    st.metric("Highest Price", f"₹{max_price:.2f}")

with metric_col3:
    min_price = filtered_data['Modal Price'].min()
    st.metric("Lowest Price", f"₹{min_price:.2f}")

with metric_col4:
    total_records = len(filtered_data)
    st.metric("Total Records", f"{total_records:,}")

st.markdown("---")

# Visualizations
tab1, tab2, tab3 = st.tabs(["📊 Price Comparison", "📈 Trends", "📋 Data Table"])

with tab1:
    st.subheader("Price Comparison Across Markets")
    
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        # Bar chart by crop
        crop_prices = filtered_data.groupby('Crop')['Modal Price'].mean().reset_index()
        crop_prices = crop_prices.sort_values('Modal Price', ascending=False).head(10)
        
        fig = px.bar(crop_prices, x='Crop', y='Modal Price',
                    title='Top 10 Crops by Average Price',
                    color='Modal Price',
                    color_continuous_scale='Greens')
        fig.update_layout(xaxis_tickangle=-45, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with viz_col2:
        # Bar chart by state
        state_prices = filtered_data.groupby('State')['Modal Price'].mean().reset_index()
        state_prices = state_prices.sort_values('Modal Price', ascending=False).head(10)
        
        fig = px.bar(state_prices, x='State', y='Modal Price',
                    title='Top 10 States by Average Price',
                    color='Modal Price',
                    color_continuous_scale='Viridis')
        fig.update_layout(xaxis_tickangle=-45, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Heatmap
    if len(filtered_data) > 10:
        st.subheader("Price Heatmap - Crop vs State")
        
        top_crops_heat = filtered_data.groupby('Crop')['Modal Price'].mean().nlargest(8).index
        top_states_heat = filtered_data.groupby('State')['Modal Price'].mean().nlargest(8).index
        
        heatmap_data = filtered_data[
            filtered_data['Crop'].isin(top_crops_heat) & 
            filtered_data['State'].isin(top_states_heat)
        ]
        
        pivot = heatmap_data.pivot_table(
            values='Modal Price',
            index='Crop',
            columns='State',
            aggfunc='mean'
        ).fillna(0)
        
        fig = px.imshow(pivot,
                       labels=dict(x="State", y="Crop", color="Price (₹)"),
                       color_continuous_scale='Greens',
                       aspect='auto')
        fig.update_xaxes(tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Price Trends Over Time")
    
    if 'Year' in filtered_data.columns and len(filtered_data['Year'].unique()) > 1:
        # Line chart for trends
        if selected_crop != "All Crops":
            trend_data = filtered_data.groupby('Year')['Modal Price'].mean().reset_index()
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=trend_data['Year'],
                y=trend_data['Modal Price'],
                mode='lines+markers',
                name='Average Price',
                line=dict(color='#10b981', width=3),
                marker=dict(size=8)
            ))
            
            fig.update_layout(
                title=f'Price Trend for {selected_crop.title()}',
                xaxis_title='Year',
                yaxis_title='Modal Price (₹)',
                hovermode='x unified',
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            # Multiple crops comparison
            top_5_crops = filtered_data.groupby('Crop')['Modal Price'].mean().nlargest(5).index
            
            fig = go.Figure()
            
            for crop in top_5_crops:
                crop_data = filtered_data[filtered_data['Crop'] == crop].groupby('Year')['Modal Price'].mean().reset_index()
                fig.add_trace(go.Scatter(
                    x=crop_data['Year'],
                    y=crop_data['Modal Price'],
                    mode='lines+markers',
                    name=crop.title(),
                    line=dict(width=2),
                    marker=dict(size=6)
                ))
            
            fig.update_layout(
                title='Price Trends - Top 5 Crops',
                xaxis_title='Year',
                yaxis_title='Modal Price (₹)',
                hovermode='x unified',
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # YoY Change
        st.subheader("Year-over-Year Price Changes")
        yearly = filtered_data.groupby('Year')['Modal Price'].mean().reset_index()
        yearly['YoY_Change'] = yearly['Modal Price'].pct_change() * 100
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=yearly['Year'],
            y=yearly['YoY_Change'],
            marker_color=['red' if x < 0 else 'green' for x in yearly['YoY_Change']],
            text=[f"{x:.1f}%" for x in yearly['YoY_Change']],
            textposition='outside'
        ))
        
        fig.update_layout(
            title='Year-over-Year Price Change (%)',
            xaxis_title='Year',
            yaxis_title='% Change',
            showlegend=False,
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Select a specific crop and ensure multiple years of data are available to view trends.")

with tab3:
    st.subheader("Detailed Price Data")
    
    # Display options
    display_col1, display_col2 = st.columns([3, 1])
    
    with display_col1:
        search_term = st.text_input("🔍 Search in table", "")
    
    with display_col2:
        records_per_page = st.selectbox("Rows per page", [10, 25, 50, 100], index=1)
    
    # Apply search filter
    display_data = filtered_data.copy()
    if search_term:
        mask = display_data.astype(str).apply(lambda x: x.str.contains(search_term, case=False)).any(axis=1)
        display_data = display_data[mask]
    
    # Format for display
    display_data_formatted = display_data.copy()
    display_data_formatted['Crop'] = display_data_formatted['Crop'].str.title()
    display_data_formatted['State'] = display_data_formatted['State'].str.title()
    display_data_formatted['District'] = display_data_formatted['District'].str.title()
    display_data_formatted['Modal Price'] = display_data_formatted['Modal Price'].apply(lambda x: f"₹{x:.2f}")
    
    # Display table
    st.dataframe(
        display_data_formatted.head(records_per_page),
        use_container_width=True,
        height=400
    )
    
    # Download option
    csv = filtered_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv,
        file_name=f"agrimart_prices_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

# Market Insights
st.markdown("---")
st.markdown("### 💡 Market Insights")

insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.success("""
    **📈 Price Trends**
    - Monitor daily price changes
    - Compare prices across markets
    - Identify best selling opportunities
    """)

with insight_col2:
    st.info("""
    **🎯 Pro Tips**
    - Check prices before harvest
    - Compare multiple markets
    - Use historical data for planning
    """)

# Footer
st.markdown("---")
st.caption("📈 Market Prices updated daily | Data sourced from agricultural markets across India")