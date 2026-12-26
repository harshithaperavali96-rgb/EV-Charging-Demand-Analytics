
# EV Charging Demand Analytics

## Project Overview

This project focuses on analyzing electric vehicle (EV) charging patterns, energy consumption, station utilization, and charging demand using data analytics, machine learning, and interactive data visualization techniques.

The project integrates Python, SQL, Random Forest Regression, and Microsoft Power BI to analyze charging behavior, identify energy consumption trends, and estimate charging energy demand.

## Objectives

- Analyze EV charging session data.
- Identify peak charging demand periods.
- Understand charging station utilization.
- Analyze energy consumption patterns.
- Develop a machine learning model for energy demand prediction.
- Visualize charging trends using Power BI.
- Generate data-driven insights for EV charging infrastructure planning.

## Technologies Used

- Python
- SQL
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Microsoft Power BI
- Git and GitHub

## Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis
4. SQL-Based Data Analysis
5. Feature Engineering
6. Random Forest Model Development
7. Model Training and Evaluation
8. Power BI Dashboard Development
9. Results Visualization and Interpretation

## Dataset

The reconstructed project uses a synthetic dataset containing 30 EV charging sessions for academic demonstration.

The dataset supports the analysis of charging station usage, charging duration, energy consumption, charging start hours, and weekday and weekend charging patterns.

[View Dataset](dataset.csv)

[View Cleaned Dataset](results/cleaned_ev_data.csv)

## Exploratory Data Analysis

Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn were used to preprocess, analyze, and visualize EV charging data.

### Station-Wise Energy Consumption

![Station Energy Consumption](results/station_energy.png)

### Hourly Charging Demand

![Hourly Charging Demand](results/hourly_demand.png)

### Weekday vs Weekend Analysis

![Day Type Analysis](results/day_type_analysis.png)

### Correlation Heatmap

![Correlation Heatmap](results/correlation_heatmap.png)

## SQL-Based Data Analysis

SQL queries are included to analyze charging session records, station utilization, energy consumption, and charging demand patterns.

[View SQL Queries](queries.sql)

## Power BI Dashboard

An interactive Power BI dashboard was developed to analyze EV charging patterns, station-wise energy consumption, and charging demand trends.

### Dashboard Preview

![EV Charging Demand Analytics Dashboard](Screenshot%202026-12-26%20172331.png)

[Download Power BI Dashboard](ev%20charging%20dashboard.pbix)

### Key Performance Indicators

| Metric | Result |
| --- | --- |
| Total Charging Sessions | 30 |
| Total Energy Consumption | 684.70 kWh |
| Average Energy Consumption | 22.82 kWh |
| Highest Energy-Consuming Station | ST03 |
| Weekday Energy Consumption | 71.72% |
| Weekend Energy Consumption | 28.28% |
| Peak Energy Consumption by Start Hour | 19:00 |

### Dashboard Features

- Total charging sessions
- Total and average energy consumption
- Station-wise energy consumption
- Daily energy consumption trends
- Weekday vs weekend consumption
- Energy consumption by charging start hour
- Interactive visual filtering

## Machine Learning Approach

A Random Forest Regressor was implemented to estimate energy consumption based on EV charging session characteristics.

The machine learning workflow includes:

- Data preprocessing
- Feature engineering
- Training and testing data preparation
- Random Forest model training
- Energy consumption prediction
- Model performance evaluation
- Feature importance analysis
- Trained model serialization

## Machine Learning Results

The Random Forest Regressor was trained and evaluated using the reconstructed synthetic EV charging dataset.

### Model Evaluation Metrics

| Evaluation Metric | Result |
| --- | --- |
| Mean Absolute Error (MAE) | 0.8202 |
| Root Mean Squared Error (RMSE) | 1.0550 |
| R-squared Score (R2) | 0.9870 |

The model achieved an R-squared score of 0.9870, explaining approximately 98.7% of the variation in the evaluated data.

The mean absolute prediction error was approximately 0.82 kWh.

