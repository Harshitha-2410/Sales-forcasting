import streamlit as st
import pandas as pd
import requests
import plotly.express as pl

st.title("Sales forcasting")

st.set_page_config(page_title="Sales forcasting",layout="wide")

tab1,tab2,tab3=st.tabs(["Forcasting","Inventory","Sentiment Analysis"])

with tab1:
    st.header("Forecasting")
    productid=st.text_input("Enter the product id")
    if st.button("Forecast"):
        res=requests.get(f"http://127.0.0.1:8000/fore/{productid}")
        if res.status_code==200:
            df=pd.DataFrame(res.json())
            st.success("Successfully loaded")

            grp=pl.line(df,x="ds",y="yhat",title="Next 30 days Forecasting")
            st.plotly_chart(grp)
            st.dataframe(df)
        else:
            st.error("Product id not found")

with tab2:
    st.header("Inventory")
    productid=st.text_input("Enter product id")
    if st.button("Give Inventory details"):
        res=requests.get("http://127.0.0.1:8000/inventory/{productid}")
        response=res.json()
        st.write(f"Product Id:{productid}")
        st.write("Current Quantity:",{response['Current Quatity']})
        st.write("Daily Avg:",{response['Daily Avg']})
        st.write("Reorder Quantity:",{response['Reorder Quantity']})

with tab3:
    st.header("Sentiment Analysis")
    text=st.text_area("Enter the text")
    if st.button("Analyse"):
        res=requests.post("http://127.0.0.1:8000/analysis",json={"text":text})
        response=res.json()
        st.write("Text:",response["text"])
        st.write("Sentiment:",response["Sentiment"])
        st.write("Statement:",response["Statement"])

