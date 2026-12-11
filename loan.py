from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class loanapplication(BaseModel):
    age: int
    income: float
    loan_amount: float
    empolyement_years: int

@app.post("/predict")
def predict_loan(application: loanapplication):

    if application.income > 50000 and application.empolyement_years > 2:
        decision = "approved"
    else:
        decision = "rejected"
    return {
        "application_age":application.age,
        "decision":decision
    }
    #we have to first train the ai for working of this loanapplication