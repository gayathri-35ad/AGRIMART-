import streamlit as st
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Blog & News - AgriMart", page_icon="📰", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .blog-header {
        background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .blog-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-left: 4px solid #10b981;
        height: 100%;
    }
    
    .blog-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 16px rgba(16, 185, 129, 0.2);
    }
    
    .blog-category {
        display: inline-block;
        background: #10b981;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .blog-title {
        color: #065f46;
        font-size: 1.4rem;
        font-weight: 700;
        margin: 0.5rem 0;
    }
    
    .blog-meta {
        color: #6b7280;
        font-size: 0.9rem;
        margin: 0.5rem 0;
    }
    
    .blog-excerpt {
        color: #374151;
        line-height: 1.6;
        margin: 1rem 0;
    }
    
    .read-more {
        color: #10b981;
        font-weight: 600;
        text-decoration: none;
    }
    
    .featured-card {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        border: 2px solid #10b981;
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Blog data
blog_posts = [
    {
        "category": "Farming Tips",
        "title": "10 Essential Tips for Maximizing Wheat Yield This Season",
        "author": "Dr. Rajesh Kumar",
        "date": datetime.now() - timedelta(days=2),
        "image": "🌾",
        "excerpt": "Discover proven techniques to boost your wheat production. From soil preparation to harvest timing, learn the secrets of successful wheat farming that can increase your yield by up to 30%.",
        "tags": ["Wheat", "Yield", "Tips"],
        "read_time": "5 min read"
    },
    {
        "category": "Market Trends",
        "title": "Cotton Prices Expected to Rise: What Farmers Need to Know",
        "author": "Priya Sharma",
        "date": datetime.now() - timedelta(days=5),
        "image": "📈",
        "excerpt": "Market analysis shows promising trends for cotton farmers. Global demand is increasing while production faces challenges. Here's how you can capitalize on this opportunity.",
        "tags": ["Cotton", "Prices", "Market"],
        "read_time": "7 min read"
    },
    {
        "category": "Sustainability",
        "title": "Transitioning to Organic Farming: A Complete Guide",
        "author": "Amit Patel",
        "date": datetime.now() - timedelta(days=7),
        "image": "🌱",
        "excerpt": "Organic farming is not just environmentally friendly but also profitable. Learn about the certification process, organic inputs, and how to successfully transition from conventional farming.",
        "tags": ["Organic", "Sustainable", "Certification"],
        "read_time": "10 min read"
    },
    {
        "category": "Technology",
        "title": "Precision Agriculture: How AI is Revolutionizing Farming",
        "author": "Dr. Suresh Iyer",
        "date": datetime.now() - timedelta(days=10),
        "image": "🤖",
        "excerpt": "Artificial Intelligence and IoT sensors are transforming traditional farming. Discover how precision agriculture can help you save water, reduce costs, and increase productivity.",
        "tags": ["AI", "Technology", "Innovation"],
        "read_time": "8 min read"
    },
    {
        "category": "Farming Tips",
        "title": "Water Conservation Techniques for Sustainable Agriculture",
        "author": "Lakshmi Reddy",
        "date": datetime.now() - timedelta(days=12),
        "image": "💧",
        "excerpt": "With water scarcity becoming a major concern, learn effective irrigation methods like drip irrigation, rainwater harvesting, and mulching to conserve water while maintaining crop health.",
        "tags": ["Water", "Conservation", "Irrigation"],
        "read_time": "6 min read"
    },
    {
        "category": "Market Trends",
        "title": "Rice Export Opportunities: Navigating International Markets",
        "author": "Karthik Venkat",
        "date": datetime.now() - timedelta(days=15),
        "image": "🌍",
        "excerpt": "India is a major rice exporter. Learn about export procedures, quality standards, and how to tap into international markets for better prices and increased profitability.",
        "tags": ["Rice", "Export", "International"],
        "read_time": "9 min read"
    },
    {
        "category": "Sustainability",
        "title": "Composting 101: Turn Farm Waste into Black Gold",
        "author": "Meena Singh",
        "date": datetime.now() - timedelta(days=18),
        "image": "♻️",
        "excerpt": "Learn how to convert agricultural waste into nutrient-rich compost. This guide covers composting methods, best practices, and how compost can improve soil health and reduce fertilizer costs.",
        "tags": ["Compost", "Waste Management", "Soil Health"],
        "read_time": "7 min read"
    },
    {
        "category": "Farming Tips",
        "title": "Integrated Pest Management: Reduce Chemical Use by 50%",
        "author": "Dr. Anil Deshmukh",
        "date": datetime.now() - timedelta(days=20),
        "image": "🐛",
        "excerpt": "IPM combines biological, cultural, and chemical methods for effective pest control. Reduce dependency on harmful pesticides while protecting your crops and increasing profits.",
        "tags": ["IPM", "Pest Control", "Organic"],
        "read_time": "8 min read"
    },
    {
        "category": "Market Trends",
        "title": "Government Schemes 2025: New Support for Farmers",
        "author": "Rahul Verma",
        "date": datetime.now() - timedelta(days=3),
        "image": "🏛️",
        "excerpt": "Comprehensive overview of new and existing government schemes including PM-KISAN, crop insurance, subsidies, and loan programs. Learn how to apply and benefit from these initiatives.",
        "tags": ["Government", "Schemes", "Support"],
        "read_time": "6 min read"
    }
]

# Header
st.markdown("""
<div class="blog-header">
    <h1>📰 Agricultural News & Insights</h1>
    <p>Stay updated with the latest farming tips, market trends, and sustainable practices</p>
</div>
""", unsafe_allow_html=True)

# Featured article
featured_post = blog_posts[0]
st.markdown("### 🌟 Featured Article")

st.markdown(f"""
<div class="featured-card">
    <span class="blog-category">{featured_post['category']}</span>
    <h2 style="color: #065f46; margin: 1rem 0;">{featured_post['image']} {featured_post['title']}</h2>
    <div class="blog-meta">
        ✍️ {featured_post['author']} | 📅 {featured_post['date'].strftime('%B %d, %Y')} | ⏱️ {featured_post['read_time']}
    </div>
    <p style="font-size: 1.1rem; color: #374151; margin: 1rem 0; line-height: 1.7;">
        {featured_post['excerpt']}
    </p>
    <div style="margin-top: 1rem;">
        {''.join([f'<span style="background: #d1fae5; color: #065f46; padding: 0.3rem 0.8rem; border-radius: 12px; margin-right: 0.5rem; font-size: 0.85rem;">#{tag}</span>' for tag in featured_post['tags']])}
    </div>
</div>
""", unsafe_allow_html=True)

if st.button("📖 Read Full Article", key="featured"):
    st.info("Full article content would be displayed here. This is a demo version.")

st.markdown("---")

# Filter and search
st.markdown("### 🔍 Find Articles")
filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    categories = ["All Categories"] + list(set([post['category'] for post in blog_posts]))
    selected_category = st.selectbox("Category", categories)

with filter_col2:
    all_tags = set()
    for post in blog_posts:
        all_tags.update(post['tags'])
    selected_tag = st.selectbox("Tag", ["All Tags"] + sorted(list(all_tags)))

with filter_col3:
    search_query = st.text_input("🔍 Search articles", placeholder="Enter keywords...")

# Filter posts
filtered_posts = blog_posts.copy()

if selected_category != "All Categories":
    filtered_posts = [post for post in filtered_posts if post['category'] == selected_category]

if selected_tag != "All Tags":
    filtered_posts = [post for post in filtered_posts if selected_tag in post['tags']]

if search_query:
    filtered_posts = [post for post in filtered_posts 
                     if search_query.lower() in post['title'].lower() 
                     or search_query.lower() in post['excerpt'].lower()]

st.markdown("---")

# Display posts in grid
st.markdown(f"### 📚 Latest Articles ({len(filtered_posts)} articles)")

# Create rows of 3 cards each
for i in range(0, len(filtered_posts), 3):
    cols = st.columns(3)
    
    for j in range(3):
        if i + j < len(filtered_posts):
            post = filtered_posts[i + j]
            
            with cols[j]:
                st.markdown(f"""
                <div class="blog-card">
                    <span class="blog-category">{post['category']}</span>
                    <div style="font-size: 3rem; text-align: center; margin: 1rem 0;">
                        {post['image']}
                    </div>
                    <div class="blog-title">{post['title']}</div>
                    <div class="blog-meta">
                        ✍️ {post['author']}<br>
                        📅 {post['date'].strftime('%b %d, %Y')} | ⏱️ {post['read_time']}
                    </div>
                    <div class="blog-excerpt">
                        {post['excerpt'][:120]}...
                    </div>
                    <div style="margin-top: 1rem;">
                        {''.join([f'<span style="background: #ecfdf5; color: #047857; padding: 0.2rem 0.6rem; border-radius: 10px; margin-right: 0.3rem; font-size: 0.75rem;">#{tag}</span>' for tag in post['tags'][:2]])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("📖 Read More", key=f"read_{i}_{j}", use_container_width=True):
                    st.info(f"Full article: {post['title']}\n\nThis is a demo. Full content would be displayed here.")

st.markdown("---")

# Categories section
st.markdown("### 📑 Browse by Category")

cat_col1, cat_col2, cat_col3 = st.columns(3)

with cat_col1:
    farming_count = len([p for p in blog_posts if p['category'] == "Farming Tips"])
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%); padding: 1.5rem; border-radius: 10px; text-align: center; border: 2px solid #10b981;">
        <div style="font-size: 2.5rem;">🌾</div>
        <h3 style="color: #065f46; margin: 0.5rem 0;">Farming Tips</h3>
        <p style="color: #6b7280; margin: 0;">{farming_count} Articles</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View All", key="farming_tips", use_container_width=True):
        st.info("Filtering by Farming Tips...")

with cat_col2:
    market_count = len([p for p in blog_posts if p['category'] == "Market Trends"])
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); padding: 1.5rem; border-radius: 10px; text-align: center; border: 2px solid #f59e0b;">
        <div style="font-size: 2.5rem;">📈</div>
        <h3 style="color: #92400e; margin: 0.5rem 0;">Market Trends</h3>
        <p style="color: #6b7280; margin: 0;">{market_count} Articles</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View All", key="market_trends", use_container_width=True):
        st.info("Filtering by Market Trends...")

with cat_col3:
    sustain_count = len([p for p in blog_posts if p['category'] == "Sustainability"])
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); padding: 1.5rem; border-radius: 10px; text-align: center; border: 2px solid #3b82f6;">
        <div style="font-size: 2.5rem;">🌱</div>
        <h3 style="color: #1e40af; margin: 0.5rem 0;">Sustainability</h3>
        <p style="color: #6b7280; margin: 0;">{sustain_count} Articles</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View All", key="sustainability", use_container_width=True):
        st.info("Filtering by Sustainability...")

st.markdown("---")

# Newsletter subscription
st.markdown("### 📧 Subscribe to Our Newsletter")

newsletter_col1, newsletter_col2 = st.columns([2, 1])

with newsletter_col1:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #065f46 0%, #047857 100%); padding: 2rem; border-radius: 10px; color: white;">
        <h3 style="margin-top: 0;">Stay Updated with Agricultural Insights</h3>
        <p>Get the latest farming tips, market trends, and exclusive content delivered to your inbox weekly.</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("newsletter_form"):
        email = st.text_input("Email Address", placeholder="your.email@example.com")
        interests = st.multiselect("Interests", 
                                  ["Farming Tips", "Market Trends", "Sustainability", 
                                   "Technology", "Government Schemes"])
        
        subscribe_button = st.form_submit_button("🔔 Subscribe Now", use_container_width=True)
        
        if subscribe_button:
            if email:
                st.success("✅ Thank you for subscribing! You'll receive our next newsletter soon.")
            else:
                st.error("Please enter a valid email address.")

with newsletter_col2:
    st.markdown("""
    <div style="background: #ecfdf5; padding: 1.5rem; border-radius: 10px; height: 100%;">
        <h4 style="color: #065f46;">Why Subscribe?</h4>
        <ul style="color: #047857;">
            <li>Weekly farming tips</li>
            <li>Market price alerts</li>
            <li>Expert advice</li>
            <li>Exclusive content</li>
            <li>Event notifications</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Popular tags
st.markdown("### 🏷️ Popular Topics")

all_tags_list = []
for post in blog_posts:
    all_tags_list.extend(post['tags'])

from collections import Counter
tag_counts = Counter(all_tags_list)
popular_tags = tag_counts.most_common(10)

tag_html = '<div style="margin: 1rem 0;">'
for tag, count in popular_tags:
    size = 1 + (count / max(tag_counts.values())) * 1.5
    tag_html += f'<span style="background: #ecfdf5; color: #065f46; padding: 0.4rem 1rem; border-radius: 20px; margin: 0.3rem; display: inline-block; font-size: {size}rem; border: 2px solid #10b981;">#{tag} ({count})</span>'
tag_html += '</div>'

st.markdown(tag_html, unsafe_allow_html=True)

st.markdown("---")

# Recent updates
st.markdown("### 🔥 Trending Now")

trending_col1, trending_col2 = st.columns(2)

with trending_col1:
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #f59e0b;">
        <h4 style="color: #92400e;">🔥 Most Read This Week</h4>
        <ol style="color: #374151; line-height: 2;">
            <li>10 Essential Tips for Maximizing Wheat Yield</li>
            <li>Cotton Prices Expected to Rise</li>
            <li>Precision Agriculture Revolution</li>
            <li>Government Schemes 2025</li>
            <li>Water Conservation Techniques</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

with trending_col2:
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #10b981;">
        <h4 style="color: #065f46;">⭐ Editor's Pick</h4>
        <ul style="color: #374151; line-height: 2; list-style: none; padding: 0;">
            <li>🌾 Transitioning to Organic Farming</li>
            <li>💧 Smart Irrigation Systems</li>
            <li>📈 Export Opportunities for Farmers</li>
            <li>🤖 AI in Agriculture</li>
            <li>♻️ Sustainable Farming Practices</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("📰 AgriMart Blog | Updated Daily with Fresh Agricultural Content")