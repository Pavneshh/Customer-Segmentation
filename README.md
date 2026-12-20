# Customer Segmentation Dashboard

An interactive Machine Learning project that analyzes mall customer data and groups customers into meaningful segments using **K-Means Clustering**. The project includes an interactive Streamlit dashboard for customer analysis, visualization, and segment prediction.

## 🚀 Live Demo

**[Open Customer Segmentation Dashboard](https://customer-segmentation-zvgkb6nea4nvoirl2mdezg.streamlit.app/)**

## 📌 Project Overview

Customer segmentation is the process of dividing customers into groups based on shared characteristics and purchasing behavior.

This project uses the Mall Customers dataset to identify customer groups based on:
- Annual Income
- Spending Score
- Age

K-Means clustering is used to identify five customer segments, helping businesses understand customer behavior and develop targeted marketing strategies.

## ✨ Features

- Interactive Streamlit dashboard.
- Customer segmentation using K-Means clustering.
- Customer distribution and demographic analysis.
- Interactive charts and visualizations.
- Customer segment prediction using input features.
- Segment-wise insights and business strategies.
- Data filtering and CSV download functionality.

## 📊 Dashboard Sections

The dashboard contains six main sections:

### 1. Home
- Key performance indicators.
- Customer segment distribution.
- Income vs. spending score visualization.
- Segment-wise statistics.

### 2. Overview
- Customer income and spending analysis.
- Age distribution.
- Gender distribution.
- Spending score comparison.
- Correlation heatmap.

### 3. Segments
Displays five customer personas with their characteristics, statistics, and suggested business strategies.

| Cluster | Customer Segment | Description |
|---|---|---|
| 0 | Middle-Ground Regulars | Customers with moderate income and spending behavior. |
| 1 | Premium Buyers | Customers with high income and high spending scores. |
| 2 | Aspirational Spenders | Customers with lower income but relatively high spending scores. |
| 3 | Cautious High-Earners | Customers with high income but lower spending scores. |
| 4 | Budget Shoppers | Customers with lower income and lower spending scores. |

### 4. Predict
- Enter customer age, annual income, spending score, and gender.
- Predict the customer's segment.
- View segment-specific insights and suggested strategies.

### 5. Analytics
Provides deeper customer insights through:
- Income analysis.
- Age patterns.
- Spending intelligence.
- Interactive charts and observations.

### 6. Data
- View customer records.
- Filter customers by different attributes.
- Select columns for analysis.
- Download filtered or complete customer data.
- Explore descriptive and segment-wise statistics.

## 🧠 Machine Learning Workflow

1. Data loading and inspection.
2. Data cleaning and preprocessing.
3. Feature selection.
4. Feature scaling using StandardScaler.
5. Finding an appropriate number of clusters using the Elbow Method and Silhouette Score.
6. Applying K-Means clustering.
7. Creating customer segments.
8. Saving the trained model and processed data.
9. Integrating the model with the Streamlit dashboard.

## 📁 Project Structure

```text
Customer-Segmentation/
│
├── app/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── Mall_Customers.csv
│
├── images/
│   ├── elbow_silhouette.png
│   └── cluster_plot.png
│
├── models/
│   ├── kmeans_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   ├── Customer_Segmentation.ipynb
│   └── train_model.py
│
├── reports/
│   └── customer_segments.csv
│
├── requirements.txt
└── README.md
```

## 📂 Dataset

**Dataset:** Mall Customers Dataset

| Column | Description |
|---|---|
| CustomerID | Unique customer identifier |
| Gender | Customer gender |
| Age | Customer age |
| Annual Income (k$) | Annual income in thousands |
| Spending Score (1-100) | Spending behavior score |

- Total records: 200
- Original features: 5
- Clustering features: Age, Annual Income, Spending Score
- Number of clusters: 5

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn, K-Means Clustering
- **Web Application:** Streamlit
- **Model Persistence:** Joblib
- **Development Environment:** Jupyter Notebook, VS Code

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pavneshh/Customer-Segmentation.git
```

### 2. Navigate to the project directory

```bash
cd Customer-Segmentation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the model

```bash
python notebooks/train_model.py
```

### 7. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## 📈 Visualizations

The project includes:
- Elbow Method and Silhouette Score analysis.
- Customer cluster distribution.
- Income vs. Spending Score scatter plots.
- Age and gender distribution.
- Segment-wise comparisons.
- Correlation heatmap.
- Interactive Plotly charts.

## 💼 Business Applications

Customer segmentation can help businesses:
- Identify high-value customers.
- Develop targeted marketing campaigns.
- Understand customer spending patterns.
- Improve customer engagement.
- Create personalized offers and strategies.

## 🔮 Future Improvements

- Experiment with additional clustering algorithms.
- Improve model evaluation and validation.
- Add real-time customer data integration.
- Enhance prediction accuracy and model performance.
- Add more advanced customer behavior analytics.

## 👨‍💻 Author

**Pavnesh**

- GitHub: [Pavneshh](https://github.com/Pavneshh)
- Project Repository: [Customer Segmentation](https://github.com/Pavneshh/Customer-Segmentation)
- Live Dashboard: [Streamlit App](https://customer-segmentation-zvgkb6nea4nvoirl2mdezg.streamlit.app/)

## 📄 License

This project is developed for educational and portfolio purposes. Please refer to the dataset's original terms before redistributing it.