import os
import queue
import threading
import traceback
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import pandas as pd

from maestro_ai_classifier import OUTPUT_DIR as AI_OUTPUT_DIR, maestro_ai_classifier
from maestro_jember import DATA_DIR, maestro_processor
from maestro_ultimate import BASE_DIR, maestro_ultimate_process


class QueueWriter:
    def __init__(self, log_queue: queue.Queue):
        self.log_queue = log_queue

    def write(self, text: str):
        if text:
            self.log_queue.put(("log", text))

    def flush(self):
        return None


class MaestroInteractiveApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("MAESTRO JEMBER - Interactive Console")
        self.root.geometry("980x700")
        self.root.minsize(900, 620)

        self.log_queue = queue.Queue()
        self.is_running = False

        self.input_file_var = tk.StringVar(value=self._get_default_file())
        self.chunk_size_var = tk.StringVar(value="50000")
        self.sensitive_cols_var = tk.StringVar(
            value="nama_pemilik,nomor_telepon,nik,alamat_detail"
        )
        self.pattern_var = tk.StringVar(value="maestro_direktori_usaha_*.csv")
        self.status_var = tk.StringVar(value="Siap.")
        self.summary_var = tk.StringVar(value="")

        self._build_ui()
        self._refresh_summary()
        self.root.after(100, self._drain_log_queue)

    def _get_default_file(self) -> str:
        data_dir = Path(DATA_DIR)
        if not data_dir.exists():
            return ""
        csv_files = sorted(data_dir.glob("*.csv"))
        return str(csv_files[0]) if csv_files else ""

    def _build_ui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        top = ttk.Frame(self.root, padding=12)
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(1, weight=1)

        ttk.Label(top, text="File Input CSV").grid(
            row=0, column=0, sticky="w", padx=(0, 8)
        )
        self.input_entry = ttk.Entry(top, textvariable=self.input_file_var)
        self.input_entry.grid(row=0, column=1, sticky="ew")
        self.browse_btn = ttk.Button(
            top, text="Browse", command=self._browse_input_file
        )
        self.browse_btn.grid(row=0, column=2, padx=(8, 0))

        ttk.Label(top, text="Chunk Size").grid(
            row=1, column=0, sticky="w", pady=(8, 0)
        )
        self.chunk_entry = ttk.Entry(top, textvariable=self.chunk_size_var, width=18)
        self.chunk_entry.grid(row=1, column=1, sticky="w", pady=(8, 0))

        ttk.Label(top, text="Kolom Rahasia (pisah koma)").grid(
            row=2, column=0, sticky="w", pady=(8, 0)
        )
        self.cols_entry = ttk.Entry(top, textvariable=self.sensitive_cols_var)
        self.cols_entry.grid(row=2, column=1, columnspan=2, sticky="ew", pady=(8, 0))

        ttk.Label(top, text="Pola File Tahap 2").grid(
            row=3, column=0, sticky="w", pady=(8, 0)
        )
        self.pattern_entry = ttk.Entry(top, textvariable=self.pattern_var)
        self.pattern_entry.grid(
            row=3, column=1, columnspan=2, sticky="ew", pady=(8, 0)
        )

        actions = ttk.Frame(top)
        actions.grid(row=5, column=0, columnspan=3, sticky="ew", pady=(12, 0))
        actions.columnconfigure(5, weight=1)

        self.stage1_btn = ttk.Button(
            actions, text="Jalankan Tahap 1", command=self._run_stage1
        )
        self.stage1_btn.grid(row=0, column=0, padx=(0, 8))

        self.stage2_btn = ttk.Button(
            actions, text="Jalankan Tahap 2", command=self._run_stage2
        )
        self.stage2_btn.grid(row=0, column=1, padx=(0, 8))

        self.stage3_btn = ttk.Button(
            actions, text="Jalankan Tahap 3", command=self._run_stage3
        )
        self.stage3_btn.grid(row=0, column=2, padx=(0, 8))

        self.full_btn = ttk.Button(
            actions, text="Jalankan Full Pipeline", command=self._run_full
        )
        self.full_btn.grid(row=0, column=3, padx=(0, 8))

        self.refresh_btn = ttk.Button(
            actions, text="Refresh Ringkasan", command=self._refresh_summary
        )
        self.refresh_btn.grid(row=0, column=4, padx=(0, 8))

        self.clear_log_btn = ttk.Button(
            actions, text="Bersihkan Log", command=self._clear_log
        )
        self.clear_log_btn.grid(row=0, column=5, sticky="e")

        center = ttk.Frame(self.root, padding=(12, 0, 12, 0))
        center.grid(row=1, column=0, sticky="nsew")
        center.columnconfigure(0, weight=1)
        center.rowconfigure(1, weight=1)

        summary_frame = ttk.LabelFrame(center, text="Ringkasan Folder")
        summary_frame.grid(row=0, column=0, sticky="ew")
        summary_frame.columnconfigure(0, weight=1)
        ttk.Label(
            summary_frame, textvariable=self.summary_var, justify="left"
        ).grid(row=0, column=0, sticky="w", padx=10, pady=8)

        log_frame = ttk.LabelFrame(center, text="Log Proses")
        log_frame.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)

        self.log_text = tk.Text(log_frame, wrap="word", height=20)
        self.log_text.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            log_frame, orient="vertical", command=self.log_text.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.log_text.configure(yscrollcommand=scrollbar.set)

        bottom = ttk.Frame(self.root, padding=12)
        bottom.grid(row=2, column=0, sticky="ew")
        bottom.columnconfigure(0, weight=1)

        self.progress = ttk.Progressbar(bottom, mode="indeterminate")
        self.progress.grid(row=0, column=0, sticky="ew", padx=(0, 12))
        ttk.Label(bottom, textvariable=self.status_var).grid(
            row=0, column=1, sticky="e"
        )

    def _browse_input_file(self):
        file_path = filedialog.askopenfilename(
            title="Pilih file CSV",
            initialdir=DATA_DIR,
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")],
        )
        if file_path:
            self.input_file_var.set(file_path)
            stem = Path(file_path).stem
            self.pattern_var.set(f"maestro_{stem}_part_*.csv")

    def _append_log(self, text: str):
        self.log_text.insert("end", text)
        self.log_text.see("end")

    def _clear_log(self):
        self.log_text.delete("1.0", "end")

    def _set_running(self, running: bool, status_text: str):
        self.is_running = running
        self.status_var.set(status_text)

        state = "disabled" if running else "normal"
        self.stage1_btn.configure(state=state)
        self.stage2_btn.configure(state=state)
        self.stage3_btn.configure(state=state)
        self.full_btn.configure(state=state)
        self.refresh_btn.configure(state=state)
        self.browse_btn.configure(state=state)
        self.input_entry.configure(state=state)
        self.chunk_entry.configure(state=state)
        self.cols_entry.configure(state=state)
        self.pattern_entry.configure(state=state)

        if running:
            self.progress.start(10)
        else:
            self.progress.stop()

    def _parse_chunk_size(self) -> int:
        value = int(self.chunk_size_var.get().strip())
        if value <= 0:
            raise ValueError
        return value

    def _parse_sensitive_columns(self) -> list:
        raw = self.sensitive_cols_var.get()
        columns = [col.strip() for col in raw.split(",") if col.strip()]
        if not columns:
            raise ValueError("Kolom rahasia tidak boleh kosong.")
        return columns

    def _confirm_long_process(self, title: str, message: str) -> bool:
        return messagebox.askyesno(title, message)

    def _run_stage1(self):
        if self.is_running:
            return

        if not self._confirm_long_process(
            "Konfirmasi",
            "Tahap 1: Anonimisasi & Pemecahan File.\n"
            "Proses ini bisa memakan waktu beberapa menit.\n\nLanjutkan?"
        ):
            return

        input_path = self.input_file_var.get().strip()
        if not input_path:
            messagebox.showerror(
                "Input tidak valid", "Pilih file input CSV terlebih dahulu."
            )
            return
        if not os.path.exists(input_path):
            messagebox.showerror(
                "File tidak ditemukan", f"File tidak ditemukan:\n{input_path}"
            )
            return

        try:
            row_limit = self._parse_chunk_size()
            sensitive_cols = self._parse_sensitive_columns()
        except ValueError as exc:
            messagebox.showerror("Input tidak valid", str(exc))
            return

        def task():
            maestro_processor(input_path, sensitive_cols, row_limit)

        self._start_background_task(task, "Tahap 1 berjalan...")

    def _run_stage2(self):
        if self.is_running:
            return

        if not self._confirm_long_process(
            "Konfirmasi",
            "Tahap 2: Pembersihan & Klasifikasi.\n"
            "Proses ini bisa memakan waktu beberapa menit.\n\nLanjutkan?"
        ):
            return

        pattern = self.pattern_var.get().strip() or "maestro_direktori_usaha_*.csv"

        def task():
            maestro_ultimate_process(pattern)

        self._start_background_task(task, "Tahap 2 berjalan...")

    def _run_stage3(self):
        if self.is_running:
            return

        if not self._confirm_long_process(
            "Konfirmasi",
            "Tahap 3: Klasifikasi AI.\n"
            "Proses ini bisa memakan waktu beberapa menit.\n\nLanjutkan?"
        ):
            return

        def task():
            maestro_ai_classifier("MAESTRO_FINAL_RESULTS")

        self._start_background_task(task, "Tahap 3 berjalan...")

    def _run_full(self):
        if self.is_running:
            return

        if not self._confirm_long_process(
            "Konfirmasi",
            "Full Pipeline: Anonimisasi + Pembersihan + Klasifikasi.\n"
            "Proses ini bisa memakan waktu 15-30 menit.\n\nLanjutkan?"
        ):
            return

        input_path = self.input_file_var.get().strip()
        if not input_path:
            messagebox.showerror(
                "Input tidak valid", "Pilih file input CSV terlebih dahulu."
            )
            return
        if not os.path.exists(input_path):
            messagebox.showerror(
                "File tidak ditemukan", f"File tidak ditemukan:\n{input_path}"
            )
            return

        try:
            row_limit = self._parse_chunk_size()
            sensitive_cols = self._parse_sensitive_columns()
        except ValueError as exc:
            messagebox.showerror("Input tidak valid", str(exc))
            return

        split_pattern = f"maestro_{Path(input_path).stem}_part_*.csv"
        self.pattern_var.set(split_pattern)

        def task():
            maestro_processor(input_path, sensitive_cols, row_limit)
            maestro_ultimate_process(split_pattern)
            maestro_ai_classifier("MAESTRO_FINAL_RESULTS")

        self._start_background_task(task, "Full pipeline berjalan...")

    def _start_background_task(self, task_fn, status_text: str):
        self._set_running(True, status_text)
        worker = threading.Thread(
            target=self._execute_task, args=(task_fn,), daemon=True
        )
        worker.start()

    def _execute_task(self, task_fn):
        writer = QueueWriter(self.log_queue)
        try:
            with redirect_stdout(writer), redirect_stderr(writer):
                task_fn()
            self.log_queue.put(("done", {"ok": True, "message": "Proses selesai."}))
        except Exception as exc:
            error_text = "".join(
                traceback.format_exception(type(exc), exc, exc.__traceback__)
            )
            self.log_queue.put(("log", error_text))
            self.log_queue.put(("done", {"ok": False, "message": "Proses gagal."}))

    def _drain_log_queue(self):
        while True:
            try:
                kind, payload = self.log_queue.get_nowait()
            except queue.Empty:
                break

            if kind == "log":
                self._append_log(payload)
            elif kind == "done":
                self._set_running(False, payload["message"])
                self._refresh_summary()
                if not payload["ok"]:
                    messagebox.showerror(
                        "MAESTRO",
                        "Proses gagal. Lihat log untuk detail error.",
                    )

        self.root.after(100, self._drain_log_queue)

    def _refresh_summary(self):
        output_split = Path(BASE_DIR) / "MAESTRO_OUTPUT"
        output_final = Path(BASE_DIR) / "MAESTRO_FINAL_RESULTS"
        output_ai = Path(AI_OUTPUT_DIR) if os.path.isabs(AI_OUTPUT_DIR) else Path(BASE_DIR) / AI_OUTPUT_DIR

        split_count, split_size = self._count_csv(output_split)
        final_count, final_size = self._count_csv(output_final)
        ai_count, ai_size = self._count_csv(output_ai)

        skala_counts = self._count_category(output_final, "skala_usaha")
        metode_counts = self._count_category(output_final, "metode_pendataan")
        extra = ""
        if skala_counts:
            parts = [f"{k}={v}" for k, v in sorted(skala_counts.items())]
            extra += f"\n{'SKALA USAHA':30s}: {' | '.join(parts)}"
        if metode_counts:
            parts = [f"{k}={v}" for k, v in sorted(metode_counts.items())]
            extra += f"\n{'METODE PENDATAAN':30s}: {' | '.join(parts)}"

        self.summary_var.set(
            f"{'MAESTRO_OUTPUT':30s}: "
            f"{split_count} file CSV ({split_size:.2f} MB)\n"
            f"{'MAESTRO_FINAL_RESULTS':30s}: "
            f"{final_count} file CSV ({final_size:.2f} MB)\n"
            f"{'MAESTRO_AI_CLASSIFIED':30s}: "
            f"{ai_count} file CSV ({ai_size:.2f} MB)"
            f"{extra}"
        )

    @staticmethod
    def _count_category(folder_path: Path, col: str):
        if not folder_path.exists():
            return {}
        files = list(folder_path.glob("*.csv"))[:5]
        counts = {}
        for f in files:
            try:
                df = pd.read_csv(f, usecols=[col], low_memory=False)
                counts = pd.concat([
                    pd.Series(counts),
                    df[col].value_counts(),
                ]).groupby(level=0).sum().to_dict()
            except Exception:
                continue
        return {k: int(v) for k, v in counts.items() if k == k}

    @staticmethod
    def _count_csv(folder_path: Path):
        if not folder_path.exists():
            return 0, 0.0
        files = list(folder_path.glob("*.csv"))
        total_bytes = sum(file.stat().st_size for file in files)
        total_mb = total_bytes / (1024 * 1024)
        return len(files), total_mb


def main():
    root = tk.Tk()
    app = MaestroInteractiveApp(root)
    root.mainloop()
    return app


if __name__ == "__main__":
    main()
