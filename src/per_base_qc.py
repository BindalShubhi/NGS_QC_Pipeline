from src.quality_metrics import phred_scores

def per_base_quality(reads):
    """
    Calculate mean Phred quality score at each base position
    """
    base_qualities = {}

    for read in reads:
        scores = phred_scores(read["quality"])

        for i, score in enumerate(scores):
            if i not in base_qualities:
                base_qualities[i] = []
            base_qualities[i].append(score)

    # CALCULATE MEAN QUALITY PER POSITION
    mean_per_base = {pos: sum(scores) / len(scores)
                     for pos, scores in base_qualities.items()
                     }
    return mean_per_base

def phred33_to_q(char):
    return ord(char) - 33

def collect_per_base_quality(reads):
    """
    Returns dict:
    position -> list of quality scores
    """

    per_base_q = {}

    for read in reads:
        quality = read["quality"]

        for i, qchar in enumerate(quality):
            q = phred33_to_q(qchar)
            pos = i + 1 # 1-based position

            if pos not in per_base_q:
                per_base_q[pos] = []

            per_base_q[pos].append(q)

    return per_base_q
