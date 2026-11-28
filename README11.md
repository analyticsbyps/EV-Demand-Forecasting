
# Task 11: EV Charging Anomaly Detection (Fraud / Misuse)

## Project Overview
Developed an anomaly detection system to identify unusual EV charging sessions
using the Isolation Forest machine learning algorithm.

The system analyses charging behaviour, detects suspicious patterns,
categorises anomalies, and provides an interactive Streamlit monitoring dashboard.

## Objectives
- Detect unusual EV charging sessions.
- Identify potential fraud and misuse patterns.
- Analyse root causes across charger types, user types, and regions.
- Categorise anomalous charging behaviour.
- Build an interactive monitoring dashboard.

## Dataset
- Total Records: 294,024
- Duplicate Records: 0
- Missing Values: 0

## Methodology

1. Data quality assessment
2. Feature selection
3. Statistical outlier analysis using IQR
4. Feature scaling using StandardScaler
5. Isolation Forest model training
6. Anomaly detection
7. Root-cause analysis
8. Fraud/misuse categorisation
9. Streamlit dashboard development

## Model Details

Algorithm: Isolation Forest

Number of Estimators: 100

Contamination: 2%

Random State: 42

## Anomaly Detection Results

| Metric | Sessions |
|---|---:|
| Total Sessions | 294,024 |
| Normal Sessions | 288,143 |
| Anomalous Sessions | 5,881 |
| Anomaly Percentage | 2.00% |

Note: The 2% contamination setting is a model assumption.
Flagged sessions represent unusual behaviour and are not confirmed fraud.

## Fraud / Misuse Categories

| Category | Flagged Sessions |
|---|---:|
| Short Duration + High Energy | 2,320 |
| Other Unusual Behaviour | 1,939 |
| High Transaction Cost | 1,129 |
| Unusual Charging Time | 487 |
| High Energy Consumption | 6 |

## Root-Cause Analysis

### Charger Type
DC_300kW chargers showed the highest anomaly rate at 7.45%.

### User Type
Delivery users showed the highest anomaly rate at 2.06%.
However, differences across user types were relatively small.

### Station Region
South West showed the highest regional anomaly rate at 2.80%.

### Charging Behaviour
Compared with normal sessions, anomalous sessions showed:
- Higher average energy consumption.
- Shorter average charging duration.
- Higher average price per kWh.
- Higher average transaction cost.

## Dashboard Features

Developed using Streamlit.

- Total sessions and anomaly KPIs
- Normal vs anomalous session comparison
- Anomaly category visualisation
- Charger-type analysis
- Regional analysis
- Interactive filters
- Flagged-session table
- CSV download functionality

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Isolation Forest
- Matplotlib
- Streamlit
- Joblib
- Jupyter Notebook

## Project Deliverables

- task11_isolation_forest_model.pkl
- task11_anomaly_scaler.pkl
- task11_flagged_sessions.csv
- task11_root_cause_analysis.csv
- task11_anomaly_category_summary.csv
- task11_anomaly_categories.png
- EV_Anomaly_Dashboard/app.py
- EV_Anomaly_Dashboard/anomaly_data.csv

## Business Impact

The system can help EV charging operators:
- Identify unusual charging behaviour.
- Prioritise sessions for manual investigation.
- Monitor charger-specific anomalies.
- Investigate regional patterns.
- Improve operational monitoring.

## Important Limitation

This project uses unsupervised anomaly detection.
There are no confirmed fraud labels in the dataset.
Therefore, flagged sessions should be treated as investigation candidates,
not proven fraudulent transactions.

## Conclusion

Successfully developed an end-to-end EV charging anomaly detection system
using Isolation Forest, supported by root-cause analysis,
behavioural categorisation, and an interactive Streamlit dashboard.
