
import streamlit as st, pandas as pd
from modules.fetch_data import fetch_crop_data, fetch_rainfall_data
from modules.preprocess import clean_crop, clean_rain
from modules.query_engine import compare_rain, top_crops
from modules.utils import parse_question

st.title("Samarth Agri Climate Q&A System")

@st.cache_data
def load():
    crop = clean_crop(fetch_crop_data())
    rain = clean_rain(fetch_rainfall_data())
    return crop, rain

crop, rain = load()

q = st.text_input("Ask a question about crops and rainfall")

if q:
    task = parse_question(q)
    if task == "compare_rain":
        s1 = st.text_input("State 1")
        s2 = st.text_input("State 2")
        n = st.number_input("Years", 1, 20, 5)
        if st.button("Submit"):
            res, src = compare_rain(rain, s1, s2, n)
            st.write(res)
            st.caption(f"Source: {src}")
    elif task == "top_crops":
        s = st.text_input("State Name")
        crop_name = st.text_input("Crop Name")
        n = st.number_input("Top N", 1, 10, 3)
        if st.button("Submit"):
            res, src = top_crops(crop, s, crop_name, n)
            st.write(res)
            st.caption(f"Source: {src}")
    else:
        st.write("Query not recognized")
