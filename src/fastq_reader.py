def read_fastq(file_path):
    reads = []

    with open(file_path, "r") as file:
        while True:
            header = file.readline()
            # ----------HANDLE EOF ----------
            if not header:
                break  # end of file

            header = header.strip()

            # ------------SKIP EMPTY LINES----------
            if not header:
                continue

            sequence = file.readline().strip()
            plus = file.readline().strip()
            quality = file.readline().strip()

            # -----------VALIDATION---------------
            if not header.startswith("@"):
                raise ValueError(f"Invalid FASTQ header: {header}")
            
            if plus != "+":
                raise ValueError(f"Missing '+' separator for {header}")
            
            if len(sequence) != len(quality):
                print("DEBUG:")
                print(header)
                print("Sequence length:", len(sequence))
                print("Quality length:", len(quality))
                raise ValueError(f"Sequence and quality length mismatch in {header}")
            
            reads.append({"id": header[1:], # remove'@'
                          "sequence": sequence, "quality": quality})
            
        return reads