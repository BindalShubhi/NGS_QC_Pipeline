import streamlit as st
import tempfile
from src.main import run_pipeline

st.title("NGS QC PIPELINE")

uploaded_file = st.file_uploader("Upload FASTQ file", type=["fastq"])

if uploaded_file:
    sample_name = st.text_input("Sample name", "test_sample")


    if st.button("Run pipeline"):
       with tempfile.NamedTemporaryFile(delete=False, suffix=".fastq") as tmp:
           tmp.write(uploaded_file.read())
           fastq_path = tmp.name

with st.spinner("Running pipeline..."):
    qc, trim_report = run_pipeline(fastq_path, sample_name)

st.success("Pipeline Finished")

st.subheader("QC Summary")
st.json(qc)

st.subheader("Trimming Report")
st.write(trim_report)
