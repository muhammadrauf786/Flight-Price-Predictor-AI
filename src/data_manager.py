import os
import pandas as pd
from datetime import datetime

class DataManager:
    def __init__(self, filename="flight_data.csv"):
        self.filename = filename

    def save_record(self, record):
        if os.path.exists(self.filename):
            df = pd.read_csv(self.filename)
            new_df = pd.DataFrame([record])
            df = pd.concat([df, new_df], ignore_index=True)
        else:
            df = pd.DataFrame([record])
            
        df.to_csv(self.filename, index=False)
        print(f"Saved record to {self.filename}")

    def get_history(self, origin, dest, flight_date):
        if not os.path.exists(self.filename):
            return []
            
        df = pd.read_csv(self.filename)
        filtered = df[(df['origin'] == origin) & (df['dest'] == dest) & (df['flight_date'] == flight_date)]
        return filtered.to_dict('records')
