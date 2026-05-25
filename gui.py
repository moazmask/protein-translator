import tkinter as tk
from tkinter import filedialog, scrolledtext, ttk, messagebox
#scrolledtext wala for scrolling text box, ttk for notebook and styling, messagebox is for save wala idea

# logic for translating codons to amino acids, we will use this dictionary to get the amino acid for each codon, and also to identify stop codons, isme hum RNA codons use karenge kyunki translation RNA se hota hai, toh T ko U se replace karenge
CODON_DICT = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L", "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M", "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S", "AGU": "S", "AGC": "S", "CCU": "P", "CCC": "P",
    "CCA": "P", "CCG": "P", "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T", "GCU": "A", "GCC": "A",
    "GCA": "A", "GCG": "A", "UAU": "Y", "UAC": "Y", "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K", "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "UGU": "C", "UGC": "C", "UGG": "W", "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R", "AGA": "R",
    "AGG": "R", "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G", "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"
}

# different pastel colors for different bases and stop codons, also main background and text box background cuz we want it aesthetic
PASTELA, PASTELU, PASTELG, PASTELC = '#B0E0E6', '#FFFFE0', '#FFB6C1', '#E6E6FA'
PASTELSTOP = '#FF4D4D' 
MAINBG = "#EBE5C7"   
TEXTBOXBG = '#FFF5EE'
ORFLINE = '#00FF7F' #jo orf hoga uskay saath dreen highlight chahiyae  

