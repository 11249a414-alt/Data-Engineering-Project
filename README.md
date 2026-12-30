\# Student Performance Data Processing and Analytics Pipeline



\## Project Overview

This project develops a Python-based data engineering pipeline to process and analyze student academic performance data.



\## Objectives

\- Load student datasets.

\- Clean and validate data.

\- Transform academic grades into performance categories.

\- Generate statistical summaries.

\- Create visualizations for academic performance.



\## Technologies Used

\- Python 3.12

\- Pandas

\- NumPy

\- Matplotlib

\- ReportLab



\## Dataset Source

UCI Machine Learning Repository – Student Performance Dataset



https://archive.ics.uci.edu/dataset/320/student



\## Project Structure

\- `data/` – Original datasets

\- `scripts/` – Python pipeline, visualization and report programs

\- `outputs/` – Cleaned student datasets

\- `reports/` – Analysis summaries and PDF report

\- `charts/` – Generated visualizations



\## Results

\- Mathematics records processed: 395

\- Portuguese records processed: 649

\- Average Mathematics grade: 10.42

\- Average Portuguese grade: 11.91

\- Three visualization charts generated.



\## How to Run



Install dependencies:



`py -3.12 -m pip install -r requirements.txt`



Run the pipeline:



`py -3.12 scripts/student\_pipeline.py`



Generate charts:



`py -3.12 scripts/visualize.py`



Generate PDF report:



`py -3.12 scripts/generate\_report.py`



\## Conclusion

The project demonstrates data loading, cleaning, transformation, analysis and visualization using Python.

