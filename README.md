The Vendor Invoice Intelligence System helps organizations improve financial operations through machine learning and data analytics.
## Live Demo

Try the Vendor Invoice Intelligence System:

[Launch Streamlit Application](https://vendor-invoice-intelligence-system-51364956.streamlit.app/)

### Features
- Freight Cost Prediction
- Invoice Manual Approval Prediction
- Machine Learning-Based Risk Assessment
- Interactive Streamlit Dashboard

### Features
- Freight Cost Prediction
- Invoice Manual Approval Prediction
- Machine Learning-Based Risk Assessment
- Interactive Streamlit Dashboard

### Key Business Objectives

- **Freight Cost Prediction:** Estimate expected freight costs for vendor invoices.
- **Invoice Risk Detection:** Identify potentially suspicious invoices requiring manual verification.
- **Cost Optimization:** Support better budgeting and freight cost management.
- **Automated Invoice Analysis:** Reduce repetitive manual invoice review.
- **Data-Driven Decision Making:** Help finance and procurement teams make informed decisions.
- **Operational Efficiency:** Improve invoice processing and monitoring.

---

## 📂 Data Sources

The project uses vendor invoice and inventory data stored in an SQLite database.

### Primary Data Source

**Database:** `inventory.db`

**Database Type:** SQLite

The dataset contains information related to:

- Vendor invoices
- Invoice dollar amounts
- Product quantities
- Freight costs
- Inventory transactions
- Purchasing and receiving information

### Data Processing

Python libraries such as Pandas and NumPy are used for:

1. Loading data from SQLite.
2. Handling missing values.
3. Selecting relevant features.
4. Preparing datasets for machine learning.
5. Splitting data into training and testing sets.

---

## 📊 Exploratory Data Analysis

Exploratory Data Analysis (EDA) helps understand vendor invoice patterns and identify important relationships.

### Analysis Objectives

- Analyze invoice amount distributions.
- Examine freight cost variations.
- Identify unusual invoice values.
- Understand relationships between invoice amounts and freight costs.
- Explore patterns relevant to invoice risk classification.

### Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Jupyter Notebook

---

## 🤖 Models Used

The project contains two major machine learning modules.

### 1. Freight Cost Prediction

**Problem Type:** Regression

**Objective:** Predict freight costs based on invoice-related information.

Three machine learning algorithms were trained and evaluated:

#### Linear Regression

Linear Regression models the relationship between input features and continuous freight costs.

#### Decision Tree Regressor

Decision Tree Regression learns decision rules from invoice-related features.

#### Random Forest Regressor

Random Forest combines multiple decision trees to generate regression predictions.

### Model Comparison

| Algorithm | MAE | RMSE | R² Score |
|-----------|-----|------|----------|
| Linear Regression | 24.11 | 124.72 | 96.99% |
| Decision Tree Regression | 32.97 | 150.31 | 95.63% |
| Random Forest Regression | 26.13 | 134.79 | 96.48% |

### Best Performing Model

**Linear Regression**

- Mean Absolute Error: 24.11
- Root Mean Squared Error: 124.72
- R² Score: 96.99%

Linear Regression achieved the lowest MAE among the evaluated models.

The selected model is saved as:

`freight_cost_prediction/models/predict_freight_model.pkl`

---

### 2. Invoice Risk Flagging

**Problem Type:** Classification

**Objective:** Identify vendor invoices that may require manual review.

### Algorithm Used

**Random Forest Classifier**

The classification module uses:

- Random Forest Classification
- GridSearchCV for hyperparameter tuning
- Cross-validation
- Feature preprocessing
- Model evaluation

### Classification Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Classification Report

### Observed Performance

**Accuracy: Approximately 89%**

The classification model predicts invoice risk categories to support invoice review decisions.

**Note:** A predicted risk flag indicates that an invoice should be reviewed. It does not establish that fraud has occurred.

---

## 📈 Evaluation Metrics

### Regression Metrics

**1. Mean Absolute Error (MAE)**

Measures the average absolute difference between actual and predicted freight costs.

**2. Root Mean Squared Error (RMSE)**

Measures prediction error while giving greater weight to larger errors.

**3. R² Score**

Measures how much variation in freight costs is explained by the regression model.

### Classification Metrics

**1. Accuracy**

Measures the percentage of correctly classified invoices.

**2. Precision**

Measures how many invoices predicted as high-risk actually belong to the high-risk class.

**3. Recall**

Measures how many actual high-risk invoices are successfully identified.

**4. F1 Score**

Balances precision and recall.

---

## 💻 Application

The project includes an interactive web application developed using Streamlit.

### Application Features

#### Freight Cost Prediction

Users can enter invoice-related values, including:

- Invoice Dollars
- Quantity

The application uses the trained regression model to calculate predicted freight costs.

#### Invoice Risk Flagging

The application provides a machine learning-based workflow for identifying invoices that may require manual review.

#### Interactive Dashboard

The application uses:

- Streamlit for the user interface
- Plotly for interactive visualizations
- Pandas for data processing
- Scikit-learn for machine learning
- Joblib for loading trained models

### Application File

`app.py`

---

## 🛠️ Technologies Used

| Category | Technology |
|----------|-----------|
| Programming Language | Python |
| Database | SQLite |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Web Application | Streamlit |
| Model Serialization | Joblib |
| Development Environment | Visual Studio Code |
| Exploratory Analysis | Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

    Vendor-Invoice-Intelligence-System/
    |
    |-- app.py
    |-- README.md
    |-- requirements.txt
    |
    |-- data/
    |   |-- inventory.db
    |
    |-- freight_cost_prediction/
    |   |-- data_preprocessing.py
    |   |-- model_evaluation.py
    |   |-- train.py
    |   |-- models/
    |       |-- predict_freight_model.pkl
    |
    |-- invoice_flagging/
    |   |-- data_preprocessing.py
    |   |-- model_evaluation.py
    |   |-- train.py
    |   |-- models/
    |       |-- scaler.pkl
    |       |-- trained classification model
    |
    |-- inference/
    |   |-- predict_freight.py
    |   |-- invoice flag prediction script
    |
    |-- notebooks/
    |
    |-- .gitignore

Note: The structure represents the intended project layout.
Database files and trained models must be available at the paths
expected by the Python scripts.

---

## 🚀 How to Run This Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Vendor-Invoice-Intelligence-System.git
```

### Step 2: Open the Project Directory

```bash
cd Vendor-Invoice-Intelligence-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

The requirements file should include the project's dependencies:

- streamlit
- pandas
- numpy
- scikit-learn
- joblib
- plotly
- matplotlib
- seaborn

### Step 6: Prepare the Database

Ensure that the SQLite database is available at the path
configured in the training scripts.

For example:

`data/inventory.db`

### Step 7: Train the Freight Prediction Model

```bash
cd freight_cost_prediction
python train.py
cd ..
```

### Step 8: Train the Invoice Flagging Model

```bash
cd invoice_flagging
python train.py
cd ..
```

### Step 9: Run the Streamlit Application

From the main project directory:

```bash
python -m streamlit run app.py
```

### Step 10: Open the Application

Streamlit normally starts the application at:

http://localhost:8501

Open this address in your web browser to access the dashboard.

---

## 🎯 Project Outcomes

The project demonstrates practical applications of machine learning in finance and procurement.

### Key Outcomes

1. Developed a machine learning pipeline for predicting freight costs.
2. Compared multiple regression algorithms.
3. Selected Linear Regression based on evaluation performance.
4. Implemented a Random Forest-based invoice risk classification model.
5. Integrated machine learning predictions with a Streamlit application.
6. Used SQLite for structured data storage and retrieval.
7. Organized training, preprocessing, inference, and application code into separate modules.

---

## 🔮 Future Improvements

Potential future enhancements include:

- Automated invoice processing
- PDF invoice data extraction
- Vendor performance scoring
- Advanced anomaly detection
- Real-time invoice monitoring
- Improved model explainability
- Cloud deployment
- Interactive analytics reports
- Integration with enterprise finance systems

---

## 👨‍💻 Author & Contact

**Shubham Raj Singh**

MCA Student | Data Science & Data Analytics Enthusiast

### Areas of Interest

- Data Analytics
- Data Science
- Machine Learning
- Python Programming
- SQL
- Business Intelligence
- Artificial Intelligence

### GitHub

Add your GitHub profile link here.

### LinkedIn

Add your LinkedIn profile link here.

---

## ⭐ Support

If you find this project useful, consider giving the repository a star on GitHub.

---

**Vendor Invoice Intelligence System**

*Using Machine Learning and Data Analytics to Support Smarter Financial Decisions.*