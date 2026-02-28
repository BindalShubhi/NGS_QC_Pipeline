import os
from src.fastq_reader import read_fastq
from src.quality_metrics import mean_quality
from src.per_base_qc import per_base_quality
from src.plots import plot_per_base_quality
from src.trimming import quality_trim_reads
from src.writers import write_fastq
from src.trimming import sliding_window_trim_reads
from src.read_stats import get_read_lengths
from src.plots import plot_read_length_distribution
from src.per_base_qc import collect_per_base_quality
from src.plots import plot_per_base_quality_boxplot
from src.qc_report import evaluate_qc
from src.qc_html_report import write_qc_html_report




BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FASTQ_PATH = os.path.join(BASE_DIR, "data", "sample.fastq")
QC_HTML = os.path.join(BASE_DIR,"results","qc_report.html")

reads = read_fastq(FASTQ_PATH)

print("Total reads:", len(reads))
print("-" * 50)

# ---------------------
# PER-READ QC
# ---------------------

for read in reads:
    read_id = read["id"]
    seq = read["sequence"]
    qual = read["quality"]

    avg_q = mean_quality(qual)

    
    print(f"{read_id} | Length: {len(seq)} | Mean Q-score: {avg_q:.2f}")

before_lengths = get_read_lengths(reads)

# ---------------------
# PER-BASE QC
# ---------------------

print("\nPer-base mean quality")
print("-" * 50)

per_base_q = per_base_quality(reads)

for pos in sorted(per_base_q):
    print(f"Position {pos + 1}: Mean Q = {per_base_q[pos]:.2f}")

# ----------------
# PLOTS
# ----------------
plot_per_base_quality(per_base_q)

# ----------------
# TRIMMING
# ----------------
print("\nTrimming low-quality bases...")
trimmed_reads, trim_report = quality_trim_reads(reads, min_q=20, min_len=20)

print(f"Reads before trimming: {len(reads)}")
print(f"Reads after trimming: {len(trimmed_reads)}")

TRIMMED_FASTQ = os.path.join(BASE_DIR, "results", "trimmed.fastq")
write_fastq(trimmed_reads, TRIMMED_FASTQ)

print("Trimmed FASTQ saved to:", TRIMMED_FASTQ)

print("\nTrimming summary (per read)")
print("-" * 60)

for r in trim_report:
    status = "TRIMMED" if r["trimmed"] else "UNCHANGED"

    print(f"{r['id']} |" f"Original: {r['original_length']} |" f"Trimmed: {r['trimmed_length']} |" f"Removed: {r['bases_removed']} | " f"{status}")

print("\nSliding-window trimming...")

sw_trimmed_reads, trimming_report = sliding_window_trim_reads(reads, window_size=4, min_q= 20, min_len= 20)
print("\nTrimming Report:")
print("-" * 40)
for r in trimming_report:
    print(f"{r['id']} | Before:{r['before']} | "f"After: {r['after']} | Trimmed bases: {r['trimmed']}")
    
print(f"Reads before sliding-window trimming: {len(reads)}")
print(f"Reads after sliding-window trimming: {len(sw_trimmed_reads)}")

for r in sw_trimmed_reads:
    r["mean_q"] = mean_quality(r["quality"])

SW_FASTQ = os.path.join(BASE_DIR, "results", "sliding_window_trimmed.fastq")
write_fastq(sw_trimmed_reads, SW_FASTQ)

print("Sliding-window trimmed FASTQ saved to:", SW_FASTQ)

after_lengths = get_read_lengths(sw_trimmed_reads)

print("\nRead Length Comparison")
print("-" * 40)
print(f"Before trimming: min={min(before_lengths)}, max={max(before_lengths)}, avg={sum(before_lengths)/len(before_lengths):.2f}")
print(f"After trimming:  min={min(after_lengths)}, max={max(after_lengths)}, avg={sum(after_lengths)/len(after_lengths):.2f}")

trimmed_ids = {r["id"] for r in trimmed_reads}

print("Reads kept after trimming:", trimmed_ids)
print("Reads removed:", set(r["id"] for r in reads) - trimmed_ids)

before_lengths = [len(r["sequence"]) for r in reads]
after_lengths = {len(r["sequence"]) for r in sw_trimmed_reads}

print("\nQC Interpretation:")
print("- Shorter reads after trimming = low-quality tails removed")
print("- Shift in distribution confirms trimming effectiveness")
print("- Reads removed entirely failed min length threshold\n")

plot_read_length_distribution(before_lengths, after_lengths)

print("\nGenerating per-base quality boxplot...")

per_base_q = collect_per_base_quality(reads)
plot_per_base_quality_boxplot(per_base_q)

qc = evaluate_qc(reads, sw_trimmed_reads)

print("\nQC SUMMARY")
print("-" * 40)
for k, v in qc.items():
    print(f"{k}: {v}")

sample_name = "test_sample"
write_qc_html_report(qc, QC_HTML, sample_name)
print(f"QC HTML report saved to: {QC_HTML}")

def run_pipeline(fastq_path, sample_name):
    reads = read_fastq(fastq_path)

    print("Total reads:", len(reads))

    before_lengths = get_read_lengths(reads)

    per_base_q = per_base_quality(reads)
    plot_per_base_quality(per_base_q)

    trimmed_reads, trim_report = quality_trim_reads(reads, min_q=20, min_len=20)

    sw_trimmed_reads, trimming_report = sliding_window_trim_reads(reads, window_size= 4, min_q=20, min_len=20)

    after_lengths = get_read_lengths(sw_trimmed_reads)
    qc = evaluate_qc(reads, sw_trimmed_reads)
    write_qc_html_report(qc, QC_HTML, sample_name)

    return qc, trim_report

if __name__ == "__main__":
    run_pipeline(FASTQ_PATH, "test_sample")