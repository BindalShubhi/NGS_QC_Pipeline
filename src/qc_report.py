def compute_mean_q(qual_string):
    #FASTQ  uses Phred+33 encoding
    return sum(ord(c) - 33 for c in qual_string) / len(qual_string)
def evaluate_qc(original_reads, trimmed_reads):
    report = {}

    total_reads = len(original_reads)
    kept_reads = len(trimmed_reads)
    retention_pct = (kept_reads / total_reads) * 100 if total_reads else 0
# COMPUTE MEAN QUALITY SAFETY
    mean_q = sum(compute_mean_q(r["quality"]) for r in trimmed_reads) / kept_reads if kept_reads else 0
    mean_len = sum(len(r["sequence"]) for r in trimmed_reads) / kept_reads if kept_reads else 0

    # Quality score assessment
    if mean_q >= 30:
        report["quality"] = "PASS"
    elif mean_q >= 20:
        report["quality"] = "WARN"
    else:
        report["quality"] = "FAIL"

    # Retention assessment
    if retention_pct >= 80:
        report["retention"] = "PASS"
    elif retention_pct >= 50:
        report["retention"] = "WARN"
    else:
        report["retention"] = "FAIL"

    # Length assessment
    if mean_len >= 50:
        report["length"] = "PASS"
    elif mean_len >= 30:
        report["length"] = "WARN"
    else:
        report["length"] = "FAIL"
    

    # Overall verdict
    if "FAIL" in report.values():
        report["overall"] = "FAIL"
    elif "WARN" in report.values():
        report["overall"] = "WARN"
    else:
        report["overall"] = "PASS"

    report["total_reads"] = total_reads
    report["reads_retained"] = kept_reads
    report["retention_pct"] = round(retention_pct, 2)
    report["mean_quality"] = round(mean_q, 2)
    report["mean_length"] = round(mean_len, 2)

    return report

