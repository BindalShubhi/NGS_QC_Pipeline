def write_fastq(reads, output_path):
    with open(output_path, "w") as file:
        for read in reads:
            file.write(f"@{read['id']}\n")
            file.write(read["sequence"] + "\n")
            file.write("+\n")
            file.write(read["quality"] + "\n")