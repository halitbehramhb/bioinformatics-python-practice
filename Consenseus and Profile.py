import sys
from cgi import print_form

import numpy as np

def read_fasta(filename):
    sequences = []
    with open(filename,'r') as f:
        current_seq=""
        for line in f:
            if line.startswith(">"):
                if current_seq:
                    sequences.append(current_seq)
                current_seq=""
            else:
                current_seq+=line.strip()
        sequences.append(current_seq)
    return sequences



seqs= read_fasta()
matrix= np.array([list(s) for s in seqs])
bases="ATGC"

profile= { b: (matrix== b).sum(axis=0) for b in bases }
consensus= "".join((bases[i] for i in np.argmax([profile[b] for b in bases], axis=0))


print(consensus)
for in bases:
    print(f"{b}: {''.join(map(str,profile[b]))}")







