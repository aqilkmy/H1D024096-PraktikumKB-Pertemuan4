"""Sistem pakar GUI untuk diagnosis kerusakan komputer/laptop."""

import tkinter as tk
from tkinter import ttk


knowledge_base = {
    "RAM Rusak": {
        "gejala": [
            "blue screen",
            "sering restart sendiri",
            "bunyi beep berulang saat boot",
            "aplikasi sering crash",
        ],
        "solusi": "Matikan komputer, lepas RAM, bersihkan pin RAM dengan penghapus, lalu pasang kembali dengan benar.",
    },
    "Power Supply (PSU) Lemah": {
        "gejala": [
            "komputer mati mendadak",
            "komputer tidak menyala stabil",
            "kipas berputar sebentar lalu mati",
            "sering restart saat beban tinggi",
        ],
        "solusi": "Periksa tegangan PSU, coba gunakan PSU lain yang sehat, dan pastikan daya listrik stabil.",
    },
    "Overheat Prosesor": {
        "gejala": [
            "suhu cpu tinggi",
            "kipas prosesor berisik",
            "komputer melambat saat dipakai lama",
            "komputer mati sendiri saat panas",
        ],
        "solusi": "Bersihkan heatsink/kipas, ganti thermal paste, dan pastikan aliran udara casing baik.",
    },
    "VGA Bermasalah": {
        "gejala": [
            "layar bergaris",
            "artefak pada layar",
            "tidak ada tampilan di monitor",
            "driver grafis sering error",
        ],
        "solusi": "Coba pasang ulang VGA, bersihkan konektor, update driver, atau uji dengan VGA lain.",
    },
    "Hardisk Corrupt": {
        "gejala": [
            "booting sangat lama",
            "muncul bad sector",
            "file sering corrupt",
            "bunyi klik dari hardisk",
        ],
        "solusi": "Segera backup data, jalankan pemeriksaan disk, dan pertimbangkan ganti hardisk/SSD.",
    },
}


def diagnosis_kerusakan(input_gejala):
    """Mengembalikan diagnosis terbaik berdasarkan gejala yang cocok."""
    input_set = {g.strip().lower() for g in input_gejala if g.strip()}
    if not input_set:
        return None

    hasil = []
    for nama_kerusakan, data in knowledge_base.items():
        gejala_rule = {g.lower() for g in data["gejala"]}
        cocok = input_set & gejala_rule
        skor = len(cocok) / len(gejala_rule)

        if cocok:
            hasil.append(
                {
                    "kerusakan": nama_kerusakan,
                    "solusi": data["solusi"],
                    "gejala_cocok": sorted(cocok),
                    "skor": skor,
                }
            )

    if not hasil:
        return None

    hasil.sort(key=lambda x: (x["skor"], len(x["gejala_cocok"])), reverse=True)
    return hasil[0]


class SistemPakarGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Komputer")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)
        self.root.configure(bg="#0f172a")

        self.gejala_vars = {}
        self._setup_style()
        self._build_ui()

    def _setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Title.TLabel",
            background="#0f172a",
            foreground="#f8fafc",
            font=("Segoe UI", 18, "bold"),
        )
        style.configure(
            "SubTitle.TLabel",
            background="#0f172a",
            foreground="#cbd5e1",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Card.TFrame",
            background="#1e293b",
            borderwidth=0,
            relief="flat",
        )
        style.configure(
            "CardTitle.TLabel",
            background="#1e293b",
            foreground="#e2e8f0",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "CardText.TLabel",
            background="#1e293b",
            foreground="#cbd5e1",
            font=("Segoe UI", 10),
            wraplength=350,
            justify="left",
        )
        style.configure(
            "Accent.TButton",
            font=("Segoe UI", 10, "bold"),
            foreground="#0f172a",
            background="#22d3ee",
            borderwidth=0,
            padding=8,
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#67e8f9")],
            foreground=[("active", "#020617")],
        )
        style.configure(
            "Ghost.TButton",
            font=("Segoe UI", 10),
            foreground="#e2e8f0",
            background="#334155",
            borderwidth=0,
            padding=8,
        )
        style.map("Ghost.TButton", background=[("active", "#475569")])
        style.configure(
            "Symptom.TCheckbutton",
            background="#1e293b",
            foreground="#e2e8f0",
            font=("Segoe UI", 10),
        )
        style.map(
            "Symptom.TCheckbutton",
            foreground=[("selected", "#a5f3fc"), ("active", "#f8fafc")],
            background=[("active", "#1e293b")],
        )

    def _build_ui(self):
        header = ttk.Frame(self.root, style="Card.TFrame")
        header.pack(fill="x", padx=18, pady=(16, 8))

        ttk.Label(header, text="Sistem Pakar Diagnosa Komputer", style="Title.TLabel").pack(
            anchor="w", padx=14, pady=(12, 2)
        )
        ttk.Label(
            header,
            text="Pilih gejala yang muncul, lalu klik tombol Diagnosa.",
            style="SubTitle.TLabel",
        ).pack(anchor="w", padx=14, pady=(0, 12))

        content = ttk.Frame(self.root, style="Card.TFrame")
        content.pack(fill="both", expand=True, padx=18, pady=(0, 18))
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=2)

        gejala_card = ttk.Frame(content, style="Card.TFrame")
        gejala_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=0)
        gejala_card.rowconfigure(1, weight=1)

        ttk.Label(gejala_card, text="Daftar Gejala", style="CardTitle.TLabel").grid(
            row=0, column=0, sticky="w", padx=14, pady=(12, 4)
        )

        gejala_canvas = tk.Canvas(
            gejala_card,
            bg="#1e293b",
            highlightthickness=0,
            bd=0,
            relief="flat",
        )
        gejala_scroll = ttk.Scrollbar(gejala_card, orient="vertical", command=gejala_canvas.yview)
        gejala_canvas.configure(yscrollcommand=gejala_scroll.set)

        gejala_frame = ttk.Frame(gejala_canvas, style="Card.TFrame")
        gejala_canvas.create_window((0, 0), window=gejala_frame, anchor="nw")

        gejala_canvas.grid(row=1, column=0, sticky="nsew", padx=(10, 0), pady=(4, 10))
        gejala_scroll.grid(row=1, column=1, sticky="ns", padx=(0, 10), pady=(4, 10))
        gejala_card.columnconfigure(0, weight=1)

        semua_gejala = sorted(
            {gejala for data in knowledge_base.values() for gejala in data["gejala"]}
        )
        for gejala in semua_gejala:
            var = tk.BooleanVar(value=False)
            self.gejala_vars[gejala] = var
            ttk.Checkbutton(
                gejala_frame,
                text=gejala.capitalize(),
                variable=var,
                style="Symptom.TCheckbutton",
            ).pack(anchor="w", pady=2, padx=8)

        gejala_frame.bind(
            "<Configure>",
            lambda event: gejala_canvas.configure(scrollregion=gejala_canvas.bbox("all")),
        )

        hasil_card = ttk.Frame(content, style="Card.TFrame")
        hasil_card.grid(row=0, column=1, sticky="nsew", pady=0)
        hasil_card.rowconfigure(2, weight=1)

        ttk.Label(hasil_card, text="Hasil Diagnosa", style="CardTitle.TLabel").grid(
            row=0, column=0, sticky="w", padx=14, pady=(12, 6)
        )

        button_wrap = ttk.Frame(hasil_card, style="Card.TFrame")
        button_wrap.grid(row=1, column=0, sticky="ew", padx=14, pady=(0, 8))
        button_wrap.columnconfigure(0, weight=1)
        button_wrap.columnconfigure(1, weight=1)

        ttk.Button(button_wrap, text="Diagnosa", style="Accent.TButton", command=self.proses_diagnosa).grid(
            row=0, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(button_wrap, text="Reset", style="Ghost.TButton", command=self.reset_input).grid(
            row=0, column=1, sticky="ew", padx=(6, 0)
        )

        self.output = tk.Text(
            hasil_card,
            height=16,
            wrap="word",
            bg="#0b1220",
            fg="#dbeafe",
            insertbackground="#dbeafe",
            relief="flat",
            font=("Consolas", 10),
            padx=10,
            pady=10,
        )
        self.output.grid(row=2, column=0, sticky="nsew", padx=14, pady=(0, 14))
        self.output.insert(
            "1.0",
            "Silakan pilih satu atau lebih gejala, lalu klik Diagnosa.\n",
        )
        self.output.config(state="disabled")

    def proses_diagnosa(self):
        gejala_terpilih = [gejala for gejala, var in self.gejala_vars.items() if var.get()]
        hasil = diagnosis_kerusakan(gejala_terpilih)

        self.output.config(state="normal")
        self.output.delete("1.0", "end")

        if not hasil:
            self.output.insert(
                "1.0",
                "Kerusakan tidak terdeteksi dari gejala yang dipilih.\n"
                "Saran: pilih gejala tambahan atau lakukan pemeriksaan teknisi.",
            )
            self.output.config(state="disabled")
            return

        self.output.insert("end", f"Kemungkinan kerusakan : {hasil['kerusakan']}\n")
        self.output.insert("end", f"Tingkat keyakinan     : {hasil['skor'] * 100:.0f}%\n\n")
        self.output.insert("end", "Gejala yang cocok:\n")
        for gejala in hasil["gejala_cocok"]:
            self.output.insert("end", f"- {gejala}\n")
        self.output.insert("end", f"\nSolusi singkat:\n{hasil['solusi']}")
        self.output.config(state="disabled")

    def reset_input(self):
        for var in self.gejala_vars.values():
            var.set(False)

        self.output.config(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert(
            "1.0",
            "Pilihan gejala sudah direset. Silakan pilih gejala lagi lalu klik Diagnosa.",
        )
        self.output.config(state="disabled")


def main():
    root = tk.Tk()
    SistemPakarGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()