# 🎯 Customer Segmentation Dashboard

> **CodTech Data Science Internship · Task 2**  
> KMeans Clustering on Mall Customers Dataset — end-to-end ML project with a production-style Streamlit dashboard.

---

## 📸 Dashboard Preview

| Overview | Segment Analysis | Predict Customer |
|----------|-----------------|-----------------|
| KPI cards, scatter plot, gender & age charts | Radar chart, persona cards, business strategies | Input sliders → live cluster prediction |

---

## 🚀 Features

- **KMeans Clustering** — 5 data-driven customer segments with business persona labels
- **Interactive Dashboard** — 4-page Streamlit app with dark professional UI
- **Live Prediction** — enter age, income & spending score to classify a new customer
- **Filters** — gender, age range, cluster segment
- **Export** — download filtered CSV from dashboard
- **Model Persistence** — KMeans + StandardScaler saved via Joblib

---

## 🗂️ Project Structure

```
Customer-Segmentation/
├── data/
│   └── Mall_Customers.csv          # Source dataset
├── dashboard/
│   └── app.py                      # Main Streamlit dashboard
├── notebooks/
│   └── train_model.py              # Training pipeline
├── models/
│   ├── kmeans_model.pkl            # Saved KMeans model
│   └── scaler.pkl                  # Saved StandardScaler
├── reports/
│   └── customer_segments.csv       # Final labeled dataset
├── images/
│   ├── cluster_plot.png
│   └── elbow_silhouette.png
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

```bash
# 1. Clone / download the project
git clone https://github.com/<your-username>/Customer-Segmentation.git
cd Customer-Segmentation

# 2. Create virtual environment
python -m venv testenv
source testenv/bin/activate        # Windows: testenv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Train the model (generates model + report CSV)
python notebooks/train_model.py

# 5. Launch the dashboard
cd dashboard
streamlit run app.py
```

---

## 📊 Customer Segments

| # | Segment | Avg Income | Avg Spending | Profile |
|---|---------|-----------|-------------|---------|
| 0 | 💼 Middle-Ground Regulars | $55k | 50 | Balanced, largest group |
| 1 | 🏆 Premium Buyers | $87k | 82 | High income + high spend |
| 2 | 🔥 Aspirational Spenders | $26k | 79 | Low income, high spend |
| 3 | 💰 Cautious High-Earners | $88k | 17 | Earn well, spend little |
| 4 | 📦 Budget Shoppers | $26k | 21 | Price-sensitive |

---

## 🛠️ Tech Stack

`Python` · `Scikit-learn` · `Streamlit` · `Plotly` · `Pandas` · `NumPy` · `Joblib`

---

## 👤 Author

**Shyam** — BE Computer Engineering, GTU  
CodTech Data Science Intern  
[LinkedIn](https://linkedin.com) · [GitHub](https://github.com)

---

## 📄 License

MIT License — free to use for learning and portfolio purposes.