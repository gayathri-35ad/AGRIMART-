import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Data Visualization - AgriMart", page_icon="📊", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .viz-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .chart-container {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_all_data():
    try:
        prices = pd.read_csv(r"C:\Users\admin\Desktop\website\data\cropPrices_with_year (1) 1.csv")
        production = pd.read_csv(r"C:\Users\admin\Desktop\website\data\India Agriculture Crop Production.csv")
        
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
        
        return merged, prices, production
    except Exception as e:
        # Generate sample data
        crops = ['wheat', 'rice', 'cotton', 'sugarcane', 'maize', 'bajra', 'pulses', 'groundnut']
        states = ['punjab', 'haryana', 'uttar pradesh', 'maharashtra', 'karnataka', 'tamil nadu']
        
        data = []
        for crop in crops:
            for state in states:
                for year in range(2018, 2025):
                    data.append({
                        'Crop': crop,
                        'State': state,
                        'Year': year,
                        'Area': 1000 + hash(crop + state) % 5000,
                        'Production': 3000 + hash(crop + state + str(year)) % 15000,
                        'Yield': 2 + (hash(crop) % 3),
                        'Modal Price': 1500 + (year - 2018) * 200 + hash(crop) % 500
                    })
        merged = pd.DataFrame(data)
        return merged, merged.copy(), merged.copy()

merged, prices, production = load_all_data()

# Header
st.markdown("""
<div class="viz-header">
    <h1>📊 Agricultural Data Visualization</h1>
    <p>Interactive charts and comprehensive insights into crop production and pricing</p>
</div>
""", unsafe_allow_html=True)

# Control Panel
st.markdown("### 🎛️ Visualization Controls")
control_col1, control_col2, control_col3 = st.columns(3)

with control_col1:
    available_crops = sorted(merged['Crop'].unique())
    selected_crops = st.multiselect("Select Crops", available_crops, default=[available_crops[0]] if len(available_crops) > 0 else [])

with control_col2:
    available_states = sorted(merged['State'].unique())
    selected_states = st.multiselect("Select States", available_states, default=[available_states[0]] if len(available_states) > 0 else [])

with control_col3:
    available_years = sorted(merged['Year'].unique())
    if len(available_years) > 1:
        year_range = st.slider("Year Range", 
                              int(min(available_years)), 
                              int(max(available_years)),
                              (int(min(available_years)), int(max(available_years))))
    else:
        year_range = (int(available_years[0]), int(available_years[0]))

# Filter data
filtered_data = merged[
    (merged['Crop'].isin(selected_crops if selected_crops else available_crops)) &
    (merged['State'].isin(selected_states if selected_states else available_states)) &
    (merged['Year'] >= year_range[0]) &
    (merged['Year'] <= year_range[1])
]

st.markdown("---")

# Tabs for different visualizations
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📈 Historical Trends",
    "🗺️ Geographic Analysis", 
    "🌱 Production Insights",
    "💹 Yield Analysis",
    "📊 Comparative Analysis",
    "🎯 Advanced Charts"
])

