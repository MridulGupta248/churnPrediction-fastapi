import joblib
import pandas as pd

pipeline = joblib.load('final_pipeline.joblib')
model_version = '1.0'
def get_prediction(cust:dict):
     data =  cust.model_dump()
     
     df_data = pd.DataFrame([data])
     pred = pipeline.predict(df_data)
     prob = pipeline.predict_proba(df_data)[:,1]

     result_pred = pred[0].item()
     result_proba = prob[0].item()

     return {'prediction':result_pred,'probablity':result_proba}