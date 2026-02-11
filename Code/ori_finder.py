def find_ori(sequence):
    """Detects ORI using GC Skew cumulative minimum."""
    skew = 0
    min_skew = 0
    ori_pos = 0
    for i, base in enumerate(sequence):
        if base == 'G': skew += 1
        elif base == 'C': skew -= 1
        if skew < min_skew:
            min_skew = skew
            ori_pos = i
    # Return 500bp window starting from the found point
    return sequence[ori_pos : ori_pos + 500]