with tab1:
    st.subheader("Historical Price and Production Trends")
    
    if len(filtered_data) > 0:
        trend_col1, trend_col2 = st.columns(2)
        
        with trend_col1:
            # Price trend over years
            price_trend = filtered_data.groupby(['Year', 'Crop'])['Modal Price'].mean().reset_index()
            
            fig = px.line(price_trend, x='Year', y='Modal Price', color='Crop',
                         title='Price Trends Over Time',
                         markers=True)
            fig.update_traces(line=dict(width=3))
            fig.update_layout(hovermode='x unified', height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with trend_col2:
            # Production trend over years
            prod_trend = filtered_data.groupby(['Year', 'Crop'])['Production'].sum().reset_index()
            
            fig = px.area(prod_trend, x='Year', y='Production', color='Crop',
                         title='Production Trends Over Time')
            fig.update_layout(hovermode='x unified', height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Combined trend
        st.subheader("Multi-Metric Timeline")
        
        timeline_data = filtered_data.groupby('Year').agg({
            'Modal Price': 'mean',
            'Production': 'sum',
            'Yield': 'mean'
        }).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=timeline_data['Year'],
            y=timeline_data['Modal Price'],
            name='Avg Price',
            yaxis='y',
            line=dict(color='#10b981', width=3)
        ))
        
        fig.add_trace(go.Scatter(
            x=timeline_data['Year'],
            y=timeline_data['Production'],
            name='Total Production',
            yaxis='y2',
            line=dict(color='#f59e0b', width=3)
        ))
        
        fig.update_layout(
            title='Price vs Production Timeline',
            xaxis=dict(title='Year'),
            yaxis=dict(title='Average Price (₹)', side='left'),
            yaxis2=dict(title='Total Production (tonnes)', side='right', overlaying='y'),
            hovermode='x unified',
            height=450
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for the selected filters. Please adjust your selection.")

with tab2:
    st.subheader("Geographic Distribution Analysis")
    
    if len(filtered_data) > 0:
        geo_col1, geo_col2 = st.columns(2)
        
        with geo_col1:
            # State-wise production
            state_prod = filtered_data.groupby('State')['Production'].sum().reset_index()
            state_prod = state_prod.sort_values('Production', ascending=False)
            
            fig = px.bar(state_prod, x='State', y='Production',
                        title='Total Production by State',
                        color='Production',
                        color_continuous_scale='Greens')
            fig.update_layout(xaxis_tickangle=-45, height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with geo_col2:
            # State-wise average price
            state_price = filtered_data.groupby('State')['Modal Price'].mean().reset_index()
            state_price = state_price.sort_values('Modal Price', ascending=False)
            
            fig = px.bar(state_price, x='State', y='Modal Price',
                        title='Average Price by State',
                        color='Modal Price',
                        color_continuous_scale='Viridis')
            fig.update_layout(xaxis_tickangle=-45, height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Heatmap
        st.subheader("Production Heatmap - Crop vs State")
        
        if len(filtered_data) > 0:
            pivot_prod = filtered_data.pivot_table(
                values='Production',
                index='Crop',
                columns='State',
                aggfunc='sum'
            ).fillna(0)
            
            fig = px.imshow(pivot_prod,
                           labels=dict(x="State", y="Crop", color="Production"),
                           color_continuous_scale='Greens',
                           aspect='auto')
            fig.update_xaxes(tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for geographic analysis.")

with tab3:
    st.subheader("Production and Area Analysis")
    
    if len(filtered_data) > 0:
        prod_col1, prod_col2 = st.columns(2)
        
        with prod_col1:
            # Top producing crops
            top_crops = filtered_data.groupby('Crop')['Production'].sum().nlargest(10).reset_index()
            
            fig = px.pie(top_crops, values='Production', names='Crop',
                        title='Top 10 Crops by Production',
                        color_discrete_sequence=px.colors.sequential.Greens_r)
            fig.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig, use_container_width=True)
        
        with prod_col2:
            # Area distribution
            area_dist = filtered_data.groupby('Crop')['Area'].sum().nlargest(10).reset_index()
            
            fig = px.pie(area_dist, values='Area', names='Crop',
                        title='Top 10 Crops by Cultivation Area',
                        color_discrete_sequence=px.colors.sequential.Emrld_r)
            fig.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig, use_container_width=True)
        
        # Production efficiency
        st.subheader("Production Efficiency (Production per Hectare)")
        
        efficiency = filtered_data.copy()
        efficiency['Efficiency'] = efficiency['Production'] / efficiency['Area']
        eff_data = efficiency.groupby('Crop')['Efficiency'].mean().nlargest(10).reset_index()
        
        fig = px.bar(eff_data, x='Efficiency', y='Crop', orientation='h',
                    title='Most Efficient Crops (Production/Area)',
                    color='Efficiency',
                    color_continuous_scale='Greens')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for production analysis.")

with tab4:
    st.subheader("Yield Analysis and Correlations")
    
    if len(filtered_data) > 0:
        yield_col1, yield_col2 = st.columns(2)
        
        with yield_col1:
            # Yield vs Price scatter
            fig = px.scatter(filtered_data, x='Yield', y='Modal Price',
                            color='Crop', size='Area',
                            title='Yield vs Price Correlation',
                            hover_data=['State', 'Year'])
            fig.update_traces(marker=dict(line=dict(width=1, color='DarkSlateGrey')))
            st.plotly_chart(fig, use_container_width=True)
        
        with yield_col2:
            # Average yield by crop
            avg_yield = filtered_data.groupby('Crop')['Yield'].mean().nlargest(10).reset_index()
            
            fig = px.bar(avg_yield, x='Crop', y='Yield',
                        title='Average Yield by Crop',
                        color='Yield',
                        color_continuous_scale='Greens')
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        
        # Correlation heatmap
        st.subheader("Correlation Matrix")
        
        corr_data = filtered_data[['Area', 'Production', 'Yield', 'Modal Price']].corr()
        
        fig = px.imshow(corr_data,
                       labels=dict(color="Correlation"),
                       x=corr_data.columns,
                       y=corr_data.columns,
                       color_continuous_scale='RdYlGn',
                       aspect='auto',
                       text_auto='.2f')
        fig.update_layout(title='Correlation Between Metrics')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for yield analysis.")

with tab5:
    st.subheader("Comparative Analysis")
    
    # Crop comparison
    st.markdown("#### Compare Multiple Crops")
    
    if len(selected_crops) >= 2:
        comparison = filtered_data[filtered_data['Crop'].isin(selected_crops)]
        
        metrics = ['Modal Price', 'Production', 'Yield', 'Area']
        metric_to_compare = st.selectbox("Select Metric to Compare", metrics)
        
        comp_data = comparison.groupby('Crop')[metric_to_compare].mean().reset_index()
        
        fig = px.bar(comp_data, x='Crop', y=metric_to_compare,
                    title=f'{metric_to_compare} Comparison',
                    color=metric_to_compare,
                    color_continuous_scale='Greens')
        st.plotly_chart(fig, use_container_width=True)
        
        # Side by side comparison
        st.markdown("#### Detailed Metrics Comparison")
        
        comparison_summary = comparison.groupby('Crop').agg({
            'Modal Price': 'mean',
            'Production': 'sum',
            'Yield': 'mean',
            'Area': 'sum'
        }).round(2)
        
        comparison_summary.columns = ['Avg Price (₹)', 'Total Production', 'Avg Yield', 'Total Area']
        st.dataframe(comparison_summary, use_container_width=True)
    else:
        st.info("Please select at least 2 crops from the controls above to see comparisons")
    
    # State comparison
    st.markdown("#### Compare States")
    
    if len(selected_states) >= 2:
        state_comp = filtered_data[filtered_data['State'].isin(selected_states)]
        
        state_metrics = state_comp.groupby('State').agg({
            'Modal Price': 'mean',
            'Production': 'sum',
            'Yield': 'mean'
        }).reset_index()
        
        fig = go.Figure()
        
        for metric in ['Modal Price', 'Production', 'Yield']:
            fig.add_trace(go.Bar(
                name=metric,
                x=state_metrics['State'],
                y=state_metrics[metric],
                text=state_metrics[metric].round(2),
                textposition='auto'
            ))
        
        fig.update_layout(
            title='Multi-Metric State Comparison',
            barmode='group',
            xaxis_tickangle=-45,
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Please select at least 2 states from the controls above")

with tab6:
    st.subheader("Advanced Visualization")
    
    if len(filtered_data) > 0:
        adv_col1, adv_col2 = st.columns(2)
        
        with adv_col1:
            # Sunburst chart
            sunburst_data = filtered_data.groupby(['State', 'Crop'])['Production'].sum().reset_index()
            
            fig = px.sunburst(sunburst_data, path=['State', 'Crop'], values='Production',
                             title='Production Distribution (Sunburst)',
                             color='Production',
                             color_continuous_scale='Greens')
            st.plotly_chart(fig, use_container_width=True)
        
        with adv_col2:
            # Treemap
            treemap_data = filtered_data.groupby(['Crop', 'State'])['Modal Price'].mean().reset_index()
            
            fig = px.treemap(treemap_data, path=['Crop', 'State'], values='Modal Price',
                            title='Price Distribution (Treemap)',
                            color='Modal Price',
                            color_continuous_scale='Viridis')
            st.plotly_chart(fig, use_container_width=True)
        
        # Bubble chart
        st.subheader("Multi-Dimensional Bubble Chart")
        
        bubble_data = filtered_data.groupby(['Crop', 'State']).agg({
            'Modal Price': 'mean',
            'Production': 'sum',
            'Area': 'sum',
            'Yield': 'mean'
        }).reset_index()
        
        fig = px.scatter(bubble_data, x='Area', y='Production',
                        size='Modal Price', color='Yield',
                        hover_name='Crop',
                        title='Production vs Area (Size: Price, Color: Yield)',
                        color_continuous_scale='Greens')
        st.plotly_chart(fig, use_container_width=True)
        
        # Box plot distribution
        st.subheader("Price Distribution by Crop")
        
        fig = px.box(filtered_data, x='Crop', y='Modal Price',
                    color='Crop',
                    title='Price Variation Analysis')
        fig.update_layout(xaxis_tickangle=-45, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for advanced visualizations.")

# Data Summary
st.markdown("---")
st.markdown("### 📈 Data Summary")

summary_col1, summary_col2, summary_col3, summary_col4 = st.columns(4)

with summary_col1:
    st.metric("Total Records", f"{len(filtered_data):,}")

with summary_col2:
    st.metric("Crops Analyzed", len(filtered_data['Crop'].unique()))

with summary_col3:
    st.metric("States Covered", len(filtered_data['State'].unique()))

with summary_col4:
    st.metric("Years of Data", len(filtered_data['Year'].unique()))

# Footer
st.markdown("---")
st.caption("📊 Interactive visualizations powered by Plotly | AgriMart Analytics")