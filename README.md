# Sentiment Analysis Dashboard

A professional web-based dashboard for analyzing customer reviews and feedback using Natural Language Processing (NLP) and interactive visualizations.

## Features

- **Sentiment Analysis**: Automatically analyzes text sentiment as Positive, Negative, or Neutral
- **Interactive Data Table**: View and filter customer reviews by sentiment
- **Data Visualization**: 
  - Pie chart showing sentiment distribution
  - Bar chart for sentiment comparison
  - Word cloud displaying most frequent words
- **Live Sentiment Analyzer**: Test sentiment analysis on custom text in real-time
- **CSV Upload**: Upload your own customer review data
- **Data Export**: Download analyzed results as CSV
- **Responsive Design**: Works on desktop and mobile devices

## Technologies Used

- **Python 3.11+**
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **TextBlob**: Natural Language Processing for sentiment analysis
- **Plotly**: Interactive data visualizations
- **WordCloud**: Text visualization
- **Matplotlib**: Chart generation

## Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Setup Instructions

1. Clone this repository:
```bash
git clone https://github.com/yourusername/sentiment-dashboard.git
cd sentiment-dashboard
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Mac/Linux
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
streamlit run app.py
```

5. Open your browser and go to: `http://localhost:8501`

## Usage

### Using Sample Data
1. Launch the application
2. Keep "Use sample data" checkbox checked
3. Explore the dashboard with pre-loaded reviews

### Uploading Your Own Data
1. Uncheck "Use sample data"
2. Click "Browse files" in the sidebar
3. Upload a CSV file with columns: `review` and `rating`
4. View the analyzed results

### CSV Format
Your CSV file should have the following structure:
```csv
review,rating
"Great product! Love it!",5
"Not satisfied with quality",2
"Average experience",3
```

### Filtering Data
- Use the "Select Sentiment to View" dropdown to filter reviews
- Options: All, Positive, Negative, Neutral

### Live Sentiment Analyzer
1. Scroll to the bottom of the page
2. Enter any text in the text area
3. Click "Analyze Sentiment"
4. View the sentiment result instantly

### Downloading Results
- Click "Download Analyzed Data as CSV" to download filtered results
- Click "Download Complete Analyzed Dataset" to download all data

## Project Structure
```
sentiment-dashboard/
├── venv/                          # Virtual environment
├── data/
│   └── sample_reviews.csv         # Sample dataset
├── assets/                        # Additional files
├── app.py                         # Main application
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## How It Works

1. **Data Loading**: Loads CSV data (uploaded or sample)
2. **Sentiment Analysis**: Uses TextBlob to calculate polarity scores
   - Polarity > 0.1: Positive
   - Polarity < -0.1: Negative
   - -0.1 to 0.1: Neutral
3. **Visualization**: Creates interactive charts using Plotly
4. **Word Cloud**: Generates visual representation of frequent words
5. **Export**: Allows downloading analyzed data
# Sentiment Analysis Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sentiment-analysis-dashboard-jstnpzj2a5f79qq4ccayag.streamlit.app)

🔗 **Live Demo**: [https://sentiment-analysis-dashboard-jstnpzj2a5f79qq4ccayag.streamlit.app](https://sentiment-analysis-dashboard-jstnpzj2a5f79qq4ccayag.streamlit.app)

A professional web-based dashboard for analyzing customer reviews and feedback using Natural Language Processing (NLP) and interactive visualizations.

## Screenshots

### Dashboard Overview
![Dashboard Overview](assets/dashboard.png)
*Main dashboard showing sentiment analysis with charts and visualizations*

### Filter Feature
![Filter Feature](assets/filter.png)
*Filtering reviews by sentiment type*

## Future Enhancements

- [ ] Support for multiple languages
- [ ] Advanced NLP models (BERT, RoBERTa)
- [ ] Sentiment trend analysis over time
- [ ] API integration for real-time data
- [ ] User authentication and data privacy
- [ ] Comparison between different datasets
- [ ] Email alerts for negative sentiment spikes

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

**Priyanka Malavade**
- BCA Graduate (2024)
- Data Science Enthusiast
- GitHub: [github.com/priyanka7411](https://github.com/priyanka7411)
- LinkedIn: [linkedin.com/in/priyanka-malavade](https://www.linkedin.com/in/priyanka-malavade-b34677298/)

## Acknowledgments

- TextBlob for sentiment analysis capabilities
- Streamlit for the amazing web framework
- The open-source community for various libraries used

---

**Note**: This project was created as part of a Data Science portfolio to demonstrate skills in Python, NLP, data visualization, and web application development.