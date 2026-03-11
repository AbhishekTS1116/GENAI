import streamlit as st
from langchain_helper import generate_rest_name_and_items

st.title("Restaurant Planner")

cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian","American","Mexican","Chinese","Japanese","Italian"))


if cuisine:
    response = generate_rest_name_and_items(cuisine)
    st.header(response['restaurant_name'])
    menu_items = response['menu_items'].split(",")

    st.write("**Menu Items**")
    for item in menu_items:
        st.write("-",item)