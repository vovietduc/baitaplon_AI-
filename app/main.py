"""Streamlit entry point for AI Smart EV Route Planner."""
import streamlit as st

st.set_page_config(page_title="AI Smart EV Route Planner", page_icon="🔋", layout="wide")
st.title("AI Smart EV Route Planner")
st.caption("Energy-constrained EV route planning with Search, Logic, Agent and Machine Learning")
st.info("Repository scaffold is ready. Search, Agent, Logic and ML modules are being developed in parallel.")
st.subheader("Project status")
col1,col2,col3=st.columns(3)
col1.metric("Team members", "5")
col2.metric("Energy scenarios", "3")
col3.metric("Main search", "A* + energy")
st.markdown("Use the pages in the sidebar to explore the project modules as they are implemented.")
