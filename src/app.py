import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.documents import Document
import weather
import state_name

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatOllama(model="phi:latest", temperature=0)

def process_agri_advice(input_city, soil_file):
    # Step 1: Fetch weather data
    weather_data = weather.get_weather(input_city)
    
    # Step 2: Get state name
    state = state_name.get_state_name(input_city)

    # Step 3: Prepare prompt for weather analysis
    data_for_prompt = f"""
Location: {input_city}, {state}, India
Weather Data:
{weather_data}
"""
    messages_weather = [
        SystemMessage(
            content="You are an agricultural assistant who helps farmers make irrigation decisions based on weather data."
        ),
        HumanMessage(
            content=f"""Here is the weather data:
{data_for_prompt}

Please advise:
1. Should the farmer irrigate now?
2. What should they do?
3. Provide the name of the city and state.
4. What is the current weather condition?
5. Why? (Use the values like temperature, rainfall, and humidity from the data)
"""
        )
    ]
    weather_response = llm.invoke(messages_weather)

    # Step 4: Load and process soil data
    soil_df = pd.read_excel(soil_file)
    weather_doc = Document(page_content=weather_response.content, metadata={"source": "weather"})

    # Convert each soil row to Document
    soil_docs = [
        Document(
            page_content=row.to_string(),
            metadata={"state": row["State"], "source": "soil"}
        )
        for _, row in soil_df.iterrows()
    ]
    filtered_soil_docs = [doc for doc in soil_docs if doc.metadata.get("state") == state.upper()]

    # Step 5: Generate context and send final LLM prompt
    all_docs = [weather_doc] + filtered_soil_docs
    context = "\n\n".join([doc.page_content for doc in all_docs])

    messages = [
        ("system", "You are an expert agronomist. Based on soil and weather data, suggest the best crops to grow."),
        ("human", f"""The following is the data:

{context}

Please advise:
1. Crops to grow?
2. Irrigate now or not?
3. Future actions?
4. Why?
""")
    ]

    final_response = llm.invoke(messages)
    return final_response.content

# Streamlit UI
st.title("🧠 Smart Agriculture Assistant")
input_city = st.text_input("Enter the city name:")
soil_file = st.file_uploader("Upload Soil Data (.xlsx):", type=["xlsx"])

if st.button("Analyze"):
    if input_city and soil_file:
        with st.spinner("Processing..."):
            result = process_agri_advice(input_city, soil_file)
            st.subheader("🌾 Expert Agronomist Advice:")
            st.write(result)
    else:
        st.warning("Please provide both city name and soil data file.")