### Actual vs Predicted Energy Consumption

![Demand Prediction](results/demand_prediction.png)

### Generated Machine Learning Outputs

- [Model Evaluation Metrics](results/model_metrics.txt)
- [Prediction Results](results/prediction_results.csv)
- [Feature Importance](results/feature_importance.csv)
- [Trained Random Forest Model](results/ev_demand_model.pkl)

## Repository Structure

    EV-Charging-Demand-Analytics/
    |
    |-- README.md
    |-- dataset.csv
    |-- ev_charging_analysis.py
    |-- demand_prediction.py
    |-- queries.sql
    |-- model_info.txt
    |-- requirements.txt
    |-- project_report.md
    |-- ev charging dashboard.pbix
    |-- Screenshot 2026-12-26 172331.png
    |
    |-- results/
        |-- cleaned_ev_data.csv
        |-- correlation_heatmap.png
        |-- day_type_analysis.png
        |-- demand_prediction.png
        |-- ev_demand_model.pkl
        |-- feature_importance.csv
        |-- hourly_demand.png
        |-- model_metrics.txt
        |-- prediction_results.csv
        |-- station_energy.png

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/harshithaperavali96-rgb/EV-Charging-Demand-Analytics.git
```

### Step 2: Navigate to the Project Folder

```bash
cd EV-Charging-Demand-Analytics
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run Exploratory Data Analysis

```bash
python ev_charging_analysis.py
```

### Step 5: Run Machine Learning Model

```bash
python demand_prediction.py
```

### Step 6: View Results

Open the results folder to access the generated visualizations, cleaned dataset, prediction results, evaluation metrics, and trained machine learning model.

### Step 7: Open Power BI Dashboard

Open the PBIX file using Microsoft Power BI Desktop.

## Key Findings

- A total of 30 EV charging sessions were analyzed.
- Total energy consumption was 684.70 kWh.
- Average energy consumption was 22.82 kWh per session.
- ST03 recorded the highest energy consumption.
- Weekday charging accounted for 71.72% of total energy consumption.
- Weekend charging accounted for 28.28% of total energy consumption.
- The highest energy consumption by charging start hour was recorded at 19:00.
- The Random Forest model achieved an R-squared score of 0.9870 on the evaluated synthetic data.

## Applications

- EV charging infrastructure planning
- Energy demand management
- Charging station optimization
- Peak-load identification
- Smart city development
- Sustainable transportation planning
- Data-driven energy management

## Limitations

- The project uses a small synthetic dataset containing 30 charging sessions.
- The original academic dataset and results are unavailable.
- The reported machine learning metrics apply only to the evaluated synthetic data.
- The R-squared score should not be interpreted as real-world prediction accuracy.
- Further validation with larger real-world datasets is required to assess model generalization and reliability.

## Future Enhancements

- Integrate real-world EV charging datasets.
- Implement time-series forecasting for future charging demand.
- Compare multiple machine learning algorithms.
- Perform cross-validation and hyperparameter tuning.
- Develop real-time charging station monitoring.
- Integrate IoT-based charging station data.
- Deploy an interactive web-based prediction application.

## Project Documentation

- [Project Report](project_report.md)
- [Model Information](model_info.txt)
- [Python Analysis Script](ev_charging_analysis.py)
- [Machine Learning Script](demand_prediction.py)
- [SQL Queries](queries.sql)

## Project Status

The reconstructed academic project includes:

- Completed Python data analysis
- Data cleaning and preprocessing
- Exploratory data visualization
- SQL analysis queries
- Random Forest model training
- Machine learning evaluation results
- Saved trained machine learning model
- Interactive Power BI dashboard
- GitHub project documentation

The Python analysis and machine learning scripts have been executed, and the generated results have been uploaded to the repository.

Further real-world validation is required.

## Author

**Peravali Harshitha**

B.Tech - Electronics and Communication Engineering (Data Science)

GitHub: [harshithaperavali96-rgb](https://github.com/harshithaperavali96-rgb)
