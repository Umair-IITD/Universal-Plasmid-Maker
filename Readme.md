# Universal Plasmid Maker

A bioinformatics tool designed to construct functional, broad-host-range plasmids from an unknown organism's genomic sequence. This project was developed for the **BBL434** course.

## Project Overview
The Universal Plasmid Maker identifies the biological Origin of Replication (ORI) from a provided genomic FASTA file and assembles a plasmid based on a custom design. Following the principles outlined in **Jain & Srivastava (FEMS, 2013)**, the tool automatically integrates essential replication machinery (*repABC*) to ensure the plasmid is functional across diverse bacterial hosts.



## Project Structure
```text
BBL434 Assignment1/
├── Code/
│   ├── main.py              # Main execution script
│   ├── ori_finder.py        # GC Skew algorithm for ORI detection
│   └── site_and_markers.py  # Dictionary and parsing for DNA features
├── Input Files/
│   ├── pUC19.fa             # Input organism/vector sequence
│   ├── Design_pUC19.txt     # User-defined plasmid layout
│   └── markers.tab          # Database of restriction sites and markers
└── Output Plasmid/          # Directory where final .Fa is generated
```



## Logic and Features
1. **Autonomous ORI Detection:** Uses a GC Skew cumulative minimum algorithm to locate the natural origin of replication in any input sequence.
2. **Broad Host Range (BHR) Capability:** Automatically appends the repA, repB, and repC initiation genes required for universal replication.
3. **Modular Construction:** Parses the Design.txt file to include only the user's requested markers and restriction sites.
4. **Site Filtering:** If a site (e.g., EcoRI) is omitted from the design file, the tool ensures it is excluded from the final construct.



## How to Run
Ensure you have Python installed. Navigate to the root directory and run the following command (use quotes for paths with spaces):

```powershell
python Code/main.py "Input Files/pUC19.fa" "Input Files/Design_pUC19.txt"
```



## Dependencies
- Python 3.x
- Standard Libraries: os, sys