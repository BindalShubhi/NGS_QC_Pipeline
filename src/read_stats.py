def get_read_lengths(reads):
    """
    Returns a list of read lengths
    """
    return [len(read["sequence"]) for read in reads]