class FinalPastelVisualizer:
    def __init__(self, root): #yeh class hai jisme sara gui code hoga, isko main function se call karenge, init is basically a constructor jo object banate waqt call hota hai, isme hum root window ko set karenge aur UI setup karenge
        self.root = root
        self.root.title("MOZX | Genetic Suite")
        self.root.geometry("1200x800")  # yay hamara size hai
        self.root.configure(bg=MAINBG)
        self.setup_ui() #yay method hai jisme sara UI setup hoga, isko init se call karenge taki jab object banaye to UI bhi ban jaye, isme hum canvas, frames, buttons, text boxes sab create karenge aur arrange karenge

    def setup_ui(self): #and this is hamara ui that is automatically called when we create an instance of FinalPastelVisualizer, isme hum canvas banayenge jisme hamara content hoga, uske andar frames banayenge for header, instructions, input, and the main content area with tabs for different reading frames, also a summary panel on the side, isme hum buttons bhi add karenge for uploading files and analyzing the sequence, and a text box for showing the summary of the proteins found
        content_canvas = tk.Canvas(self.root, bg=MAINBG, highlightthickness=0)
        content_canvas.pack(side="left", fill="both", expand=True)

        main_v_scroll  = tk.Scrollbar(self.root, orient="vertical", command=content_canvas.yview)
        main_v_scroll.pack(side="right", fill="y") #main canvas ke right side me vertical scrollbar add karenge, jiska command content_canvas.yview hoga, taki jab scrollbar move ho to canvas scroll ho jaye
        content_canvas.configure(yscrollcommand=main_v_scroll.set)

        main_frame = tk.Frame(content_canvas, bg=MAINBG) #tk.frame may hamara sara content hoga
        main_frame_window = content_canvas.create_window((0, 0), window=main_frame, anchor="nw") #anchor nw ka matlab hai top-left corner se start hoga, aur content_canvas ke andar main_frame ko place karenge

        main_frame.bind("<Configure>", lambda e: content_canvas.configure(scrollregion=content_canvas.bbox("all"))) #lambda function ka matlab hai jab main_frame ka size change ho to content_canvas ka scrollregion update ho jaye, taki scrollbar sahi se kaam kare, bbox("all") se canvas ke andar jitna content hai uska bounding box milta hai, aur usko scrollregion set kar dete hain
        content_canvas.bind("<Configure>", lambda e: content_canvas.itemconfig(main_frame_window, width=e.width))

        # HEADER
        header = tk.Frame(main_frame, bg="#FC91CF", height=40)
        header.pack(fill="x")
        tk.Label(header, text="✨ GET YOUR PROTEIN, BEAUTIFUL ✨", fg="white", bg="#FC91CF",
                 font=("Segoe UI", 12, "bold")).pack(pady=5)

        # INSTRUCTIONS
        instr_frame = tk.LabelFrame(main_frame, text="✨ Instructions ✨", bg=MAINBG, fg="#D2691E",
                                   padx=15, pady=8, font=("Segoe UI", 9, "italic"))
        instr_frame.pack(fill="x", padx=20, pady=5)

        self.instr_txt = tk.Text(instr_frame, height=4, bg=TEXTBOXBG,
                                 font=("Consolas", 10), relief="raised", borderwidth=1)
        self.instr_txt.pack(fill="x", pady=2)

        self.instr_txt.insert(tk.END,
            " ✨While entering data, includes nucleotide sequence, no spaces \n"
            " ✨Any other letter except A,T,C,G will be ignored \n"
            " ✨Upload a .txt file or paste directly into the box \n"
            " ✨Click 'ANALYZE' to see results in the tabs below \n"
            " ✨Download summary as .txt file"
        )

        # INPUT
        input_frame = tk.LabelFrame(main_frame, text="Input DNA or RNA, Gorgeous",
                                   bg=MAINBG, padx=15, pady=5,
                                   font=("Segoe UI", 9, "italic"), fg="#D2691E")
        input_frame.pack(fill="x", padx=20, pady=5)

        self.input_txt = tk.Text(input_frame, height=3, bg=TEXTBOXBG, #self.input_txt is the text box where user can paste their DNA or RNA sequence, ya phir upload kar sakte hain file se, isme hum height 3 set karenge taki thoda bada box mile, background color TEXTBOXBG hoga, font Consolas 11 hoga, aur thoda raised effect dene ke liye relief raised aur borderwidth 1 set karenge
                                 font=("Consolas", 11), relief="raised", borderwidth=1)
        self.input_txt.pack(fill="x", pady=2)

        btn_row = tk.Frame(input_frame, bg=MAINBG)
        btn_row.pack(fill="x")

        tk.Button(btn_row, text="📁 UPLOAD", command=self.load_file,
                  bg=PASTELC, width=12).pack(side="left", padx=5)

        tk.Button(btn_row, text="💖 ANALYZE 💖", command=self.render_all,
                  bg="#FC91CF", fg="white", width=16,
                  font=("bold")).pack(side="right", padx=5)

        # NOTEBOOK STYLE
        style = ttk.Style()
        style.configure("TNotebook", background=MAINBG)
        style.configure("TNotebook.Tab", padding=[16, 6])

        # MAIN SPLIT
        content_pane = ttk.Panedwindow(main_frame, orient="horizontal")
        content_pane.pack(fill="both", expand=True, padx=20, pady=5)

        notebook_container = tk.Frame(content_pane, bg=MAINBG)
        summary_container = tk.Frame(content_pane, bg=MAINBG, width=320)

        summary_container.pack_propagate(False)

        content_pane.add(notebook_container, weight=2)  
        content_pane.add(summary_container, weight=1)

        # NOTEBOOK
        self.notebook = ttk.Notebook(notebook_container)
        self.notebook.pack(fill="both", expand=True)

        self.canvases = {}

        for frame in ["F1", "F2", "F3", "R1", "R2", "R3"]:
            tab = tk.Frame(self.notebook, bg=MAINBG)
            self.notebook.add(tab, text=f" {frame} ")

            canvas = tk.Canvas(tab, bg=MAINBG, highlightthickness=0)
            v_scroll = tk.Scrollbar(tab, orient="vertical", command=canvas.yview)

            scroll_frame = tk.Frame(canvas, bg=MAINBG)

            canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
            canvas.configure(yscrollcommand=v_scroll.set)

            v_scroll.pack(side="right", fill="y")
            canvas.pack(fill="both", expand=True)  

            self.canvases[frame] = scroll_frame

            scroll_frame.bind("<Configure>",
                lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))

        # SUMMARY PANEL
        bottom_frame = tk.Frame(summary_container, bg=MAINBG, padx=20, pady=10)
        bottom_frame.pack(fill="both", expand=True)

        tk.Label(bottom_frame, text="💖 PROTEIN SUMMARY 💖",
                 bg=MAINBG, fg="#D2691E", font=("bold")).pack()

        self.summary_txt = scrolledtext.ScrolledText(
            bottom_frame, height=10, bg=TEXTBOXBG,
            font=("Consolas", 10), relief="raised"
        )
        self.summary_txt.pack(fill="both", expand=True, pady=10)

        tk.Button(bottom_frame, text="💾 DOWNLOAD RESULTS (.txt)",
                  command=self.download_results, #yay button hai jisse user apne results ko .txt file me save kar sakta hai, isme command self.download_results hoga, jisme hum summary_txt ke content ko leke file me likhenge, background color PASTELG hoga, aur font bold hoga, thoda padding bhi denge
                  bg="#00FF7F", font=("bold"), pady=8).pack(fill="x")

    def load_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, 'r') as f:
                self.input_txt.delete("1.0", tk.END)
                self.input_txt.insert(tk.END, f.read().upper().strip())

    def render_frame_view(self, frame_id, seq, is_reverse=False): #false means forward reading frame, true means reverse reading frame, isme hum sequence ko read karenge according to the frame_id, aur uske hisab se codons banayenge, aur un codons ko amino acids me translate karenge using CODON_DICT, aur jo valid ORFs milenge unko highlight karenge using different colors, aur summary ke liye full protein sequence bhi return karenge
        container = self.canvases[frame_id]
        for widget in container.winfo_children():
            widget.destroy()

        rna = seq.replace("T", "U")

        if is_reverse:
            comp = {'A': 'U', 'T': 'A', 'C': 'G', 'G': 'C', 'U': 'A'}
            rna = "".join([comp.get(b, b) for b in seq[::-1]])

        offset = int(frame_id[1]) - 1
        cols = 20  # FIXED (less squish)

        valid_orf_ranges = []
        temp_start = -1

        for i in range(offset, len(rna)-2, 3):
            codon = rna[i:i+3]
            if codon == "AUG" and temp_start == -1:
                temp_start = i
            elif CODON_DICT.get(codon) == "STOP" and temp_start != -1:
                valid_orf_ranges.append((temp_start, i + 2))
                temp_start = -1

        full_protein = []

        for i, base in enumerate(rna):
            row, col = i // cols, i % cols

            cell = tk.Frame(container, bg=MAINBG, padx=1, pady=1)
            cell.grid(row=row, column=col)

            label_text = " "
            bg_clr, fg_clr, underline = "#FFE4B5", "#8B4513", False

            for start, end in valid_orf_ranges:
                if start <= i <= end:
                    bg_clr = self.get_color(base)
                    fg_clr = "black"
                    underline = True

                    if (i >= offset) and ((i - offset) % 3 == 0):
                        codon = rna[i:i+3]
                        amino = CODON_DICT.get(codon, "")
                        label_text = amino
                        if amino != "STOP" and amino:
                            full_protein.append(amino)

                    if (end - 2) <= i <= end:
                        bg_clr = PASTELSTOP
                        fg_clr = "white"

            tk.Label(cell, text=label_text, bg=MAINBG,
                     fg="#FF00FF", font=("Arial", 7, "bold")).pack()

            tk.Label(cell, text=base, bg=bg_clr, fg=fg_clr,
                     width=3, font=("Consolas", 11, "bold")).pack()

            tk.Frame(cell, bg=ORFLINE if underline else MAINBG,
                     height=2).pack(fill="x")

        return "".join(full_protein)

    def get_color(self, b):
        return {'A': PASTELA, 'U': PASTELU, 'G': PASTELG, 'C': PASTELC}.get(b, "#FFE4B5")

    def render_all(self):
        raw = self.input_txt.get("1.0", tk.END).strip().upper()
        if not raw:
            return

        self.summary_txt.delete("1.0", tk.END)

        summary = [
            f"{f}: {self.render_frame_view(f, raw, f.startswith('R'))}"
            for f in ["F1","F2","F3","R1","R2","R3"]
        ]

        self.summary_txt.insert(tk.END, "\n".join(summary))

    def download_results(self):
        content = self.summary_txt.get("1.0", tk.END).strip()
        if not content:
            return

        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, 'w') as f:
                f.write(content)
            messagebox.showinfo("Success", "Results saved!")

if __name__ == "__main__":
    root = tk.Tk()
    app = FinalPastelVisualizer(root)
    root.mainloop()