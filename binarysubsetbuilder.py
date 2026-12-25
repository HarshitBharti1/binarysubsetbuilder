
import tkinter as tk
from tkinter import ttk, messagebox


class BinarySubsetBuilder:
    def __init__(self, root):
        self.root = root
        self.root.title("Binary Subset Builder")
        self.root.geometry("850x700")
        self.root.minsize(700, 600)
        self.root.configure(bg="#151923")

        self.elements = ["A", "B", "C"]
        self.subsets = []
        self.current_mask = 0

        self.setup_ui()
        self.generate_subsets()

    def setup_ui(self):
        # Main title
        title = tk.Label(
            self.root,
            text="BINARY SUBSET BUILDER",
            font=("Arial", 23, "bold"),
            bg="#151923",
            fg="#61dafb"
        )
        title.pack(pady=15)

        subtitle = tk.Label(
            self.root,
            text="Explore subsets using binary bitmasks",
            font=("Arial", 11),
            bg="#151923",
            fg="#aaaaaa"
        )
        subtitle.pack()

        # Element input section
        input_frame = tk.Frame(
            self.root,
            bg="#222938",
            padx=15,
            pady=15
        )
        input_frame.pack(fill="x", padx=20, pady=15)

        tk.Label(
            input_frame,
            text="Elements (comma separated):",
            bg="#222938",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w")

        self.input_entry = tk.Entry(
            input_frame,
            font=("Arial", 13),
            bg="#30394b",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.input_entry.pack(fill="x", pady=8)
        self.input_entry.insert(0, "A, B, C")

        tk.Button(
            input_frame,
            text="GENERATE SUBSETS",
            command=self.generate_subsets,
            bg="#2563eb",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(anchor="w")

        # Statistics
        stats_frame = tk.Frame(self.root, bg="#151923")
        stats_frame.pack(fill="x", padx=20)

        self.stats_label = tk.Label(
            stats_frame,
            text="Total subsets: 8",
            bg="#151923",
            fg="#61dafb",
            font=("Arial", 15, "bold")
        )
        self.stats_label.pack(side="left")

        # Binary explorer
        explorer = tk.LabelFrame(
            self.root,
            text=" BITMASK EXPLORER ",
            bg="#222938",
            fg="#61dafb",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=15
        )
        explorer.pack(fill="x", padx=20, pady=15)

        self.binary_label = tk.Label(
            explorer,
            text="000",
            bg="#222938",
            fg="#00ff99",
            font=("Consolas", 30, "bold")
        )
        self.binary_label.pack()

        self.decimal_label = tk.Label(
            explorer,
            text="Decimal mask: 0",
            bg="#222938",
            fg="white",
            font=("Arial", 11)
        )
        self.decimal_label.pack(pady=5)

        self.slider = tk.Scale(
            explorer,
            from_=0,
            to=7,
            orient="horizontal",
            command=self.slider_changed,
            bg="#222938",
            fg="white",
            troughcolor="#2563eb",
            highlightthickness=0,
            font=("Arial", 10)
        )
        self.slider.pack(fill="x", pady=10)

        # Selected elements
        self.selected_label = tk.Label(
            explorer,
            text="Selected: Empty set",
            bg="#222938",
            fg="#00ff99",
            font=("Arial", 14, "bold")
        )
        self.selected_label.pack(pady=5)

        self.bits_frame = tk.Frame(explorer, bg="#222938")
        self.bits_frame.pack(pady=8)

        # Navigation buttons
        nav = tk.Frame(self.root, bg="#151923")
        nav.pack(pady=5)

        tk.Button(
            nav,
            text="◀ PREVIOUS",
            command=self.previous_subset,
            bg="#374151",
            fg="white",
            padx=15,
            pady=8,
            relief="flat"
        ).pack(side="left", padx=5)

        tk.Button(
            nav,
            text="NEXT ▶",
            command=self.next_subset,
            bg="#2563eb",
            fg="white",
            padx=15,
            pady=8,
            relief="flat"
        ).pack(side="left", padx=5)

        tk.Button(
            nav,
            text="RESET",
            command=self.reset,
            bg="#dc2626",
            fg="white",
            padx=15,
            pady=8,
            relief="flat"
        ).pack(side="left", padx=5)

        # Subset list
        list_frame = tk.LabelFrame(
            self.root,
            text=" ALL GENERATED SUBSETS ",
            bg="#222938",
            fg="#61dafb",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=10
        )
        list_frame.pack(fill="both", expand=True, padx=20, pady=15)

        self.subset_list = tk.Listbox(
            list_frame,
            bg="#30394b",
            fg="white",
            font=("Consolas", 11),
            selectbackground="#2563eb",
            relief="flat",
            activestyle="none"
        )
        self.subset_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.subset_list.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.subset_list.configure(
            yscrollcommand=scrollbar.set
        )

        self.subset_list.bind(
            "<<ListboxSelect>>",
            self.list_selected
        )

    def generate_subsets(self):
        raw = self.input_entry.get()

        elements = list(dict.fromkeys(
            x.strip() for x in raw.split(",") if x.strip()
        ))

        if not elements:
            messagebox.showwarning(
                "Input Error",
                "Please enter at least one element."
            )
            return

        if len(elements) > 12:
            messagebox.showwarning(
                "Too many elements",
                "Please use 12 elements or fewer."
            )
            return

        self.elements = elements
        self.current_mask = 0

        self.subsets = []

        n = len(self.elements)

        # Generate subsets using binary masks
        for mask in range(1 << n):
            subset = []

            for i in range(n):
                if mask & (1 << i):
                    subset.append(self.elements[i])

            self.subsets.append((mask, subset))

        self.stats_label.config(
            text=f"Total subsets: {len(self.subsets)}"
        )

        self.slider.config(
            from_=0,
            to=len(self.subsets) - 1,
            resolution=1
        )

        self.subset_list.delete(0, tk.END)

        for mask, subset in self.subsets:
            binary = format(mask, f"0{n}b")
            display = (
                f"{binary} | {mask:4} | "
                f"{{{', '.join(subset)}}}"
            )
            self.subset_list.insert(tk.END, display)

        self.update_display()

    def update_display(self):
        mask = self.current_mask
        n = len(self.elements)

        binary = format(mask, f"0{n}b")

        self.binary_label.config(text=binary)

        self.decimal_label.config(
            text=f"Decimal mask: {mask}"
        )

        selected = [
            self.elements[i]
            for i in range(n)
            if mask & (1 << i)
        ]

        if selected:
            text = "Selected: { " + ", ".join(selected) + " }"
        else:
            text = "Selected: Empty set (∅)"

        self.selected_label.config(text=text)

        # Display individual bits
        for widget in self.bits_frame.winfo_children():
            widget.destroy()

        for i, element in enumerate(self.elements):
            bit = (mask >> (n - 1 - i)) & 1

            color = "#00cc77" if bit else "#555f70"

            frame = tk.Frame(
                self.bits_frame,
                bg=color,
                padx=10,
                pady=8
            )
            frame.pack(side="left", padx=4)

            tk.Label(
                frame,
                text=element,
                bg=color,
                fg="white",
                font=("Arial", 11, "bold")
            ).pack()

            tk.Label(
                frame,
                text=str(bit),
                bg=color,
                fg="white",
                font=("Consolas", 17, "bold")
            ).pack()

        self.slider.set(mask)

        self.subset_list.selection_clear(0, tk.END)
        self.subset_list.selection_set(mask)
        self.subset_list.see(mask)

    def slider_changed(self, value):
        self.current_mask = int(float(value))
        self.update_display_without_slider()

    def update_display_without_slider(self):
        mask = self.current_mask
        n = len(self.elements)

        binary = format(mask, f"0{n}b")
        self.binary_label.config(text=binary)
        self.decimal_label.config(
            text=f"Decimal mask: {mask}"
        )

        selected = [
            self.elements[i]
            for i in range(n)
            if mask & (1 << i)
        ]

        text = (
            "Selected: { " + ", ".join(selected) + " }"
            if selected else "Selected: Empty set (∅)"
        )
        self.selected_label.config(text=text)

        for widget in self.bits_frame.winfo_children():
            widget.destroy()

        for i, element in enumerate(self.elements):
            bit = (mask >> (n - 1 - i)) & 1
            color = "#00cc77" if bit else "#555f70"

            frame = tk.Frame(
                self.bits_frame,
                bg=color,
                padx=10,
                pady=8
            )
            frame.pack(side="left", padx=4)

            tk.Label(
                frame,
                text=f"{element}\n{bit}",
                bg=color,
                fg="white",
                font=("Arial", 12, "bold")
            ).pack()

        self.subset_list.selection_clear(0, tk.END)
        self.subset_list.selection_set(mask)
        self.subset_list.see(mask)

    def next_subset(self):
        self.current_mask = (
            self.current_mask + 1
        ) % len(self.subsets)

        self.update_display()

    def previous_subset(self):
        self.current_mask = (
            self.current_mask - 1
        ) % len(self.subsets)

        self.update_display()

    def reset(self):
        self.current_mask = 0
        self.update_display()

    def list_selected(self, event):
        selection = self.subset_list.curselection()

        if selection:
            self.current_mask = selection[0]
            self.update_display_without_slider()


# Run application
if __name__ == "__main__":
    root = tk.Tk()
    app = BinarySubsetBuilder(root)
    root.mainloop()
