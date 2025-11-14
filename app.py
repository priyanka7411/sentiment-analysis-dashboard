import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px
import plotly.graph_objects as go
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Sentiment Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("Sentiment Analysis Dashboard")
st.markdown("Analyze customer reviews and feedback")

# Sidebar
st.sidebar.header("Upload Data")

# File uploader
uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file",
    type=['csv'],
    help="CSV file should have 'review' and 'rating' columns"
)

# Option to use sample data
use_sample = st.sidebar.checkbox("Use sample data", value=True)

st.sidebar.info("Your CSV should have columns: 'review' and 'rating'")

st.sidebar.header("Filter Options")
sentiment_filter = st.sidebar.selectbox(
    "Select Sentiment to View:",
    ["All", "Positive", "Negative", "Neutral"]
)

# Load data function
@st.cache_data
def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

# Sentiment analysis function
def analyze_sentiment(text):
    blob = TextBlob(str(text))
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    return polarity, sentiment

# Load data based on user choice
if uploaded_file is not None:
    # User uploaded a file
    data = pd.read_csv(uploaded_file)
    st.sidebar.success("File uploaded successfully!")
elif use_sample:
    # Use sample data
    data = load_data("data/sample_reviews.csv")
else:
    data = None

# Apply sentiment analysis if data is loaded
if data is not None:
    # Add sentiment columns
    data['polarity'] = data['review'].apply(lambda x: analyze_sentiment(x)[0])
    data['sentiment'] = data['review'].apply(lambda x: analyze_sentiment(x)[1])

# Display data
if data is not None:
    # Apply filter
    if sentiment_filter == "All":
        filtered_data = data
    else:
        filtered_data = data[data['sentiment'] == sentiment_filter]
    
    st.subheader(f"Customer Reviews Data - {sentiment_filter}")
    st.dataframe(filtered_data, use_container_width=True)
    
    # Download button for analyzed data
    csv = filtered_data.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Analyzed Data as CSV",
        data=csv,
        file_name="sentiment_analysis_results.csv",
        mime="text/csv",
        help="Download the filtered data with sentiment analysis"
    )
    
    
    # Show basic statistics
    st.subheader("Dataset Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Reviews (Filtered)", len(filtered_data))
    
    with col2:
        if len(filtered_data) > 0:
            st.metric("Average Rating", f"{filtered_data['rating'].mean():.2f}")
        else:
            st.metric("Average Rating", "N/A")
    
    with col3:
        positive_count = len(data[data['sentiment'] == 'Positive'])
        st.metric("Positive Reviews (Total)", positive_count)
    
    with col4:
        negative_count = len(data[data['sentiment'] == 'Negative'])
        st.metric("Negative Reviews (Total)", negative_count)
    
    # Add download button for complete dataset
    st.markdown("")  # Add some space
    full_csv = data.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Complete Analyzed Dataset",
        data=full_csv,
        file_name="complete_sentiment_analysis.csv",
        mime="text/csv",
        help="Download all data with sentiment analysis",
        use_container_width=True
    )
        
        
    
    # Sentiment Distribution Charts
    st.subheader("Sentiment Distribution")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Pie chart
        sentiment_counts = data['sentiment'].value_counts()
        fig_pie = px.pie(
            values=sentiment_counts.values,
            names=sentiment_counts.index,
            title="Sentiment Distribution (Pie Chart)",
            color=sentiment_counts.index,
            color_discrete_map={
                'Positive': '#00CC96',
                'Negative': '#EF553B',
                'Neutral': '#636EFA'
            }
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with chart_col2:
        # Bar chart
        fig_bar = px.bar(
            x=sentiment_counts.index,
            y=sentiment_counts.values,
            title="Sentiment Distribution (Bar Chart)",
            labels={'x': 'Sentiment', 'y': 'Count'},
            color=sentiment_counts.index,
            color_discrete_map={
                'Positive': '#00CC96',
                'Negative': '#EF553B',
                'Neutral': '#636EFA'
            }
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Word Cloud
    st.subheader("Word Cloud - Most Frequent Words")
    
    # Combine all reviews into one text
    all_text = ' '.join(data['review'].astype(str))
    
    # Create word cloud
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        colormap='viridis',
        max_words=100
    ).generate(all_text)
    
    # Display word cloud
    fig_wc, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig_wc)

else:
    st.warning("No data loaded")

# Live Sentiment Analyzer (works independently of data)
st.markdown("---")
st.subheader("Try It Yourself - Live Sentiment Analyzer")
st.markdown("Type any text below and click 'Analyze' to see the sentiment")

user_input = st.text_area(
    "Enter your text here:",
    placeholder="Example: I absolutely love this product!",
    height=100
)

# Add analyze button
analyze_button = st.button("Analyze Sentiment", type="primary")

if analyze_button and user_input:
    # Analyze the user's text
    user_polarity, user_sentiment = analyze_sentiment(user_input)
    
    # Display results in columns
    result_col1, result_col2, result_col3 = st.columns(3)
    
    with result_col1:
        st.metric("Sentiment", user_sentiment)
    
    with result_col2:
        st.metric("Polarity Score", f"{user_polarity:.4f}")
    
    with result_col3:
        # Show emoji based on sentiment
        if user_sentiment == "Positive":
            st.metric("Emotion", "Happy")
        elif user_sentiment == "Negative":
            st.metric("Emotion", "Sad")
        else:
            st.metric("Emotion", "Neutral")
    
    # Show interpretation
    st.info(f"**Interpretation:** Your text is {user_sentiment.lower()} with a polarity score of {user_polarity:.4f}. Scores closer to 1 are very positive, scores closer to -1 are very negative, and scores near 0 are neutral.")

elif analyze_button and not user_input:
    st.warning("Please enter some text to analyze")