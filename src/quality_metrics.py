def phred_scores(quality_string):
    """
    Convert FASTQ quality string to list of Phred scores (Phred + 33)
    """

    return [ord(char) - 33 for char in quality_string]

def mean_quality(quality_string):
    """
    Calculate mean Phred quality score for a read
    """

    scores = phred_scores(quality_string)
    return sum(scores) / len(scores)
