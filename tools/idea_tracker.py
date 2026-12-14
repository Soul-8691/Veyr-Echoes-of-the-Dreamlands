#!/usr/bin/env python3
"""Idea Tracker: a small approve/deny queue for design ideas.

The queue lives in a plain JSON file (default: design/ideas.json) so that
people, scripts and AI assistants can all read and add to it. Each idea has a
status: pending, approved, denied or revisit.

Usage
-----
GUI (default):
    python tools/idea_tracker.py
    python tools/idea_tracker.py --file path/to/other_queue.json

Command line (for scripts / assistants adding to the queue):
    python tools/idea_tracker.py add "Title" -d "Description" -c "Category" -s Claude -t tag1,tag2
    python tools/idea_tracker.py list [--status approved] [--category X] [--source Claude] [--full]
    python tools/idea_tracker.py show 12
    python tools/idea_tracker.py set 12 approved [--note "why"]
    python tools/idea_tracker.py stats
    python tools/idea_tracker.py export [-o design/IDEAS.md]

Every write re-reads the file first and replaces it atomically, so the GUI and
the command line can be used at the same time without overwriting each other.
The GUI also notices outside changes and reloads them.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Callable

SCHEMA_VERSION = 1
DEFAULT_FILE = Path(__file__).resolve().parent.parent / "design" / "ideas.json"

STATUSES = ["pending", "approved", "denied", "revisit"]
STATUS_LABELS = {
    "pending": "Pending",
    "approved": "Approved",
    "denied": "Denied",
    "revisit": "Revisit",
}
STATUS_COLORS = {  # (background, foreground) for list rows / badges
    "pending": ("#ffffff", "#202020"),
    "approved": ("#dcf5dc", "#14532d"),
    "denied": ("#f8dede", "#7f1d1d"),
    "revisit": ("#fdf3d0", "#713f12"),
}
EDITABLE_FIELDS = ["title", "description", "category", "source", "ref", "tags", "notes"]


# --------------------------------------------------------------------------- #
# Data layer
# --------------------------------------------------------------------------- #
def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def empty_db(project: str = "Untitled Project") -> dict:
    return {"schema_version": SCHEMA_VERSION, "project": project, "ideas": []}


def load_db(path: Path) -> dict:
    if not path.exists():
        return empty_db(path.stem)
    with open(path, encoding="utf-8") as f:
        db = json.load(f)
    db.setdefault("schema_version", SCHEMA_VERSION)
    db.setdefault("project", path.stem)
    db.setdefault("ideas", [])
    for idea in db["ideas"]:
        idea.setdefault("status", "pending")
        idea.setdefault("tags", [])
        idea.setdefault("history", [])
        for field in ("description", "category", "source", "ref", "notes"):
            idea.setdefault(field, "")
    return db


def save_db(path: Path, db: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".ideas-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            json.dump(db, f, indent=2, ensure_ascii=False)
            f.write("\n")
        # On Windows the target can be briefly locked by an editor or scanner.
        for attempt in range(10):
            try:
                os.replace(tmp, path)
                return
            except PermissionError:
                if attempt == 9:
                    raise
                time.sleep(0.1)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def mutate(path: Path, fn: Callable[[dict], Any]) -> Any:
    """Load the newest file, apply fn, save. Returns fn's result."""
    db = load_db(path)
    result = fn(db)
    save_db(path, db)
    return result


def find_idea(db: dict, idea_id: int) -> dict | None:
    return next((i for i in db["ideas"] if i["id"] == idea_id), None)


def parse_tags(text: str | list) -> list[str]:
    if isinstance(text, list):
        return [t.strip() for t in text if t.strip()]
    return [t.strip() for t in text.split(",") if t.strip()]


def add_idea(
    db: dict,
    title: str,
    description: str = "",
    category: str = "Uncategorized",
    source: str = "User",
    ref: str = "",
    tags: str | list = (),
    notes: str = "",
    status: str = "pending",
) -> dict:
    if status not in STATUSES:
        raise ValueError(f"Unknown status {status!r}; use one of {STATUSES}")
    stamp = now_iso()
    idea = {
        "id": max((i["id"] for i in db["ideas"]), default=0) + 1,
        "title": title.strip(),
        "description": description.strip(),
        "category": category.strip() or "Uncategorized",
        "source": source.strip() or "User",
        "ref": ref.strip(),
        "tags": parse_tags(list(tags) if not isinstance(tags, str) else tags),
        "status": "pending",
        "notes": notes.strip(),
        "created_at": stamp,
        "updated_at": stamp,
        "decided_at": None,
        "history": [{"at": stamp, "status": "pending", "note": "created"}],
    }
    db["ideas"].append(idea)
    if status != "pending":
        set_status(idea, status)
    return idea


