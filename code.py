import tkinter as tk
from tkinter import filedialog  #for gui interface and csv file uppload


# dictiony codon wali
codon_dict = {
    "UUU": "F", "UUC": "F",
    "UUA": "L", "UUG": "L", "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "AUU": "I", "AUC": "I", "AUA": "I",
    "AUG": "M",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S", "AGU": "S", "AGC": "S",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "UAU": "Y", "UAC": "Y",
    "CAU": "H", "CAC": "H",
    "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N",
    "AAA": "K", "AAG": "K",
    "GAU": "D", "GAC": "D",
    "GAA": "E", "GAG": "E",
    "UGU": "C", "UGC": "C",
    "UGG": "W", #sjsjjssjjskskskskskskkssks
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R", "AGA": "R", "AGG": "R",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
    "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"
}

# transltinggggg
def translate(rna):
    protein = []
    startfound = False #by default yay likh dain gay cuz yeah aug milay ga tou kuch hoga na
    for i in range(0, len(rna)-2, 3):
        codon = rna[i:i+3]
        # detect start codon

        if codon == "AUG":
            startfound = True
        if not startfound:
           continue
        amino = codon_dict.get(codon, "")

        if amino == "STOP": # ub dictionaey may specific stop codons tHay aur unkay bases pay translation hogi
            break
        if amino != "STOP":
            protein.append(amino)
    return "".join(protein)








def complement(dstring):#for reversecomplement translation, we directly call this instead of translate because first we have t make an rna
     rstring = ""
     for i in dstring:
        if i == "A":
            rstring += "U"
        elif i == "T":
            rstring += "A"
        elif i == "C":
            rstring += "G"
        elif i == "G":
            rstring += "C"
        elif i == "U":
            rstring += "A"
     protein = translate(rstring)
     return protein


def rf(string): #this is for both rna and dna
  r1=""
  r2=""
  r3=""
  r4=""
  r5=""
  r6=""
  print("printing proteins of all forward reading frames:")
  for i in range(0,len(string)):
    r1 += string[i]

  for i in range(1,len(string)):
    r2 += string[i]

  for i in range(2,len(string)):
    r3 += string[i]

  print("R1:" , translate(r1))
  print("R2:" , translate(r2))
  print("R3:" , translate(r3))

  print("printing all reverse reading frames:")
  rev = string[::-1]

  for i in range(0,len(rev)):
    r4 += rev[i]

  for i in range (1,len(rev)):
    r5 += rev[i]

  for i in range(2,len(rev)):
    r6 += rev[i]

  print("R4:" , complement(r4))
  print("R5:" , complement(r5))
  print("R6:" , complement(r6))


# function to get iinput 1 or 2

def enter():
    n = int(input("\nEnter 1 for DNA sequence, 2 for RNA sequence or 3 for uploading a file: "))
    # wwee have 3 states the client can choose from now, first dna
    if n == 1:
        dstring = input("Enter DNA string: ").upper()
        # validation
        for d in dstring:
            if d not in ('A','C','T','G'):
                print("Invalid sequence.")
        # Transcription karaingay DNA TO RNA
        rna = dstring.replace("T", "U")
        print("RNA sequence:", rna)
        # Translation
        protein = translate(rna)
        print("Protein:", protein)
        return rna

    # ub doosra case jahan rna select horaha hai
    elif n == 2:
        rstring = input("Enter RNA string: ").upper()

        # validation
        for r in rstring:
            if r not in ('A','C','U','G'):
                print("Invalid RNA sequence.")
        # Translation
        protein = translate(rstring)
        print("Protein:", protein)
        return rstring

    elif n == 3:
      from google.colab import files
      uploaded = files.upload() # Ye browse button dikhaye ga
      # Dictionary se content nikalne ke liye loop (halankay file 1 hi hogi)
      for filename in uploaded.keys():
          # Bytes ko string mein convert karein aur uppercase kar dein
          data = uploaded[filename].decode("utf-8")
          print(f"\nFile '{filename}' successfully uploaded.")

          if 'U' in data:
            # It's already RNA
            print("RNA detected in file.")
            rna = data
            protein = translate(rna)
            print("Protein Found:", protein)
            return rna
          else:
            # It's DNA, convert to Coding RNA (T -> U)
            print("DNA detected in file. Converting to RNA...")
            rna = data.replace("T", "U")
            protein = translate(rna)
            print("Protein Found:", protein)
            return rna

    else:
      print("Invalid choice")
      return ""




# -mp
seq = enter()
print("Displayed above is result of one reading frame.")
x= int(input("If you want to see all 6 reading frames, press 4"))
if x == 4:
    rf(seq)
else:
    print("Thankyou for choosing our service")


