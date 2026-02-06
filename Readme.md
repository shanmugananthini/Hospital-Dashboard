# Hospital Performance Dashboard (Power BI)

## Project Overview
This project is a one-page Power BI dashboard designed to analyze hospital performance.
It focuses on departments, KPIs, monthly admissions, and patient outcomes.

The dashboard is created for beginners and uses simple datasets with clear visuals.

---

## Dashboard Objectives
- Monitor key hospital KPIs
- Analyze monthly patient admissions
- Compare department-wise performance
- Track patient outcomes

---

## Datasets Used
All datasets are stored in the `data/` folder.

1. departments.csv  
   - department_id  
   - department_name  

2. kpi_metrics.csv  
   - Metric  
   - Value  

3. monthly_admissions.csv  
   - Month  
   - Admissions  

4. patient_outcomes.csv  
   - Outcome  
   - Patient_Count  

---

## KPIs Displayed
- Average Length of Stay (Days)
- Bed Occupancy Rate (%)
- Readmission Rate (30 Days %)
- Cost per Discharge (INR)

Each KPI is displayed using a separate Card visual with visual-level filtering.

---

## Visuals Used (One Page Dashboard)

1. KPI Cards  
   - Visual Type: Card  
   - Field: Value  
   - Filter: Metric = specific KPI  

2. Monthly Admissions Trend  
   - Visual Type: Line Chart  
   - X-Axis: Month  
   - Y-Axis: Admissions  

3. Department-wise KPI Comparison  
   - Visual Type: Bar Chart  
   - X-Axis: Department Name  
   - Y-Axis: KPI Value  

4. Patient Outcomes Distribution  
   - Visual Type: Pie Chart  
   - Legend: Outcome  
   - Values: Patient_Count  

---

## Tools Used
- Power BI Desktop
- Microsoft Excel
- CSV Files
- GitHub

---

## How to Open the Project
1. Download or clone the repository
2. Open `powerbi/Hospital_Dashboard.pbix` using Power BI Desktop
3. Refresh data if prompted

---

## Author
Shanmugananthini K
