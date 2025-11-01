
import requests, pandas as pd, os
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("DATA_GOV_API_KEY")

def fetch_crop_data():
    url = f"https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?api-key={API_KEY}&format=json&limit=20000"
    r = requests.get(url).json()
    return pd.DataFrame(r["records"])

def fetch_rainfall_data():
    url = f"https://api.data.gov.in/resource/431107ca-3df2-49b6-9c1e-885f0f3fd846?api-key={API_KEY}&format=json&limit=20000"
    r = requests.get(url).json()
    return pd.DataFrame(r["records"])
