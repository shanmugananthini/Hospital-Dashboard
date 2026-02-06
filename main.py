from fastapi import FastAPI

app = FastAPI(title="Hospital Resource Utilization Dashboard")

@app.get("/")
def home():
    return {"message": "Hospital Resource Utilization & Patient Outcomes API is running"}

@app.get("/departments")
def departments():
    return [
        {"department": "Cardiology", "beds": 40, "occupied": 32},
        {"department": "Orthopedics", "beds": 35, "occupied": 25},
        {"department": "Emergency", "beds": 50, "occupied": 47},
        {"department": "Pediatrics", "beds": 30, "occupied": 18},
        {"department": "Oncology", "beds": 25, "occupied": 22}
    ]

@app.get("/kpis")
def kpis():
    return {
        "average_length_of_stay_days": 4.6,
        "bed_occupancy_rate_percent": 82,
        "readmission_rate_30_days_percent": 12,
        "cost_per_discharge_inr": 18500
    }

@app.get("/patient_outcomes")
def patient_outcomes():
    return [
        {"outcome": "Recovered", "count": 420},
        {"outcome": "Improved", "count": 310},
        {"outcome": "Transferred", "count": 45},
        {"outcome": "Deceased", "count": 25}
    ]

@app.get("/monthly_admissions")
def monthly_admissions():
    return [
        {"month": "Jan", "admissions": 320},
        {"month": "Feb", "admissions": 280},
        {"month": "Mar", "admissions": 350},
        {"month": "Apr", "admissions": 410},
        {"month": "May", "admissions": 460}
    ]
