import streamlit as st
from streamlit_pdf_viewer import pdf_viewer

st.title("My PDF Viewer")


pdf_viewer("javaref.pdf", width=700, height=800)
