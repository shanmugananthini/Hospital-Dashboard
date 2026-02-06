from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Hospital Dashboard API")

#Allow Power BI to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#Root endpoint
@app.get("/")
def root():
    return {"message": "Hospital Dashboard is running"}

@app.get("/kpis")
def get_kpis():
    return {
        "average_length_of_stay_days": 4.6,
        "bed_occupancy_rate_percent": 78,
        "readmission_rate_30_days_percent": 12,
        "cost_per_discharge_inr": 18500
    }


@app.get("/departments")
def get_departments():
    return [
        {"department": "Cardiology", "beds": 40, "occupied": 32},
        {"department": "Orthopedics", "beds": 30, "occupied": 20},
        {"department": "Emergency", "beds": 50, "occupied": 45},
        {"department": "Pediatrics", "beds": 25, "occupied": 18},
        {"department": "Oncology", "beds": 20, "occupied": 15}
    ]


#Monthly Admissions
@app.get("/monthly_admissions")
def get_monthly_admissions():
    return [
        {"month": "Jan", "admissions": 120},
        {"month": "Feb", "admissions": 140},
        {"month": "Mar", "admissions": 100},
        {"month": "Apr", "admissions": 130}
    ]

#Patient Outcomes
@app.get("/patient_outcomes")
def get_patient_outcomes():
    return [
        {"outcome": "Recovered", "count": 350},
        {"outcome": "Improved", "count": 120},
        {"outcome": "Transferred", "count": 30},
        {"outcome": "Deceased", "count": 10}
    ]

#Doctor Utilization
@app.get("/doctor-utilization")
def doctor_utilization():
    return [
        {"doctor_name": "Dr. Sharma", "department": "Cardiology", "utilization_percent": 85},
        {"doctor_name": "Dr. Rao", "department": "Orthopedics", "utilization_percent": 70},
        {"doctor_name": "Dr. Iyer", "department": "Pediatrics", "utilization_percent": 60},
        {"doctor_name": "Dr. Menon", "department": "Oncology", "utilization_percent": 90},
        {"doctor_name": "Dr. Kumar", "department": "Emergency", "utilization_percent": 95}
    ]

#Procedure Volume
@app.get("/procedure-volume")
def procedure_volume():
    return [
        {"department": "Cardiology", "procedure_type": "Angiography", "count": 50},
        {"department": "Cardiology", "procedure_type": "Bypass Surgery", "count": 20},
        {"department": "Orthopedics", "procedure_type": "Knee Replacement", "count": 30},
        {"department": "Orthopedics", "procedure_type": "Hip Replacement", "count": 15},
        {"department": "Pediatrics", "procedure_type": "Vaccination", "count": 70},
        {"department": "Oncology", "procedure_type": "Chemotherapy", "count": 40}
    ]

@app.get("/emergency-scheduled")
def emergency_scheduled():
    return [
        {"month": "Jan", "admission_type": "Emergency", "count": 50},
        {"month": "Jan", "admission_type": "Scheduled", "count": 70},
        {"month": "Feb", "admission_type": "Emergency", "count": 60},
        {"month": "Feb", "admission_type": "Scheduled", "count": 80},
        {"month": "Mar", "admission_type": "Emergency", "count": 40},
        {"month": "Mar", "admission_type": "Scheduled", "count": 90},
        {"month": "Apr", "admission_type": "Emergency", "count": 55},
        {"month": "Apr", "admission_type": "Scheduled", "count": 75}
    ]






# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from sqlalchemy import create_engine, text

# # PostgreSQL connection
# # DATABASE_URL = "postgresql://postgres:@yuva@localhost:8000/hospital_db"

# DATABASE_URL = "postgresql+psycopg2://postgres:%40yuva@localhost:5432/hospital_db"

# engine = create_engine(DATABASE_URL)

# app = FastAPI(title="Hospital Dashboard API")

# # Allow Power BI to connect
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"]
# )

# # Root
# @app.get("/")
# def root():
#     return {"message": "Hospital Dashboard is running"}

# from sqlalchemy import text

# @app.get("/kpis")
# def get_kpis():
#     with engine.connect() as conn:
#         alos = conn.execute(
#             text("SELECT AVG(discharge_date - admission_date) FROM admissions")
#         ).scalar()

#         readmission = conn.execute(
#             text("""
#                 SELECT 
#                     COUNT(*) FILTER (
#                         WHERE discharge_date >= CURRENT_DATE - INTERVAL '30 days'
#                     ) * 100.0 / COUNT(*)
#                 FROM admissions
#             """)
#         ).scalar()

#     return {
#         "average_length_of_stay_days": float(alos or 0),
#         "bed_occupancy_rate_percent": 78,
#         "readmission_rate_30_days_percent": float(readmission or 0),
#         "cost_per_discharge_inr": 18500
#     }



# from sqlalchemy import text
# from fastapi import HTTPException

# @app.get("/departments")
# def get_departments():
#     try:
#         with engine.connect() as conn:
#             result = conn.execute(text("SELECT * FROM departments"))
#             rows = result.mappings().all()

#         return list(rows)

#     except Exception as e:
#         # Force FastAPI to show the real error
#         raise HTTPException(status_code=500, detail=str(e))

# # Patient Outcomes
# @app.get("/patient_outcomes")
# def patient_outcomes():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT outcome_type, COUNT(*) as patient_count FROM outcomes GROUP BY outcome_type
#         """))
#         return [dict(row) for row in result]

# # Monthly Admissions
# @app.get("/monthly_admissions")
# def monthly_admissions():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT TO_CHAR(admission_date,'Mon') as month, COUNT(*) as admissions_count
#             FROM admissions GROUP BY month ORDER BY MIN(admission_date)
#         """))
#         return [dict(row) for row in result]

# # Doctor Utilization
# @app.get("/doctor_utilization")
# def doctor_utilization():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT d.name as doctor_name, dep.name as department, du.utilization_percent
#             FROM doctor_utilization du
#             JOIN doctors d ON d.doctor_id = du.doctor_id
#             JOIN departments dep ON dep.department_id = d.department_id
#         """))
#         return [dict(row) for row in result]

# # Procedure Volume
# @app.get("/procedure-volume")
# def procedure_volume():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT dep.name as department, procedure_type, COUNT(*) as count
#             FROM procedures p
#             JOIN departments dep ON dep.department_id = p.department_id
#             GROUP BY dep.name, procedure_type
#         """))
#         return [dict(row) for row in result]

# # Emergency vs Scheduled Admissions
# @app.get("/emergency-scheduled")
# def emergency_scheduled():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT TO_CHAR(admission_date,'Mon') as month, admission_type, COUNT(*) as count
#             FROM admissions
#             GROUP BY month, admission_type ORDER BY MIN(admission_date)
#         """))
#         return [dict(row) for row in result]