def set_status(idea: dict, status: str, note: str = "") -> bool:
    if status not in STATUSES:
        raise ValueError(f"Unknown status {status!r}; use one of {STATUSES}")
    if idea["status"] == status and not note:
        return False
    stamp = now_iso()
    idea["status"] = status
    idea["decided_at"] = None if status == "pending" else stamp
    idea["updated_at"] = stamp
    entry = {"at": stamp, "status": status}
    if note:
        entry["note"] = note
    idea["history"].append(entry)
    return True


def update_fields(idea: dict, values: dict) -> bool:
    changed = False
    for key in EDITABLE_FIELDS:
        if key not in values:
            continue
        new = parse_tags(values[key]) if key == "tags" else values[key].strip()
        if idea.get(key) != new:
            idea[key] = new
            changed = True
    if changed:
        idea["updated_at"] = now_iso()
    return changed


def status_counts(db: dict) -> dict[str, int]:
    counts = {s: 0 for s in STATUSES}
    for idea in db["ideas"]:
        counts[idea["status"]] = counts.get(idea["status"], 0) + 1
    return counts


def export_markdown(db: dict) -> str:
    lines = [f"# {db['project']}: idea queue", ""]
    counts = status_counts(db)
    lines.append(" · ".join(f"{STATUS_LABELS[s]}: {counts[s]}" for s in STATUSES))
    lines.append("")
    lines.append(f"_Generated {now_iso()} from the idea tracker. Edit ideas in the tracker, not here._")
    for status in ["approved", "revisit", "pending", "denied"]:
        ideas = [i for i in db["ideas"] if i["status"] == status]
        if not ideas:
            continue
        lines += ["", f"## {STATUS_LABELS[status]} ({len(ideas)})"]
        by_cat: dict[str, list[dict]] = {}
        for idea in ideas:
            by_cat.setdefault(idea["category"] or "Uncategorized", []).append(idea)
        for cat in sorted(by_cat):
            lines += ["", f"### {cat}", ""]
            for idea in sorted(by_cat[cat], key=lambda i: i["id"]):
                lines.append(f"- **#{idea['id']} {idea['title']}** ({idea['source']}): {idea['description']}")
                if idea.get("notes"):
                    lines.append(f"  - _Notes:_ {idea['notes']}")
    lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# GUI
