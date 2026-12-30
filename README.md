# DNA Sequence Analyzer

I built this while studying Bioinformatics I on Coursera.

It reads the E. coli genome and finds:

- Genome length
- GC content
- Minimum GC skew, which points to where replication starts

## How to run

Put `E_coli.txt` in the same folder, then:

    python analyzer.py

## Results

- Length: 4,639,675 bp
- GC content: 50.79%
- Minimum skew: 3,923,620 to 3,923,623

## Next

Search for DnaA boxes near this position.
