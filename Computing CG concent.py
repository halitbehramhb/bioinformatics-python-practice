
 def solve_gc(data):
     fragments= data.strip().split('>')
     gc_results={}

     for frag in fragments:
         if not frag: continue

         lines= frag.splitlines()
         id=lines[0]
         seq= "".join(lines[1:])

         gc_val= (seq.count('G')+seq.count('C'))/len(seq) *100
         gc_results[id]=gc_val

         best_id= max(gc_results.keys(),key=gc_results.get)
         return  f" {best_id}\n{gc_results[best_id]:.6f}



fasta_data=""

print(solve_gc(fasta_data))