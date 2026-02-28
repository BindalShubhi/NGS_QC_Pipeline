from datetime import datetime
def write_qc_html_report(qc, output_path, sample_name):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html = f"""
<html>
<head>
      <title>NGS QC Report</title>
      <style>
          body {{
              font-family: Arial, sans-serif;
              margin: 40px;
          }}
          h1 {{
               color: #2c3e50;
          }}
          .pass {{ color: green; font-weight: bold; }}
          .warn {{ color: orange; font-weight: bold; }}
          .fail {{ color: red; font-weight: bold; }}
          table{{
                border-collapse: collapse;
                width: 60%;
          }}
          th, td{{
                border: 1px solid #ccc;
                padding: 8px;
                text-align: left;
          }}
          th{{
              background-color: #f4f4f4;
          }}
        </style>
    </head>
    <body>

    <h1>NGS Quality Control Report</h1>
    
    <p><strong>Sample:</strong>{sample_name}</p>
    <p><strong>Generated:</strong>{timestamp}</p>

    <h2>Summary Statistics</h2>
    <table>
        <tr><th>Total Reads</th><td>{qc['total_reads']}</td></tr>
        <tr><th>Reads Retained</th><td>{qc['reads_retained']}</td></tr>
        <tr><th>Retention (%)</th><td>{qc['retention_pct']}</td></tr>
        <tr><th>Mean Read Length</th><td>{qc['mean_length']}</td></tr>
        <tr><th>Mean Quality Score</th><td>{qc['mean_quality']}</td></tr>
    </table>

    <h2>QC Assessment</h2>
    <table>
         <tr><th>Metric</th><th>Status</th></tr>
         <tr><td>Quality</td><td class="{qc['quality'].lower()}">{qc['quality']}</td></tr>
         <tr><td>Read Retention</td><td class="{qc['retention'].lower()}">{qc['retention']}</td></tr>
         <tr><td>Read Length</td><td class="{qc['length'].lower()}">{qc['length']}</td></tr>
         <tr><td><b>Overall</b></td><td class="{qc['overall'].lower()}"><b>{qc['overall']}</b></td>
         </tr>
    </table>

    <h2>Interpretation</h2>
    <ul>
       <li>PASS: Data is suitable for downstream analysis.</li>
       <li>WARN: Data usable, but trimming or caution advised.</li>
       <li>FAIL: Data quality insufficient; resequencing recommended.</li>
    </ul>

    </body>
    </html>
    """

    with open(output_path, "w") as f:
        f.write(html)

    