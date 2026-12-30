def read_fasta(path):
    sequence = ""

    with open(path, "r") as file:
        for line in file:
            # skip FASTA header lines
            if line[0] != ">":
                sequence = sequence + line.strip().upper()

    return sequence


def gc_content(sequence):
    if len(sequence) == 0:
        return 0

    g_count = sequence.count("G")
    c_count = sequence.count("C")
    total_gc = g_count + c_count

    percent = total_gc / len(sequence) * 100
    return percent


def minimum_skew(genome):
    score = 0
    skew = [0]  # value before the first base
    for letter in genome:
        if letter == "G":
            score = score + 1
        if letter == "C":
            score = score - 1
        skew.append(score)

    # the minimum suggests the origin of replication
    smallest = min(skew)

    result = []
    for i in range(len(skew)):
        if skew[i] == smallest:
            result.append(i)

    return result


sequence = read_fasta("E_coli.txt")
print(f"Genome length: {len(sequence)}")
print(f"GC content: {gc_content(sequence):.2f}%")
print(f"Minimum skew positions: {minimum_skew(sequence)}")