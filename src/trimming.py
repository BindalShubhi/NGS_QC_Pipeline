def phred33_to_q(char):
    return ord(char) - 33

def trim_read(sequence, quality, min_q=20):
    """
    Trims low-quality bases from the 3' end
    """
    trim_pos = len(quality)

    for i in reversed(range(len(quality))):
        q = phred33_to_q(quality[i])
        if q >= min_q:
            trim_pos = i+1
            break

    return sequence[:trim_pos], quality[:trim_pos]

def quality_trim_reads(reads, min_q=20, min_len=20):
    """
    Applies trimming to all reads
    """
    trimmed_reads = []
    trim_report = []

    for read in reads:
        original_len = len(read["sequence"])
        seq, qual = trim_read(read["sequence"], read["quality"], min_q)
        trimmed_len = len(seq)

        was_trimmed = trimmed_len < original_len

        trim_report.append({"id": read["id"], "original_length": original_len, "trimmed_length": trimmed_len, "bases_removed": original_len - trimmed_len, "trimmed": was_trimmed})


        if trimmed_len >= min_len:
            trimmed_reads.append({"id": read["id"], "sequence": seq, "quality": qual})
    return trimmed_reads, trim_report

def sliding_window_trim(sequence, quality, window_size=4, min_q=20):
    q_scores = [ord(c) - 33 for c in quality]

    for i in range(len(q_scores) - window_size + 1):
        window = q_scores[i:i + window_size]
        avg_q = sum(window) / window_size

        if avg_q < min_q:
            return sequence[:i], quality[:i]
    return sequence, quality

def sliding_window_trim_reads(reads, window_size=4, min_q=20, min_len=20):
    trimmed_reads = []
    trimming_report = []

    for read in reads:
        original_len = len(read["sequence"])
        seq, qual = sliding_window_trim(read["sequence"], read["quality"], window_size, min_q)
        
        trimmed_len = len(seq)

        trimming_report.append({"id": read["id"], "before":original_len, "after": trimmed_len, "trimmed": original_len - trimmed_len})

        if trimmed_len >= min_len:
            trimmed_reads.append({"id": read["id"], "sequence": seq, "quality": qual})


    return trimmed_reads, trimming_report