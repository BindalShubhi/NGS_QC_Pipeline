import matplotlib.pyplot as plt

def plot_per_base_quality(per_base_q):
    """
    Plots mean quality score at each base position
    """

    positions = list(per_base_q.keys())
    mean_q = list(per_base_q.values())

    plt.figure(figsize=(10,5))
    plt.plot(positions, mean_q, marker="o")
    plt.xlabel("Base position")
    plt.ylabel("Mean Phred Quality Score")
    plt.title("Per-base Sequence Quality")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


def plot_read_length_distribution(before_lengths, after_lengths):
    """
    Plots read length distribution before and after trimming
    """

    plt.figure(figsize=(10,5))

    plt.hist(before_lengths, bins=20, alpha=0.6, label= "Before Trimming")
    plt.hist(after_lengths, bins=20, alpha=0.6, label="After Trimming")
    plt.xlabel("Read Length")
    plt.ylabel("Number of Reads")
    plt.title("Read Length Distribution (Before vs After Trimming)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

def plot_per_base_quality_boxplot(per_base_q):
    positions = sorted(per_base_q.keys())
    data = [per_base_q[pos] for pos in positions]

    plt.figure(figsize=(12,6))
    plt.boxplot(data, positions=positions, showfliers=False)

    plt.xlabel("Base position")
    plt.ylabel("Phred Quality Score")
    plt.title("Per-base Sequence Quality (FastQC-style)")
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.show()