# --------------------------------------------------------------------------- #
def run_gui(path: Path, mainloop: bool = True):
    import tkinter as tk
    from tkinter import filedialog, messagebox, simpledialog, ttk

    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

    POLL_MS = 1500
    ALL = "All"

    class IdeaTrackerApp:
        def __init__(self, root: tk.Tk, path: Path):
            self.root = root
            self.path = path
            self.db = empty_db()
            self.mtime = None
            self.current_id: int | str | None = None  # int, "new" or None
            self.suppress_select = False
            self.sort_col = "id"
            self.sort_rev = False

            root.geometry("1320x780")
            root.minsize(960, 540)
            self._build_menu()
            self._build_ui()
            self._bind_keys()
            self._reload_from_disk()
            self._load_form(None)
            root.after(POLL_MS, self._poll)
            root.protocol("WM_DELETE_WINDOW", self._on_close)

        # ---------------- layout ---------------- #
        def _build_menu(self):
            menu = tk.Menu(self.root)
            filem = tk.Menu(menu, tearoff=False)
            filem.add_command(label="New idea", accelerator="Ctrl+N", command=self._new_idea)
            filem.add_separator()
            filem.add_command(label="Open queue…", command=self._open_queue)
            filem.add_command(label="New queue…", command=self._create_queue)
            filem.add_command(label="Rename project…", command=self._rename_project)
            filem.add_command(label="Export Markdown…", command=self._export_md)
            filem.add_separator()
            filem.add_command(label="Reload from disk", accelerator="F5", command=self._manual_reload)
            filem.add_command(label="Quit", command=self._on_close)
            menu.add_cascade(label="File", menu=filem)
            helpm = tk.Menu(menu, tearoff=False)
            helpm.add_command(label="Keyboard shortcuts", command=self._show_help)
            menu.add_cascade(label="Help", menu=helpm)
            self.root.config(menu=menu)

        def _build_ui(self):
            paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
            paned.pack(fill=tk.BOTH, expand=True)
            left = ttk.Frame(paned, padding=8)
            right = ttk.Frame(paned, padding=8)
            paned.add(left, weight=3)
            paned.add(right, weight=2)

            # --- filters ---
            filt = ttk.Frame(left)
            filt.pack(fill=tk.X)
            self.f_status = tk.StringVar(value=ALL)
            self.f_category = tk.StringVar(value=ALL)
            self.f_source = tk.StringVar(value=ALL)
            self.f_search = tk.StringVar()
            ttk.Label(filt, text="Status").grid(row=0, column=0, sticky="w")
            self.cb_status = ttk.Combobox(
                filt, textvariable=self.f_status, state="readonly", width=10,
                values=[ALL] + [STATUS_LABELS[s] for s in STATUSES],
            )
            self.cb_status.grid(row=0, column=1, padx=(4, 12), sticky="w")
            ttk.Label(filt, text="Category").grid(row=0, column=2, sticky="w")
            self.cb_category = ttk.Combobox(filt, textvariable=self.f_category, state="readonly", width=22)
            self.cb_category.grid(row=0, column=3, padx=(4, 12), sticky="w")
            ttk.Label(filt, text="Source").grid(row=0, column=4, sticky="w")
            self.cb_source = ttk.Combobox(filt, textvariable=self.f_source, state="readonly", width=12)
            self.cb_source.grid(row=0, column=5, padx=(4, 0), sticky="w")
            ttk.Label(filt, text="Search").grid(row=1, column=0, sticky="w", pady=(6, 0))
            self.search_entry = ttk.Entry(filt, textvariable=self.f_search)
            self.search_entry.grid(row=1, column=1, columnspan=4, sticky="ew", padx=(4, 12), pady=(6, 0))
            ttk.Button(filt, text="+ New idea", command=self._new_idea).grid(
                row=1, column=5, sticky="ew", pady=(6, 0)
            )
            filt.columnconfigure(3, weight=1)
            for var in (self.f_status, self.f_category, self.f_source, self.f_search):
                var.trace_add("write", lambda *_: self._refresh_list())

            # --- list ---
            listf = ttk.Frame(left)
            listf.pack(fill=tk.BOTH, expand=True, pady=(8, 0))
            cols = ("id", "status", "category", "title", "source")
            self.tree = ttk.Treeview(listf, columns=cols, show="headings", selectmode="browse")
            headings = {"id": "#", "status": "Status", "category": "Category", "title": "Title", "source": "Source"}
            widths = {"id": 48, "status": 76, "category": 130, "title": 300, "source": 80}
            for c in cols:
                self.tree.heading(c, text=headings[c], command=lambda c=c: self._sort_by(c))
                self.tree.column(c, width=widths[c], stretch=(c == "title"), anchor="w")
            for s in STATUSES:
                bg, fg = STATUS_COLORS[s]
                self.tree.tag_configure(s, background=bg, foreground=fg)
            vsb = ttk.Scrollbar(listf, orient=tk.VERTICAL, command=self.tree.yview)
            self.tree.configure(yscrollcommand=vsb.set)
            self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            vsb.pack(side=tk.RIGHT, fill=tk.Y)
            self.tree.bind("<<TreeviewSelect>>", self._on_select)

            self.counts_var = tk.StringVar()
            ttk.Label(left, textvariable=self.counts_var).pack(fill=tk.X, pady=(6, 0))

            # --- detail form ---
            self.header_var = tk.StringVar()
            self.header = tk.Label(right, textvariable=self.header_var, anchor="w",
                                   font=("Segoe UI", 12, "bold"), padx=8, pady=6)
            self.header.grid(row=0, column=0, columnspan=4, sticky="ew")

            self.v_title = tk.StringVar()
            self.v_category = tk.StringVar()
            self.v_source = tk.StringVar()
            self.v_ref = tk.StringVar()
            self.v_tags = tk.StringVar()

            def label(text, row, col=0):
                ttk.Label(right, text=text).grid(row=row, column=col, sticky="nw", pady=(8, 0), padx=(0, 6))

            label("Title", 1)
            self.e_title = ttk.Entry(right, textvariable=self.v_title, font=("Segoe UI", 10, "bold"))
            self.e_title.grid(row=1, column=1, columnspan=3, sticky="ew", pady=(8, 0))
            label("Category", 2)
            self.e_category = ttk.Combobox(right, textvariable=self.v_category)
            self.e_category.grid(row=2, column=1, sticky="ew", pady=(8, 0))
            label("Source", 2, 2)
            self.e_source = ttk.Combobox(right, textvariable=self.v_source, width=14)
            self.e_source.grid(row=2, column=3, sticky="ew", pady=(8, 0))
            label("Tags", 3)
            ttk.Entry(right, textvariable=self.v_tags).grid(row=3, column=1, columnspan=3, sticky="ew", pady=(8, 0))
            label("Reference", 4)
            ttk.Entry(right, textvariable=self.v_ref).grid(row=4, column=1, columnspan=3, sticky="ew", pady=(8, 0))

            label("Description", 5)
            self.t_desc = self._text(right, height=10)
            self.t_desc.master.grid(row=5, column=1, columnspan=3, sticky="nsew", pady=(8, 0))
            label("My notes", 6)
            self.t_notes = self._text(right, height=5)
            self.t_notes.master.grid(row=6, column=1, columnspan=3, sticky="nsew", pady=(8, 0))

            decide = ttk.Frame(right)
            decide.grid(row=7, column=0, columnspan=4, sticky="ew", pady=(10, 0))
            self.decision_buttons = []
            for status, key in (("approved", "A"), ("denied", "D"), ("revisit", "R"), ("pending", "P")):
                verb = {"approved": "Approve", "denied": "Deny", "revisit": "Revisit", "pending": "Reset to pending"}[status]
                bg, fg = STATUS_COLORS[status]
                b = tk.Button(decide, text=f"{verb}  [{key}]", bg=bg, fg=fg, activebackground=bg,
                              relief=tk.GROOVE, padx=10, pady=4,
                              command=lambda s=status: self._decide(s))
                b.pack(side=tk.LEFT, padx=(0, 6), fill=tk.X, expand=True)
                self.decision_buttons.append(b)

            edit = ttk.Frame(right)
            edit.grid(row=8, column=0, columnspan=4, sticky="ew", pady=(8, 0))
            self.btn_save = ttk.Button(edit, text="Save edits (Ctrl+S)", command=self._save)
            self.btn_save.pack(side=tk.LEFT)
            self.btn_revert = ttk.Button(edit, text="Revert", command=self._revert)
            self.btn_revert.pack(side=tk.LEFT, padx=6)
            self.btn_delete = ttk.Button(edit, text="Delete", command=self._delete)
            self.btn_delete.pack(side=tk.LEFT)
            self.auto_advance = tk.BooleanVar(value=True)
            ttk.Checkbutton(edit, text="Jump to next pending after deciding",
                            variable=self.auto_advance).pack(side=tk.RIGHT)

            label("History", 9)
            self.t_history = self._text(right, height=4)
            self.t_history.configure(state=tk.DISABLED, background="#f4f4f4")
            self.t_history.master.grid(row=9, column=1, columnspan=3, sticky="nsew", pady=(8, 0))

            right.columnconfigure(1, weight=1)
            right.columnconfigure(3, weight=0)
            right.rowconfigure(5, weight=3)
            right.rowconfigure(6, weight=1)

            self.status_var = tk.StringVar()
            ttk.Label(self.root, textvariable=self.status_var, anchor="w", padding=(8, 2)).pack(fill=tk.X)

        def _text(self, parent, height):
            frame = ttk.Frame(parent)
            t = tk.Text(frame, height=height, wrap=tk.WORD, undo=True, font=("Segoe UI", 10),
                        relief=tk.SOLID, borderwidth=1, padx=6, pady=4)
            sb = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=t.yview)
            t.configure(yscrollcommand=sb.set)
            t.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            sb.pack(side=tk.RIGHT, fill=tk.Y)
            return t

        def _bind_keys(self):
            self.root.bind("<Control-n>", lambda e: self._new_idea())
            self.root.bind("<Control-s>", lambda e: (self._save(), "break")[1])
            self.root.bind("<Control-f>", lambda e: (self.search_entry.focus_set(), "break")[1])
            self.root.bind("<F5>", lambda e: self._manual_reload())
            # Single-letter shortcuts only while the list has focus, so typing is unaffected.
            for key, status in (("a", "approved"), ("d", "denied"), ("r", "revisit"), ("p", "pending")):
                self.tree.bind(f"<KeyPress-{key}>", lambda e, s=status: (self._decide(s), "break")[1])
                self.tree.bind(f"<KeyPress-{key.upper()}>", lambda e, s=status: (self._decide(s), "break")[1])
            self.tree.bind("<Delete>", lambda e: self._delete())

        # ---------------- data sync ---------------- #
        def _file_mtime(self):
            try:
                return self.path.stat().st_mtime_ns
            except FileNotFoundError:
                return None

        def _reload_from_disk(self):
            try:
                self.db = load_db(self.path)
            except (json.JSONDecodeError, OSError) as exc:
                self._set_status(f"Could not read {self.path.name}: {exc}")
                return False
            self.mtime = self._file_mtime()
            self.root.title(f"Idea Tracker · {self.db['project']} · {self.path}")
            self._refresh_filters()
            self._refresh_list()
            return True

        def _write(self, fn):
            try:
                result = mutate(self.path, fn)
            except Exception as exc:  # surface any save problem instead of losing it silently
                messagebox.showerror("Save failed", str(exc))
                return None
            self._reload_from_disk()
            return result

        def _poll(self):
            m = self._file_mtime()
            if m != self.mtime and m is not None:
                dirty = self._is_dirty()
                if self._reload_from_disk():
                    if isinstance(self.current_id, int):
                        if find_idea(self.db, self.current_id) is None:
                            self._load_form(None)
                            self._set_status("The selected idea was removed outside the app.")
                        elif not dirty:
                            self._load_form(self.current_id)
                            self._set_status("Reloaded changes made outside the app.")
                        else:
                            self._set_status("File changed outside the app; your unsaved edits were kept.")
                    else:
                        self._set_status("Reloaded changes made outside the app.")
            self.root.after(POLL_MS, self._poll)

        def _manual_reload(self):
            if not self._confirm_discard():
                return
            self._reload_from_disk()
            self._load_form(self.current_id if isinstance(self.current_id, int) else None)
            self._set_status("Reloaded.")

        # ---------------- list ---------------- #
        def _refresh_filters(self):
            cats = sorted({i["category"] for i in self.db["ideas"] if i["category"]}, key=str.lower)
            srcs = sorted({i["source"] for i in self.db["ideas"] if i["source"]}, key=str.lower)
            self.cb_category["values"] = [ALL] + cats
            self.cb_source["values"] = [ALL] + srcs
            self.e_category["values"] = cats
            self.e_source["values"] = sorted(set(srcs) | {"User", "Claude"}, key=str.lower)
            if self.f_category.get() not in [ALL] + cats:
                self.f_category.set(ALL)
            if self.f_source.get() not in [ALL] + srcs:
                self.f_source.set(ALL)

        def _matches(self, idea):
            st = self.f_status.get()
            if st != ALL and STATUS_LABELS[idea["status"]] != st:
                return False
            if self.f_category.get() != ALL and idea["category"] != self.f_category.get():
                return False
            if self.f_source.get() != ALL and idea["source"] != self.f_source.get():
                return False
            q = self.f_search.get().strip().lower()
            if q:
                hay = " ".join([idea["title"], idea["description"], idea["notes"], idea["category"],
                                " ".join(idea["tags"]), f"#{idea['id']}"]).lower()
                return all(word in hay for word in q.split())
            return True

        def _sort_key(self, idea):
            c = self.sort_col
            if c == "id":
                return idea["id"]
            if c == "status":
                return (STATUSES.index(idea["status"]), idea["id"])
            return (str(idea.get(c, "")).lower(), idea["id"])

        def _sort_by(self, col):
            self.sort_rev = (not self.sort_rev) if self.sort_col == col else False
            self.sort_col = col
            self._refresh_list()

        def _refresh_list(self):
            ideas = sorted((i for i in self.db["ideas"] if self._matches(i)),
                           key=self._sort_key, reverse=self.sort_rev)
            self.suppress_select = True
            try:
                self.tree.delete(*self.tree.get_children())
                for i in ideas:
                    self.tree.insert("", tk.END, iid=str(i["id"]), tags=(i["status"],), values=(
                        f"#{i['id']}", STATUS_LABELS[i["status"]], i["category"], i["title"], i["source"]))
                if isinstance(self.current_id, int) and self.tree.exists(str(self.current_id)):
                    self.tree.selection_set(str(self.current_id))
                    self.tree.see(str(self.current_id))
            finally:
                self.root.after_idle(self._release_select)
            c = status_counts(self.db)
            self.counts_var.set(
                f"Showing {len(ideas)} of {len(self.db['ideas'])}   ·   "
                + "   ".join(f"{STATUS_LABELS[s]}: {c[s]}" for s in STATUSES)
            )

        def _release_select(self):
            self.suppress_select = False

        def _select_in_tree(self, idea_id):
            self.suppress_select = True
            if isinstance(idea_id, int) and self.tree.exists(str(idea_id)):
                self.tree.selection_set(str(idea_id))
                self.tree.see(str(idea_id))
                self.tree.focus(str(idea_id))
            else:
                sel = self.tree.selection()
                if sel:
                    self.tree.selection_remove(*sel)
            self.root.after_idle(self._release_select)

        def _on_select(self, _event=None):
            if self.suppress_select:
                return
            sel = self.tree.selection()
            if not sel:
                return
            new_id = int(sel[0])
            if new_id == self.current_id:
                return
            if not self._confirm_discard():
                self._select_in_tree(self.current_id)
                return
            self._load_form(new_id)

        # ---------------- form ---------------- #
        def _set_text(self, widget, value):
            disabled = str(widget.cget("state")) == tk.DISABLED
            if disabled:
                widget.configure(state=tk.NORMAL)
            widget.delete("1.0", tk.END)
            widget.insert("1.0", value)
            widget.edit_reset()
            if disabled:
                widget.configure(state=tk.DISABLED)

        def _form_values(self):
            return {
                "title": self.v_title.get().strip(),
                "description": self.t_desc.get("1.0", "end-1c").strip(),
                "category": self.v_category.get().strip(),
                "source": self.v_source.get().strip(),
                "ref": self.v_ref.get().strip(),
                "tags": parse_tags(self.v_tags.get()),
                "notes": self.t_notes.get("1.0", "end-1c").strip(),
            }

        def _is_dirty(self):
            if self.current_id is None:
                return False
            vals = self._form_values()
            if self.current_id == "new":
                return bool(vals["title"] or vals["description"] or vals["notes"])
            idea = find_idea(self.db, self.current_id)
            if idea is None:
                return False
            return any(vals[k] != (idea.get(k) or ([] if k == "tags" else "")) for k in EDITABLE_FIELDS)

        def _confirm_discard(self):
            if not self._is_dirty():
                return True
            ans = messagebox.askyesnocancel("Unsaved changes", "Save your edits to the current idea first?")
            if ans is None:
                return False
            if ans:
                return self._commit() is not None
            return True

        def _load_form(self, idea_id):
            self.current_id = idea_id
            idea = find_idea(self.db, idea_id) if isinstance(idea_id, int) else None
            if isinstance(idea_id, int) and idea is None:
                self.current_id = idea_id = None
            enabled = idea_id is not None
            if idea is not None:
                self.v_title.set(idea["title"])
                self.v_category.set(idea["category"])
                self.v_source.set(idea["source"])
                self.v_ref.set(idea.get("ref", ""))
                self.v_tags.set(", ".join(idea["tags"]))
                self._set_text(self.t_desc, idea["description"])
                self._set_text(self.t_notes, idea["notes"])
                hist = "\n".join(
                    f"{h['at']}  →  {STATUS_LABELS.get(h['status'], h['status'])}"
                    + (f"  ({h['note']})" if h.get("note") else "")
                    for h in reversed(idea["history"])
                )
                self._set_text(self.t_history, hist)
                self._set_header(f"#{idea['id']}  ·  {STATUS_LABELS[idea['status']]}", idea["status"])
            else:
                keep_cat = self.f_category.get() if self.f_category.get() != ALL else ""
                self.v_title.set("")
                self.v_category.set(keep_cat if idea_id == "new" else "")
                self.v_source.set("User" if idea_id == "new" else "")
                self.v_ref.set("")
                self.v_tags.set("")
                self._set_text(self.t_desc, "")
                self._set_text(self.t_notes, "")
                self._set_text(self.t_history, "")
                if idea_id == "new":
                    self._set_header("New idea (not saved yet)", "pending")
                else:
                    self._set_header("Select an idea, or press Ctrl+N to add one", "pending")
            state = tk.NORMAL if enabled else tk.DISABLED
            for b in self.decision_buttons:
                b.configure(state=state)
            for b in (self.btn_save, self.btn_revert):
                b.configure(state=state)
            self.btn_delete.configure(state=tk.NORMAL if idea is not None else tk.DISABLED)

        def _set_header(self, text, status):
            bg, fg = STATUS_COLORS[status]
            if status == "pending":
                bg = "#e8eaf0"
            self.header_var.set(text)
            self.header.configure(bg=bg, fg=fg)

        def _commit(self, status=None):
            """Save form (and optionally a new status). Returns the idea id, or None."""
            vals = self._form_values()
            if not vals["title"]:
                messagebox.showwarning("Missing title", "Give the idea a title first.")
                self.e_title.focus_set()
                return None
            current = self.current_id

            def fn(db):
                if current == "new":
                    idea = add_idea(db, vals["title"], vals["description"], vals["category"] or "Uncategorized",
                                    vals["source"] or "User", vals["ref"], vals["tags"], vals["notes"])
                else:
                    idea = find_idea(db, current)
                    if idea is None:
                        raise KeyError(f"Idea #{current} no longer exists in the file.")
                    update_fields(idea, vals)
                if status:
                    set_status(idea, status)
                return idea["id"]

            new_id = self._write(fn)
            if new_id is None:
                return None
            self.current_id = new_id
            self._refresh_list()
            self._load_form(new_id)
            self._select_in_tree(new_id)
            return new_id

        # ---------------- actions ---------------- #
        def _new_idea(self):
            if not self._confirm_discard():
                return
            self._select_in_tree(None)
            self._load_form("new")
            self.e_title.focus_set()

        def _save(self):
            if self.current_id is None:
                return
            if self._commit() is not None:
                self._set_status("Saved.")

        def _revert(self):
            self._load_form(self.current_id)
            self._set_status("Reverted unsaved edits.")

        def _decide(self, status):
            if self.current_id is None:
                return
            visible = [int(x) for x in self.tree.get_children()]
            old_id = self.current_id
            new_id = self._commit(status)
            if new_id is None:
                return
            self._set_status(f"#{new_id} marked {STATUS_LABELS[status]}.")
            if status != "pending" and self.auto_advance.get():
                nxt = self._next_pending(visible, old_id if isinstance(old_id, int) else new_id)
                if nxt is not None:
                    self._load_form(nxt)
                    self._select_in_tree(nxt)
            self.tree.focus_set()

        def _next_pending(self, order, after_id):
            start = order.index(after_id) + 1 if after_id in order else 0
            for idea_id in order[start:] + order[:start]:
                idea = find_idea(self.db, idea_id)
                if idea and idea_id != after_id and idea["status"] == "pending":
                    return idea_id
            return None

        def _delete(self):
            if not isinstance(self.current_id, int):
                return
            idea = find_idea(self.db, self.current_id)
            if idea is None:
                return
            if not messagebox.askyesno("Delete idea", f"Permanently delete #{idea['id']} “{idea['title']}”?\n\n"
                                       "(Denying keeps a record; deleting does not.)"):
                return
            target = self.current_id
            self._write(lambda db: db["ideas"].remove(find_idea(db, target)) if find_idea(db, target) else None)
            self._load_form(None)
            self._set_status(f"Deleted #{target}.")

        def _open_queue(self):
            if not self._confirm_discard():
                return
            p = filedialog.askopenfilename(title="Open idea queue", filetypes=[("Idea queue", "*.json")],
                                           initialdir=self.path.parent)
            if p:
                self.path = Path(p)
                self._reload_from_disk()
                self._load_form(None)

        def _create_queue(self):
            if not self._confirm_discard():
                return
            p = filedialog.asksaveasfilename(title="New idea queue", defaultextension=".json",
                                             filetypes=[("Idea queue", "*.json")], initialdir=self.path.parent)
            if not p:
                return
            name = simpledialog.askstring("Project name", "What is this queue for?", parent=self.root)
            save_db(Path(p), empty_db(name or Path(p).stem))
            self.path = Path(p)
            self._reload_from_disk()
            self._load_form(None)

        def _rename_project(self):
            name = simpledialog.askstring("Rename project", "Project name:", initialvalue=self.db["project"],
                                          parent=self.root)
            if name:
                self._write(lambda db: db.__setitem__("project", name.strip()))

        def _export_md(self):
            p = filedialog.asksaveasfilename(title="Export Markdown", defaultextension=".md",
                                             initialfile="IDEAS.md", initialdir=self.path.parent,
                                             filetypes=[("Markdown", "*.md")])
            if p:
                Path(p).write_text(export_markdown(self.db), encoding="utf-8")
                self._set_status(f"Exported to {p}")

        def _show_help(self):
            messagebox.showinfo("Keyboard shortcuts", (
                "With the idea list focused:\n"
                "  A  Approve      D  Deny\n"
                "  R  Revisit      P  Reset to pending\n"
                "  Delete  Delete idea\n"
                "  Up/Down  Move between ideas\n\n"
                "Anywhere:\n"
                "  Ctrl+N  New idea\n"
                "  Ctrl+S  Save edits\n"
                "  Ctrl+F  Search\n"
                "  F5      Reload from disk\n\n"
                "Search matches every word you type against title, description, notes, tags and category."
            ))

        def _set_status(self, text):
            self.status_var.set(text)

        def _on_close(self):
            if self._confirm_discard():
                self.root.destroy()

    root = tk.Tk()
    app = IdeaTrackerApp(root, path)
    if mainloop:
        root.mainloop()
    return app


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def _print_idea(idea: dict, full: bool) -> None:
    head = f"#{idea['id']:<4} [{STATUS_LABELS[idea['status']]:<8}] {idea['category']} | {idea['title']} ({idea['source']})"
    print(head)
    if full:
        if idea["description"]:
            print(f"      {idea['description']}")
        if idea["notes"]:
            print(f"      Notes: {idea['notes']}")
        if idea["tags"]:
            print(f"      Tags: {', '.join(idea['tags'])}")


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--file", type=Path, default=argparse.SUPPRESS,
                        help=f"queue file (default: {DEFAULT_FILE})")
    parser = argparse.ArgumentParser(description="Approve/deny queue for design ideas.", parents=[common])
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("gui", parents=[common], help="open the GUI (default)")

    p_add = sub.add_parser("add", parents=[common], help="add an idea")
    p_add.add_argument("title")
    p_add.add_argument("-d", "--description", default="")
    p_add.add_argument("-c", "--category", default="Uncategorized")
    p_add.add_argument("-s", "--source", default="User")
    p_add.add_argument("-r", "--ref", default="", help="link or reference for where the idea came from")
    p_add.add_argument("-t", "--tags", default="", help="comma-separated")
    p_add.add_argument("-n", "--notes", default="")
    p_add.add_argument("--status", choices=STATUSES, default="pending")

    p_list = sub.add_parser("list", parents=[common], help="list ideas")
    p_list.add_argument("--status", choices=STATUSES)
    p_list.add_argument("--category")
    p_list.add_argument("--source")
    p_list.add_argument("--full", action="store_true", help="include descriptions and notes")
    p_list.add_argument("--json", action="store_true", help="print matching ideas as JSON")

    p_show = sub.add_parser("show", parents=[common], help="show one idea as JSON")
    p_show.add_argument("id", type=int)

    p_set = sub.add_parser("set", parents=[common], help="change an idea's status")
    p_set.add_argument("id", type=int)
    p_set.add_argument("status", choices=STATUSES)
    p_set.add_argument("--note", default="")

    sub.add_parser("stats", parents=[common], help="count ideas by status")

    p_exp = sub.add_parser("export", parents=[common], help="write a Markdown summary")
    p_exp.add_argument("-o", "--out", type=Path, help="output file (default: print)")

    args = parser.parse_args(argv)
    path: Path = getattr(args, "file", DEFAULT_FILE)

    if args.cmd in (None, "gui"):
        run_gui(path)
        return 0

    if args.cmd == "add":
        idea = mutate(path, lambda db: add_idea(db, args.title, args.description, args.category, args.source,
                                                args.ref, args.tags, args.notes, args.status))
        print(f"Added #{idea['id']}: {idea['title']} [{STATUS_LABELS[idea['status']]}]")
        return 0

    if args.cmd == "set":
        def fn(db):
            idea = find_idea(db, args.id)
            if idea is None:
                raise SystemExit(f"No idea #{args.id}")
            set_status(idea, args.status, args.note)
            return idea
        idea = mutate(path, fn)
        print(f"#{idea['id']} is now {STATUS_LABELS[idea['status']]}")
        return 0

    db = load_db(path)
    if args.cmd == "list":
        ideas = [i for i in db["ideas"]
                 if (not args.status or i["status"] == args.status)
                 and (not args.category or i["category"].lower() == args.category.lower())
                 and (not args.source or i["source"].lower() == args.source.lower())]
        if args.json:
            print(json.dumps(ideas, indent=2, ensure_ascii=False))
        else:
            for i in ideas:
                _print_idea(i, args.full)
            print(f"\n{len(ideas)} idea(s)")
    elif args.cmd == "show":
        idea = find_idea(db, args.id)
        if idea is None:
            print(f"No idea #{args.id}", file=sys.stderr)
            return 1
        print(json.dumps(idea, indent=2, ensure_ascii=False))
    elif args.cmd == "stats":
        c = status_counts(db)
        print(f"{db['project']}: {len(db['ideas'])} ideas")
        for s in STATUSES:
            print(f"  {STATUS_LABELS[s]:<9}{c[s]}")
    elif args.cmd == "export":
        md = export_markdown(db)
        if args.out:
            args.out.write_text(md, encoding="utf-8")
            print(f"Wrote {args.out}")
        else:
            print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
