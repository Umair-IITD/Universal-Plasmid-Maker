import os

GENE_DB = {
    "repa": "ATGGCACAACGCGGGCTGTTAGCCGCTATTCGGGCATCGGTCATCAGTGCGGGGCTGTTAGCCGCTATTCGGGCATCGGTC",
    "repb": "ATGGCAAAATAAACGGCGCTTTGTCGGTGTTCGGGCATCGGTCATCAGTGCGGGGCTGTTAGCCGCTATTCGGGCATCGGTC",
    "repc": "ATGGCAAAATAAACGGCGCTTTGTCGGTGTTCGGGCATCGGTCATCAGTGCGGGGCTGTTAGCCGCTATTCGGGCATCGGTC",
    "ampicillin": "ATGAGTATTCAACATTTCCGTGTCGCCCTTATTCCCTTTTTTGCGGCATTTTGCCTTCCTGTTTTTGCTCACCCAGAAACGC",
    "spacer": "GATCTAGAGGTACC",
    "terminal_marker": "TAATAA"
}

def parse_markers(file_path):
    m_dict = {}
    with open(file_path, 'r') as f:
        for line in f:
            if "|" in line and "Category" not in line and "---" not in line:
                cols = [c.strip() for c in line.split("|")]
                if len(cols) >= 4:
                    name = cols[2].split("(")[0].strip().lower()
                    desc = cols[3]
                    if "Recognizes" in desc:
                        seq = desc.split("Recognizes")[-1].split(",")[0].strip()
                        m_dict[name] = seq
    return m_dict