import sys
import os
from ori_finder import find_ori
from site_and_markers import parse_markers, GENE_DB

def read_fasta(path):
    with open(path, 'r') as f:
        return "".join(line.strip() for line in f if not line.startswith(">"))

def main():
    if len(sys.argv) < 3:
        print("Usage: python Codes/main.py Input/pUC19.fa Input/Design_pUC19.txt")
        return

    input_fasta = sys.argv[1]
    design_file = sys.argv[2]
    markers_file = "Input Files/markers.tab"

    # 1. Find ORI
    genome = read_fasta(input_fasta)
    ori_seq = find_ori(genome)

    # 2. Add Default Replication Genes (repABC) + Spacer
    defaults = GENE_DB["repa"] + GENE_DB["repb"] + GENE_DB["repc"]
    spacer = GENE_DB["spacer"]

    # 3. Add Features from Design File
    markers_dict = parse_markers(markers_file)
    design_seq = ""
    with open(design_file, 'r') as f:
        for line in f:
            if "," in line:
                _, feature = [x.strip().lower() for x in line.split(",")]
                lookup = feature.replace(" ", "")
                if lookup in markers_dict:
                    design_seq += markers_dict[lookup]
                elif lookup in GENE_DB:
                    design_seq += GENE_DB[lookup]

    # 4. Final Construction (ORI + Default Genes + Spacer + Design + Terminal)
    final_plasmid = ori_seq + defaults + spacer + design_seq + GENE_DB["terminal_marker"]

    # 5. Write Output
    output_folder = "Output Plasmid"
    output_path = os.path.join(output_folder, "Output.Fa")
    
    # Ensure the folder exists before writing the file
    os.makedirs(output_folder, exist_ok=True) 
    
    with open(output_path, "w") as f:
        f.write(f">Universal_Plasmid_Output\n{final_plasmid}\n")
        
    print(f"Success! Plasmid generated in {output_path}")

if __name__ == "__main__":
    main()