NGS QC Pipeline
A Research-Oriented Tool for Quality Assessment and Preprocessing of FASTQ Sequencing Data

Overview
The NGS QC Pipeline is a Python-based bioinformatics workflow developed to perform systematic quality control and preprocessing of next-generation sequencing (NGS) reads stored in FASTQ format. The pipeline integrates read parsing, quality metric computation, trimming evaluation, and automated reporting within a modular framework designed for transparency and reproducibility.

Sequencing data quality assessment represents a critical first step in genomic analysis pipelines, influencing downstream tasks such as alignment, variant detection, transcript quantification, and biomarker discovery. This tool provides an accessible yet methodologically structured environment for evaluating sequencing datasets prior to downstream analysis.

The project reflects an effort to translate theoretical understanding of sequencing quality into a practical, extensible computational workflow suitable for research and educational settings.

Scientific Motivation
High-throughput sequencing experiments generate large volumes of raw reads whose quality varies due to sequencing chemistry, instrument performance, and library preparation artifacts. Rigorous quality control ensures:

Detection of low-quality datasets
Assessment of read retention after preprocessing
Identification of potential technical biases
Improved reliability of downstream analyses

This pipeline was developed to provide a transparent implementation of core QC concepts, emphasizing interpretability and reproducibility.

Objectives
The project aims to:
-Implement reproducible QC workflows for FASTQ data
-Compute biologically meaningful read quality metrics
-Provide automated quality classification using defined thresholds
-Demonstrate modular design principles in scientific programming
-Support exploratory analysis of sequencing datasets
-Serve as a foundation for extended genomic analysis pipelines

Core Functionality

FASTQ Parsing
-Robust parsing of sequencing reads and quality scores
-Support for standard FASTQ structure
-Handling of irregular or incomplete entries

Quality Metric Computation
-Mean Phred quality score estimation
-Read length distribution analysis
-Retention percentage calculation
-Dataset-level QC summarization

Quality Classification
-PASS / WARN / FAIL evaluation framework
-Threshold-based interpretation of sequencing quality
-Overall dataset quality verdict

Trimming Evaluation
-Assessment of read retention following filtering
-Quantitative reporting of preprocessing effects

User Interface

Graphical Interface

The pipeline is accessible through an interactive browser-based interface built using Streamlit, enabling users to execute QC workflows without requiring command-line interaction.

Capabilities include:
-FASTQ upload
-Automated pipeline execution
-Real-time metric reporting
-Interpretation-ready summaries

Installation
pip install -r requirements.txt

Launch via: run_ngs_qc.bat

Pipeline Workflow

1. Input FASTQ file ingestion
2. Read parsing and validation
3. Quality metric computation
4. Trimming and filtering assessment
5. QC classification
6. Report generation

Output Metrics
Total reads processed
Reads retained after preprocessing
Retention percentage
Mean read quality score
Mean read length
Quality classification labels
Overall QC verdict

Project Structure

ngs-qc-pipeline/
├── src/
│ ├── main.py # Pipeline orchestration
│ ├── qc_report.py # QC evaluation algorithms
│ ├── trimming.py # Read filtering logic
│ └── utils.py # Supporting utilities
├── app.py # Streamlit interface
├── sample_data/ # Example datasets
├── run_ngs_qc.bat # Launcher
├── requirements.txt
└── README.md

Methodological Notes

Quality scores are interpreted using Phred-scale conventions commonly used in sequencing analysis. Dataset-level metrics are computed as aggregate summaries across retained reads, providing a simplified overview suitable for rapid quality assessment.

The pipeline prioritizes clarity of computation over optimization, making it suitable for instructional use and iterative development.

Reproducibility

The workflow is fully reproducible and can be executed locally using the provided dependency specification. All analysis steps are deterministic given identical inputs.

Research Context

This project forms part of ongoing exploration into building transparent computational workflows for biological data analysis, with potential applications in sequencing-based biomarker discovery and translational genomics research.

Author

Shubhi Bindal
M.Sc. Biochemistry
Interest: Bioinformatics and Computational Biology

Notes

This repository focuses on sequencing quality assessment as an independent module within broader NGS workflows. It is intended as both a learning platform and a foundation for future research-oriented pipeline development.
