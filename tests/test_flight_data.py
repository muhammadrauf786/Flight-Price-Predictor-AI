import pytest
from src.data_manager import DataManager
import os

def test_data_manager():
    dm = DataManager("test_flights.csv")
    if os.path.exists("test_flights.csv"):
        os.remove("test_flights.csv")
        
    dm.save_record({"origin": "A", "dest": "B", "flight_date": "2024", "price": 100})
    history = dm.get_history("A", "B", "2024")
    assert len(history) == 1
    assert history[0]["price"] == 100
    
    if os.path.exists("test_flights.csv"):
        os.remove("test_flights.csv")
