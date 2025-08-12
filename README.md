# 💔 Breakup & Mental Health Trends Analysis

## 📌 Project Overview
This project analyzes breakup-related discussions from Reddit to explore how people express emotions after breakups and how it correlates with mental health themes.  
We apply **Sentiment Analysis** and **Topic Modeling (LDA)** to extract key emotional trends and topics, then present them in an **interactive Streamlit dashboard**.

---

## 🎯 Objectives
- Detect **Positive**, **Negative**, and **Neutral** sentiments in breakup posts.
- Track **emotional trends over time**.
- Identify **main discussion topics** using LDA topic modeling.
- Visualize insights with an **interactive web dashboard**.

---

## 📂 Project Structure
```
📁 breakup-mental-health-analysis
├── breakup_sentiment_analysis.csv
├── breakup_topics.csv
├── reddit_breakup_dataset.csv
├── basic.ipynb                  # Jupyter notebook for analysis
├── app.py                        # Streamlit dashboard
├── requirements.txt
│── README.md
```

---

## 📊 Dataset
- **Source:** Reddit posts scraped from breakup-related subreddits.
- **Columns include:**
  - `text` → post content
  - `post_date` → date of post
  - `sentiment` → predicted sentiment label
  - `topic` → LDA-generated topic label

---

## 🔍 Methods & Tools
### **1. Sentiment Analysis**
- Used **NLTK VADER** to classify each post as:
  - 😊 Positive
  - 😞 Negative
  - 😐 Neutral

### **2. Topic Modeling**
- Used **Latent Dirichlet Allocation (LDA)** to extract major discussion themes.
- Preprocessing:
  - Tokenization
  - Stopword removal
  - Lemmatization

### **3. Visualization & Dashboard**
- **Python Libraries:** Pandas, Plotly, Matplotlib, WordCloud
- **Web App:** Streamlit
- **Features:**
  - 📅 **Date range filter** to analyze specific time periods
  - 📊 **KPI cards** for sentiment distribution
  - 🥧 **Pie chart** + 📊 **Bar chart** for sentiment
  - 📈 **Monthly trend line chart**
  - 🌥 **WordClouds** per sentiment
  - 📝 **Topic modeling table**
  - 📂 **Raw data viewer**

---

## 🚀 How to Run Locally
1. **Clone the Repository**
```bash
git clone https://github.com/yourusername/breakup-mental-health-analysis.git
cd breakup-mental-health-analysis/dashboard
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Run Streamlit App**
```bash
streamlit run app.py
```

4. **View Dashboard**
- Open browser and go to: **http://localhost:8501**

---

## 🌐 Live Demo
🔗 [Streamlit Cloud Deployment](https://your-streamlit-link.com) *(Update with your link)*

---

## 📸 Dashboard Preview
### **KPI Cards + Sentiment Charts**
![kpi-preview](images/kpi.png)

### **Monthly Trends**
![trend-preview](images/trends.png)

### **WordClouds**
![wordcloud-preview](images/wordclouds.png)

---

## 📈 Insights
- **Negative posts** dominate breakup discussions, peaking during certain months.
- **Positive sentiment** spikes occur around moving on, new relationships, or self-care discussions.
- Common breakup themes include:
  - Moving on & healing
  - Self-worth & self-reflection
  - Mental health struggles

---

## 🛠 Tech Stack
- **Python**: Pandas, NLTK, Plotly, Matplotlib, WordCloud, Scikit-learn
- **NLP**: VADER Sentiment, LDA Topic Modeling
- **Web**: Streamlit
- **Deployment**: Streamlit Cloud

## 👨‍💻 Author
**Priya Sahu**  
📧 priyasahu2812@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/priyasahu12) | [GitHub](https://github.com/priyasahu2812)
