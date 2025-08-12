import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

# -------------------------------
# Load Data
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("breakup_sentiment_analysis.csv")
    topics_df = pd.read_csv("breakup_topics.csv")
    return df, topics_df

df, topics_df = load_data()
df['post_date'] = pd.to_datetime(df['post_date'], errors='coerce')

# -------------------------------
# Dashboard Config
# -------------------------------
st.set_page_config(page_title="Breakup & Mental Health Dashboard", layout="wide")
st.title("💔 Breakup & Mental Health Trends Dashboard")
st.markdown("### Analyzing Reddit breakup discussions with sentiment and topic modeling")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filter Options")

# Sentiment Filter
sentiment_filter = st.sidebar.multiselect(
    "Select Sentiment",
    options=df['sentiment'].dropna().unique(),
    default=df['sentiment'].dropna().unique()
)

# Date Range Filter
min_date, max_date = df['post_date'].min(), df['post_date'].max()
date_range = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Filter Data
df_filtered = df[
    (df['sentiment'].isin(sentiment_filter)) &
    (df['post_date'] >= pd.to_datetime(date_range[0])) &
    (df['post_date'] <= pd.to_datetime(date_range[1]))
]

# -------------------------------
# KPI Cards - Colored
# -------------------------------
total_posts = len(df_filtered)
positive_pct = (len(df_filtered[df_filtered['sentiment'] == 'Positive']) / total_posts) * 100 if total_posts > 0 else 0
negative_pct = (len(df_filtered[df_filtered['sentiment'] == 'Negative']) / total_posts) * 100 if total_posts > 0 else 0
neutral_pct = (len(df_filtered[df_filtered['sentiment'] == 'Neutral']) / total_posts) * 100 if total_posts > 0 else 0

def kpi_card(color, sentiment, pct, count):
    return f"""
    <div style="background-color:{color};padding:20px;border-radius:10px;text-align:center;color:white;">
        <h3>{sentiment}</h3>
        <h2>{pct:.1f}%</h2>
        <p>{count} posts</p>
    </div>
    """

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(kpi_card("#2ecc71", "😊 Positive", positive_pct, len(df_filtered[df_filtered['sentiment'] == 'Positive'])), unsafe_allow_html=True)
with col2:
    st.markdown(kpi_card("#e74c3c", "😞 Negative", negative_pct, len(df_filtered[df_filtered['sentiment'] == 'Negative'])), unsafe_allow_html=True)
with col3:
    st.markdown(kpi_card("#95a5a6", "😐 Neutral", neutral_pct, len(df_filtered[df_filtered['sentiment'] == 'Neutral'])), unsafe_allow_html=True)

# -------------------------------
# Sentiment Pie Chart + Bar Chart (Side-by-side)
# -------------------------------
sentiment_count = df_filtered['sentiment'].value_counts().reset_index()
sentiment_count.columns = ['Sentiment', 'Count']

col4, col5 = st.columns(2)

with col4:
    st.subheader("🥧 Sentiment Proportion")
    fig_pie = px.pie(
        sentiment_count,
        names='Sentiment',
        values='Count',
        color='Sentiment',
        color_discrete_map={"Positive": "green", "Negative": "red", "Neutral": "gray"},
        hole=0.4,
        title="Sentiment Share"
    )
    fig_pie.update_traces(textinfo='percent+label')
    st.plotly_chart(fig_pie, use_container_width=True)

with col5:
    st.subheader("📊 Sentiment Distribution")
    fig_sentiment = px.bar(
        sentiment_count, 
        x='Sentiment', y='Count', 
        color='Sentiment', 
        text='Count', 
        title="Sentiment Distribution"
    )
    st.plotly_chart(fig_sentiment, use_container_width=True)

# -------------------------------
# Monthly Sentiment Trends
# -------------------------------
st.subheader("📈 Monthly Sentiment Trends")
df_filtered['month_year'] = df_filtered['post_date'].dt.to_period('M').astype(str)
trend = df_filtered.groupby(['month_year', 'sentiment']).size().reset_index(name='Posts')

fig_trend = px.line(
    trend, x='month_year', y='Posts', color='sentiment', 
    markers=True, title="Monthly Sentiment Trends"
)
st.plotly_chart(fig_trend, use_container_width=True)

# -------------------------------
# Topic Modeling Results
# -------------------------------
st.subheader("📝 Top Topics from LDA")
st.dataframe(topics_df)

# -------------------------------
# WordCloud for Each Sentiment - Side by Side
# -------------------------------
st.subheader("🌥 WordCloud by Sentiment")
stopwords = set(STOPWORDS)

sentiment_emojis = {
    "Positive": "😊",
    "Negative": "😞",
    "Neutral": "😐"
}

def plot_wordcloud(text, title, col):
    wc = WordCloud(width=800, height=400, background_color='white', colormap=col, stopwords=stopwords).generate(text)
    fig, ax = plt.subplots(figsize=(6,4))
    ax.imshow(wc, interpolation='bilinear')
    ax.set_title(title, fontsize=16)
    ax.axis('off')
    st.pyplot(fig)

cols_wc = st.columns(len(df_filtered['sentiment'].unique()))
for idx, sentiment in enumerate(df_filtered['sentiment'].unique()):
    sentiment_text = " ".join(df_filtered[df_filtered['sentiment'] == sentiment]['text'])
    if len(sentiment_text.strip()) > 0:
        color_map = 'Reds' if sentiment == 'Negative' else 'Blues' if sentiment == 'Positive' else 'Greens'
        emoji = sentiment_emojis.get(sentiment, "")
        with cols_wc[idx]:
            plot_wordcloud(sentiment_text, f"{emoji} {sentiment} Posts", color_map)

# -------------------------------
# Raw Data Table
# -------------------------------
st.subheader("📂 View Raw Data")
if st.checkbox("Show Raw Data"):
    st.dataframe(df_filtered)
