"""Regression evaluation metrics."""
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

def regression_metrics(y_true,y_pred) -> dict[str,float]:
    return {"mae":float(mean_absolute_error(y_true,y_pred)),"rmse":float(np.sqrt(mean_squared_error(y_true,y_pred)))}
