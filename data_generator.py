import numpy as np
import pandas as pd

def generate_data(n=200):
    np.random.seed(42)

    data = pd.DataFrame({
        "study_hours": np.random.randint(1, 10, n),
        "attendance": np.random.randint(50, 100, n),
        "assignments": np.random.randint(40, 100, n),
    })

    # performance score formula
    data["score"] = (
        data["study_hours"] * 10 +
        data["attendance"] * 0.3 +
        data["assignments"] * 0.5
    )

    # label
    conditions = [
        data["score"] >= 120,
        data["score"] >= 80
    ]
    choices = ["Excellent", "Pass"]

    data["result"] = np.select(conditions, choices, default="Fail")

    return data