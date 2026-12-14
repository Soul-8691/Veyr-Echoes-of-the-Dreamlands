#!/usr/bin/env python3
"""Conflict Resolver: find and settle contradictions between approved ideas.

Works alongside the Idea Tracker (tools/idea_tracker.py). Conflicts live in
design/conflicts.json; ideas stay in design/ideas.json. Each conflict names two
or more ideas, explains the clash, and can offer suggested resolutions. When
you resolve one, the tool can deny or mark ideas for revisit, write the
decision into each idea's notes, and create a new merged idea (approved).

Usage
-----
GUI (default):
    python tools/conflict_resolver.py

Command line (for scripts / assistants):
    python tools/conflict_resolver.py list [--status open]
    python tools/conflict_resolver.py show 3
    python tools/conflict_resolver.py scan [--threshold 0.2]
    python tools/conflict_resolver.py add "Title" -i 12,40 -s "Why they clash" --source Claude

The scanner suggests new conflicts three ways: competing vocabularies
(term_groups in conflicts.json), approved ideas that cite each other by #id,
and approved ideas with very similar wording. Suggestions you ignore are
remembered so they don't come back.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import idea_tracker as it  # noqa: E402

DEFAULT_IDEAS = it.DEFAULT_FILE
DEFAULT_CONFLICTS = DEFAULT_IDEAS.with_name("conflicts.json")

C_STATUSES = ["open", "resolved", "dismissed"]
C_LABELS = {"open": "Open", "resolved": "Resolved", "dismissed": "Not a conflict"}
C_COLORS = {
    "open": ("#fdf3d0", "#713f12"),
    "resolved": ("#dcf5dc", "#14532d"),
    "dismissed": ("#ececec", "#404040"),
}
ACTIONS = ["keep", "deny", "revisit", "none"]
ACTION_LABELS = {
    "keep": "Keep (write decision into notes)",
    "deny": "Deny",
    "revisit": "Mark Revisit",
    "none": "Leave untouched",
}
LABEL_TO_ACTION = {v: k for k, v in ACTION_LABELS.items()}


# --------------------------------------------------------------------------- #
# Data layer
# --------------------------------------------------------------------------- #
def empty_conflicts() -> dict:
    return {"schema_version": 1, "conflicts": [], "ignored": [], "term_groups": []}


def load_conflicts(path: Path) -> dict:
    if not path.exists():
        return empty_conflicts()
    with open(path, encoding="utf-8") as f:
        db = json.load(f)
    db.setdefault("schema_version", 1)
    for key in ("conflicts", "ignored", "term_groups"):
        db.setdefault(key, [])
    for c in db["conflicts"]:
        c.setdefault("status", "open")
        c.setdefault("summary", "")
        c.setdefault("options", [])
        c.setdefault("source", "User")
        c.setdefault("scan_key", "")
        c.setdefault("resolution", None)
        c.setdefault("history", [])
    return db


def mutate_conflicts(path: Path, fn: Callable[[dict], Any]) -> Any:
    db = load_conflicts(path)
    result = fn(db)
    it.save_db(path, db)
    return result


def find_conflict(db: dict, cid: int) -> dict | None:
    return next((c for c in db["conflicts"] if c["id"] == cid), None)


def parse_ids(text: str | list) -> list[int]:
    if isinstance(text, list):
        return [int(x) for x in text]
    return [int(x) for x in re.findall(r"\d+", text)]


def add_conflict(db: dict, title: str, ideas: list[int], summary: str = "", options: list | None = None,
                 source: str = "User", scan_key: str = "") -> dict:
    stamp = it.now_iso()
    conflict = {
        "id": max((c["id"] for c in db["conflicts"]), default=0) + 1,
        "title": title.strip(),
        "summary": summary.strip(),
        "ideas": list(dict.fromkeys(ideas)),
        "options": options or [],
        "status": "open",
        "source": source,
        "scan_key": scan_key,
        "created_at": stamp,
        "updated_at": stamp,
        "resolution": None,
        "history": [{"at": stamp, "status": "open", "note": "created"}],
    }
    db["conflicts"].append(conflict)
    return conflict


def _set_conflict_status(c: dict, status: str, note: str = "") -> None:
    stamp = it.now_iso()
    c["status"] = status
    c["updated_at"] = stamp
    entry = {"at": stamp, "status": status}
    if note:
        entry["note"] = note
    c["history"].append(entry)


def append_note(idea: dict, text: str) -> None:
    current = (idea.get("notes") or "").rstrip()
    idea["notes"] = f"{current}\n{text}" if current else text
    idea["updated_at"] = it.now_iso()


def apply_resolution(ideas_path: Path, conflicts_path: Path, cid: int, decision: str, option: str,
                     actions: dict[int, str], merged: dict | None) -> int | None:
    """Apply a resolution to both files. Returns the merged idea's id, if one was made."""
    tag = f"[Conflict C{cid}]"

    def on_ideas(db):
        new_id = None
        if merged:
            sources = ", ".join(f"#{i}" for i in actions)
            idea = it.add_idea(
                db, merged["title"], merged.get("description", ""), merged.get("category") or "Uncategorized",
                "User", f"design/conflicts.json (C{cid})", merged.get("tags") or ["merged"],
                f"{tag} Merged from {sources}. {decision}".strip(), status="approved",
            )
            new_id = idea["id"]
        for iid, act in actions.items():
            idea = it.find_idea(db, iid)
            if idea is None or act == "none":
                continue
            extra = f" (merged into #{new_id})" if new_id and act == "deny" else ""
            append_note(idea, f"{tag} {decision}{extra}")
            if act in ("deny", "revisit"):
                it.set_status(idea, "denied" if act == "deny" else "revisit", f"conflict C{cid}{extra}")
        return new_id

    new_id = it.mutate(ideas_path, on_ideas)

    def on_conflicts(db):
        c = find_conflict(db, cid)
        if c is None:
            raise KeyError(f"Conflict C{cid} no longer exists")
        _set_conflict_status(c, "resolved", decision[:300])
        c["resolution"] = {
            "at": c["updated_at"],
            "decision": decision,
            "option": option,
            "actions": {str(k): v for k, v in actions.items()},
            "merged_idea": new_id,
        }

    mutate_conflicts(conflicts_path, on_conflicts)
    return new_id


def dismiss_conflict(path: Path, cid: int, reason: str = "") -> None:
    def fn(db):
        c = find_conflict(db, cid)
        _set_conflict_status(c, "dismissed", reason)
        c["resolution"] = {"at": c["updated_at"], "decision": reason or "Not a conflict", "option": "",
                           "actions": {}, "merged_idea": None}
    mutate_conflicts(path, fn)


def reopen_conflict(path: Path, cid: int) -> None:
    mutate_conflicts(path, lambda db: _set_conflict_status(find_conflict(db, cid), "open", "reopened"))


def approved_ids_in(conflict: dict, ideas_db: dict) -> list[int]:
    return [i for i in conflict["ideas"]
            if (idea := it.find_idea(ideas_db, i)) is not None and idea["status"] == "approved"]


# --------------------------------------------------------------------------- #
# Scanner
# --------------------------------------------------------------------------- #
WORD = re.compile(r"[a-z][a-z'-]{3,}")
STOP = set("""
also among another around away back based because become becomes been before being below between both
called cannot could does doing down each eventually even every first from gets give given gradually have
having here into itself just later least like little make makes many more most much must need needs never
only other others over part perhaps player player's players rather really same should since some something
still such than that their them then there these they thing things this those through time together under
until very want well were what when where whether which while will with within without would your idea ideas
game games world worlds certain could might example e.g. chatgpt follow-up offered pillar emphasis direction
""".split())
CITE = re.compile(r"#(\d+)")


def idea_text(idea: dict) -> str:
    return " ".join([idea["title"], idea["description"], idea.get("notes") or ""])


def tokens(text: str) -> list[str]:
    return [w.strip("'-") for w in WORD.findall(text.lower()) if w not in STOP]


def pair_key(a: int, b: int) -> str:
    lo, hi = sorted((a, b))
    return f"pair:{lo}-{hi}"


def scan(ideas_db: dict, cdb: dict, threshold: float = 0.2, limit: int = 40) -> list[dict]:
    approved = [i for i in ideas_db["ideas"] if i["status"] == "approved"]
    by_id = {i["id"]: i for i in approved}
    ignored = set(cdb["ignored"])
    used_keys = {c["scan_key"] for c in cdb["conflicts"] if c.get("scan_key")}
    covered = set()
    for c in cdb["conflicts"]:
        members = list(c["ideas"])
        merged = (c.get("resolution") or {}).get("merged_idea")
        if merged:  # a merged idea cites its sources; that isn't a new conflict
            members.append(merged)
        for a, b in itertools.combinations(members, 2):
            covered.add(pair_key(a, b))
    skip = ignored | used_keys | covered
    cands: list[dict] = []
    seen: set[str] = set()

    def push(cand):
        if cand["key"] in skip or cand["key"] in seen:
            return
        seen.add(cand["key"])
        cands.append(cand)

    # 1. Competing vocabularies
    texts = {i["id"]: idea_text(i).lower() for i in approved}
    for group in cdb["term_groups"]:
        sides = []
        for alt in group["alternatives"]:
            pats = [re.compile(r"\b" + re.escape(t.lower()) + r"\b") for t in alt]
            sides.append([iid for iid, txt in texts.items() if any(p.search(txt) for p in pats)])
        if sum(1 for s in sides if s) >= 2:
            ids = sorted({x for s in sides for x in s})
            reason = "; ".join(f"{' / '.join(alt)}: {', '.join(f'#{x}' for x in s) or 'none'}"
                               for alt, s in zip(group["alternatives"], sides))
            push({"kind": "Terms", "key": f"term:{group['name']}", "ideas": ids, "score": 1.0,
                  "title": f"Competing terms: {group['name']}", "reason": reason})

    # 2. Approved ideas that cite each other
    for idea in approved:
        for m in CITE.findall(idea_text(idea)):
            other = int(m)
            if other in by_id and other != idea["id"]:
                push({"kind": "Cites", "key": pair_key(idea["id"], other), "ideas": sorted((idea["id"], other)),
                      "score": 0.9, "title": f"#{idea['id']} {idea['title']}  ↔  #{other} {by_id[other]['title']}",
                      "reason": f"#{idea['id']} mentions #{other} in its description or notes."})

    # 3. Similar wording (TF-IDF cosine)
    docs = {iid: Counter(tokens(texts[iid])) for iid in texts}
    df = Counter()
    for counts in docs.values():
        df.update(counts.keys())
    n = len(docs)
    vecs = {}
    for iid, counts in docs.items():
        v = {w: (1 + math.log(tf)) * math.log((1 + n) / (1 + df[w])) for w, tf in counts.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vecs[iid] = {w: x / norm for w, x in v.items()}
    sims = []
    for a, b in itertools.combinations(sorted(vecs), 2):
        va, vb = vecs[a], vecs[b]
        if len(va) > len(vb):
            va, vb = vb, va
        s = sum(x * vb.get(w, 0.0) for w, x in va.items())
        if s >= threshold:
            sims.append((s, a, b))
    sims.sort(reverse=True)
    for s, a, b in sims[:limit]:
        shared = sorted(set(vecs[a]) & set(vecs[b]), key=lambda w: -(vecs[a][w] * vecs[b][w]))[:6]
        push({"kind": "Similar", "key": pair_key(a, b), "ideas": [a, b], "score": round(s, 2),
              "title": f"#{a} {by_id[a]['title']}  ↔  #{b} {by_id[b]['title']}",
              "reason": f"Similar wording ({s:.2f}): {', '.join(shared)}"})
    return cands


# --------------------------------------------------------------------------- #
# GUI
# --------------------------------------------------------------------------- #
def run_gui(ideas_path: Path, conflicts_path: Path, mainloop: bool = True):
    import tkinter as tk
    from tkinter import messagebox, simpledialog, ttk

    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

    POLL_MS = 1500
    FILTERS = ["Open", "Resolved", "Not a conflict", "All"]
    FILTER_TO_STATUS = {"Open": "open", "Resolved": "resolved", "Not a conflict": "dismissed", "All": None}
    MUTED = "#555555"

    class ResolverApp:
        def __init__(self, root: tk.Tk):
            self.root = root
            self.ideas_db = it.empty_db()
            self.cdb = empty_conflicts()
            self.mtimes = (None, None)
            self.current: int | None = None
            self.touched = False
            self.wrap_labels: list[tk.Widget] = []
            self.action_vars: dict[int, tk.StringVar] = {}
            self.prefilled_decision = ""

            root.geometry("1420x880")
            root.minsize(1000, 600)
            self._build_menu()
            self._build_ui()
            root.bind("<Control-n>", lambda e: self._new_conflict())
            root.bind("<Control-k>", lambda e: self._scan_dialog())
            root.bind("<F5>", lambda e: self._reload(force_detail=True))
            root.bind("<Control-Return>", lambda e: self._resolve())
            self._reload()
            self._show(None)
            root.after(POLL_MS, self._poll)

        # ---------------- layout ---------------- #
        def _build_menu(self):
            menu = tk.Menu(self.root)
            filem = tk.Menu(menu, tearoff=False)
            filem.add_command(label="New conflict…", accelerator="Ctrl+N", command=self._new_conflict)
            filem.add_command(label="Scan for conflicts…", accelerator="Ctrl+K", command=self._scan_dialog)
            filem.add_separator()
            filem.add_command(label="Open Idea Tracker", command=self._open_tracker)
            filem.add_command(label="Reload from disk", accelerator="F5",
                              command=lambda: self._reload(force_detail=True))
            filem.add_separator()
            filem.add_command(label="Quit", command=self.root.destroy)
            menu.add_cascade(label="File", menu=filem)
            helpm = tk.Menu(menu, tearoff=False)
            helpm.add_command(label="How it works", command=self._show_help)
            menu.add_cascade(label="Help", menu=helpm)
            self.root.config(menu=menu)

        def _build_ui(self):
            paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
            paned.pack(fill=tk.BOTH, expand=True)
            left = ttk.Frame(paned, padding=8)
            right = ttk.Frame(paned, padding=(8, 8, 0, 8))
            paned.add(left, weight=2)
            paned.add(right, weight=3)

            top = ttk.Frame(left)
            top.pack(fill=tk.X)
            ttk.Label(top, text="Show").pack(side=tk.LEFT)
            self.f_status = tk.StringVar(value="Open")
            cb = ttk.Combobox(top, textvariable=self.f_status, values=FILTERS, state="readonly", width=14)
            cb.pack(side=tk.LEFT, padx=(4, 12))
            self.f_status.trace_add("write", lambda *_: self._refresh_list())
            ttk.Button(top, text="+ New conflict", command=self._new_conflict).pack(side=tk.RIGHT)
            ttk.Button(top, text="Scan for conflicts…", command=self._scan_dialog).pack(side=tk.RIGHT, padx=6)

            listf = ttk.Frame(left)
            listf.pack(fill=tk.BOTH, expand=True, pady=(8, 0))
            cols = ("id", "status", "ideas", "title")
            self.tree = ttk.Treeview(listf, columns=cols, show="headings", selectmode="browse")
            for c, text, w, stretch in (("id", "#", 48, False), ("status", "Status", 104, False),
                                        ("ideas", "Ideas", 56, False), ("title", "Conflict", 360, True)):
                self.tree.heading(c, text=text)
                self.tree.column(c, width=w, stretch=stretch, anchor="w")
            for s in C_STATUSES:
                bg, fg = C_COLORS[s]
                self.tree.tag_configure(s, background=bg, foreground=fg)
            vsb = ttk.Scrollbar(listf, orient=tk.VERTICAL, command=self.tree.yview)
            self.tree.configure(yscrollcommand=vsb.set)
            self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            vsb.pack(side=tk.RIGHT, fill=tk.Y)
            self.tree.bind("<<TreeviewSelect>>", self._on_select)
            self.counts_var = tk.StringVar()
            ttk.Label(left, textvariable=self.counts_var).pack(fill=tk.X, pady=(6, 0))

            # header + scrollable detail + action bar
            self.header_var = tk.StringVar()
            self.header = tk.Label(right, textvariable=self.header_var, anchor="w",
                                   font=("Segoe UI", 12, "bold"), padx=8, pady=6)
            self.header.pack(fill=tk.X, padx=(0, 8))

            bar = ttk.Frame(right, padding=(0, 8, 8, 0))
            bar.pack(side=tk.BOTTOM, fill=tk.X)
            self.btn_resolve = tk.Button(bar, text="Resolve  (Ctrl+Enter)", bg=C_COLORS["resolved"][0],
                                         fg=C_COLORS["resolved"][1], relief=tk.GROOVE, padx=12, pady=4,
                                         command=self._resolve)
            self.btn_resolve.pack(side=tk.LEFT)
            self.btn_dismiss = ttk.Button(bar, text="Not a conflict", command=self._dismiss)
            self.btn_dismiss.pack(side=tk.LEFT, padx=6)
            self.btn_reopen = ttk.Button(bar, text="Reopen", command=self._reopen)
            self.btn_reopen.pack(side=tk.LEFT)
            self.btn_delete = ttk.Button(bar, text="Delete conflict", command=self._delete)
            self.btn_delete.pack(side=tk.RIGHT)

            holder = ttk.Frame(right)
            holder.pack(fill=tk.BOTH, expand=True)
            self.canvas = tk.Canvas(holder, highlightthickness=0)
            dsb = ttk.Scrollbar(holder, orient=tk.VERTICAL, command=self.canvas.yview)
            self.canvas.configure(yscrollcommand=dsb.set)
            self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            dsb.pack(side=tk.RIGHT, fill=tk.Y)
            self.inner = ttk.Frame(self.canvas, padding=(4, 4, 12, 4))
            self.inner_win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
            self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
            self.canvas.bind("<Configure>", self._on_canvas_resize)
            self.canvas.bind("<Enter>", lambda e: self.root.bind_all("<MouseWheel>", self._on_wheel))
            self.canvas.bind("<Leave>", lambda e: self.root.unbind_all("<MouseWheel>"))

            self.status_var = tk.StringVar()
            ttk.Label(self.root, textvariable=self.status_var, anchor="w", padding=(8, 2)).pack(fill=tk.X)

        def _on_canvas_resize(self, event):
            self.canvas.itemconfigure(self.inner_win, width=event.width)
            for lbl in self.wrap_labels:
                try:
                    lbl.configure(wraplength=max(200, event.width - 70))
                except tk.TclError:
                    pass

        def _on_wheel(self, event):
            if isinstance(event.widget, tk.Text) or str(event.widget).startswith(str(self.tree)):
                return
            self.canvas.yview_scroll(int(-event.delta / 120), "units")

        def _wrap(self, parent, text, **kw):
            kw.setdefault("justify", tk.LEFT)
            kw.setdefault("anchor", "w")
            lbl = tk.Label(parent, text=text, wraplength=max(200, self.canvas.winfo_width() - 70), **kw)
            self.wrap_labels.append(lbl)
            return lbl

        def _text(self, parent, height, value=""):
            t = tk.Text(parent, height=height, wrap=tk.WORD, undo=True, font=("Segoe UI", 10),
                        relief=tk.SOLID, borderwidth=1, padx=6, pady=4)
            t.insert("1.0", value)
            t.edit_reset()
            t.bind("<Key>", lambda e: self._touch())
            return t

        def _section(self, text):
            ttk.Label(self.inner, text=text, font=("Segoe UI", 10, "bold")).pack(fill=tk.X, pady=(14, 4))

        def _touch(self):
            self.touched = True

        # ---------------- data sync ---------------- #
        def _file_mtimes(self):
            def m(p):
                try:
                    return p.stat().st_mtime_ns
                except FileNotFoundError:
                    return None
            return (m(ideas_path), m(conflicts_path))

        def _reload(self, force_detail=False):
            try:
                self.ideas_db = it.load_db(ideas_path)
                self.cdb = load_conflicts(conflicts_path)
            except (json.JSONDecodeError, OSError) as exc:
                self._set_status(f"Could not read data: {exc}")
                return False
            self.mtimes = self._file_mtimes()
            self.root.title(f"Conflict Resolver · {self.ideas_db['project']} · {conflicts_path}")
            self._refresh_list()
            if force_detail:
                self._show(self.current)
            return True

        def _poll(self):
            if self._file_mtimes() != self.mtimes:
                if self._reload():
                    if self.touched:
                        self._set_status("Files changed outside the app; your unsaved decision was kept "
                                         "(press F5 to refresh this view).")
                    else:
                        self._show(self.current)
                        self._set_status("Reloaded changes made outside the app.")
            self.root.after(POLL_MS, self._poll)

        # ---------------- list ---------------- #
        def _refresh_list(self):
            want = FILTER_TO_STATUS[self.f_status.get()]
            rows = [c for c in self.cdb["conflicts"] if want is None or c["status"] == want]
            self.tree.delete(*self.tree.get_children())
            for c in sorted(rows, key=lambda c: c["id"]):
                live = len(approved_ids_in(c, self.ideas_db))
                flag = "⚠ " if c["status"] == "open" and live < 2 else ""
                self.tree.insert("", tk.END, iid=str(c["id"]), tags=(c["status"],), values=(
                    f"C{c['id']}", C_LABELS[c["status"]], f"{live}/{len(c['ideas'])}", flag + c["title"]))
            if self.current is not None and self.tree.exists(str(self.current)):
                self.tree.selection_set(str(self.current))
            counts = Counter(c["status"] for c in self.cdb["conflicts"])
            self.counts_var.set("   ".join(f"{C_LABELS[s]}: {counts.get(s, 0)}" for s in C_STATUSES)
                                + "      (Ideas column = still-approved / total)")

        def _on_select(self, _e=None):
            sel = self.tree.selection()
            if not sel:
                return
            cid = int(sel[0])
            if cid == self.current:
                return
            if self.touched and not messagebox.askyesno(
                    "Discard decision?", "You've started writing a decision for this conflict. Discard it?"):
                self.tree.selection_set(str(self.current))
                return
            self._show(cid)

        # ---------------- detail ---------------- #
        def _show(self, cid):
            for w in self.inner.winfo_children():
                w.destroy()
            self.wrap_labels = []
            self.action_vars = {}
            self.touched = False
            self.prefilled_decision = ""
            self.current = cid
            c = find_conflict(self.cdb, cid) if cid is not None else None
            if c is None:
                self.current = None
                self._set_header("Select a conflict, scan for new ones (Ctrl+K) or add one (Ctrl+N)", "dismissed")
                for b in (self.btn_resolve, self.btn_dismiss, self.btn_reopen, self.btn_delete):
                    b.configure(state=tk.DISABLED)
                self.canvas.yview_moveto(0)
                return

            is_open = c["status"] == "open"
            self._set_header(f"C{c['id']}  ·  {C_LABELS[c['status']]}  ·  from {c['source']}", c["status"])
            self.btn_resolve.configure(state=tk.NORMAL if is_open else tk.DISABLED)
            self.btn_dismiss.configure(state=tk.NORMAL if is_open else tk.DISABLED)
            self.btn_reopen.configure(state=tk.DISABLED if is_open else tk.NORMAL)
            self.btn_delete.configure(state=tk.NORMAL)

            self._wrap(self.inner, c["title"], font=("Segoe UI", 13, "bold")).pack(fill=tk.X)
            if c["summary"]:
                self._wrap(self.inner, c["summary"], font=("Segoe UI", 10)).pack(fill=tk.X, pady=(6, 0))

            live = approved_ids_in(c, self.ideas_db)
            if is_open and len(live) < 2:
                self._wrap(self.inner, f"⚠ Only {len(live)} of these ideas is still approved, so this conflict "
                           "may already be settled. Resolve or dismiss it.", fg="#9a3412",
                           font=("Segoe UI", 10, "bold")).pack(fill=tk.X, pady=(8, 0))

            if c.get("resolution"):
                r = c["resolution"]
                box = tk.Frame(self.inner, bg=C_COLORS[c["status"]][0], padx=8, pady=6)
                box.pack(fill=tk.X, pady=(10, 0))
                lines = [f"Decision ({r['at']}): {r['decision']}"]
                if r.get("option"):
                    lines.append(f"Chosen option: {r['option']}")
                if r.get("actions"):
                    lines.append("Actions: " + ", ".join(f"#{k} {v}" for k, v in r["actions"].items()))
                if r.get("merged_idea"):
                    lines.append(f"Merged idea: #{r['merged_idea']}")
                if not is_open:
                    self._wrap(box, "\n".join(lines), bg=C_COLORS[c["status"]][0]).pack(fill=tk.X)
                else:
                    self._wrap(box, "Previously: " + "\n".join(lines), bg=C_COLORS[c["status"]][0]).pack(fill=tk.X)

            # ideas
            self._section(f"Ideas in conflict ({len(c['ideas'])})")
            for iid in c["ideas"]:
                self._idea_card(c, iid, is_open)
            if is_open:
                addrow = ttk.Frame(self.inner)
                addrow.pack(fill=tk.X, pady=(4, 0))
                ttk.Label(addrow, text="Add idea #").pack(side=tk.LEFT)
                add_var = tk.StringVar()
                ent = ttk.Entry(addrow, textvariable=add_var, width=8)
                ent.pack(side=tk.LEFT, padx=4)
                ent.bind("<Return>", lambda e: self._add_idea_to_conflict(add_var.get()))
                ttk.Button(addrow, text="Add", command=lambda: self._add_idea_to_conflict(add_var.get())).pack(
                    side=tk.LEFT)

            if not is_open:
                self.canvas.yview_moveto(0)
                return

            # options
            self._section("Suggested resolutions")
            self.opt_var = tk.IntVar(value=-1)
            for idx, opt in enumerate(c["options"]):
                ttk.Radiobutton(self.inner, text=opt["label"], variable=self.opt_var, value=idx,
                                command=lambda i=idx: self._apply_option(i)).pack(fill=tk.X, anchor="w")
                if opt.get("detail"):
                    self._wrap(self.inner, opt["detail"], fg=MUTED).pack(fill=tk.X, padx=(24, 0), pady=(0, 6))
            ttk.Radiobutton(self.inner, text="My own resolution (write it below)", variable=self.opt_var,
                            value=-1, command=lambda: self._apply_option(-1)).pack(fill=tk.X, anchor="w")

            self._section("Decision (written into each kept/denied idea's notes)")
            self.t_decision = self._text(self.inner, 4)
            self.t_decision.pack(fill=tk.X)

            self._section("Merged idea (optional)")
            self.merge_var = tk.BooleanVar(value=False)
            ttk.Checkbutton(self.inner, text="Create a new approved idea that combines these",
                            variable=self.merge_var, command=self._touch).pack(anchor="w")
            mf = ttk.Frame(self.inner)
            mf.pack(fill=tk.X, pady=(4, 0))
            mf.columnconfigure(1, weight=1)
            self.m_title = tk.StringVar()
            self.m_category = tk.StringVar(value=self._majority_category(c))
            self.m_tags = tk.StringVar(value="merged")
            ttk.Label(mf, text="Title").grid(row=0, column=0, sticky="w", padx=(0, 6))
            ttk.Entry(mf, textvariable=self.m_title).grid(row=0, column=1, sticky="ew")
            ttk.Label(mf, text="Category").grid(row=1, column=0, sticky="w", padx=(0, 6), pady=(4, 0))
            cats = sorted({i["category"] for i in self.ideas_db["ideas"]}, key=str.lower)
            ttk.Combobox(mf, textvariable=self.m_category, values=cats).grid(row=1, column=1, sticky="ew",
                                                                              pady=(4, 0))
            ttk.Label(mf, text="Tags").grid(row=2, column=0, sticky="w", padx=(0, 6), pady=(4, 0))
            ttk.Entry(mf, textvariable=self.m_tags).grid(row=2, column=1, sticky="ew", pady=(4, 0))
            ttk.Label(mf, text="Description").grid(row=3, column=0, sticky="nw", padx=(0, 6), pady=(4, 0))
            self.t_merge = self._text(mf, 5)
            self.t_merge.grid(row=3, column=1, sticky="ew", pady=(4, 0))
            for v in (self.m_title, self.m_tags, self.m_category):
                v.trace_add("write", lambda *_: self._touch())
            self.canvas.yview_moveto(0)
            self.touched = False

        def _idea_card(self, c, iid, is_open):
            idea = it.find_idea(self.ideas_db, iid)
            card = ttk.LabelFrame(self.inner, padding=8)
            card.pack(fill=tk.X, pady=(0, 8))
            if idea is None:
                ttk.Label(card, text=f"#{iid} no longer exists in the idea file.").pack(anchor="w")
                if is_open:
                    ttk.Button(card, text="Remove from conflict",
                               command=lambda: self._remove_idea(iid)).pack(anchor="w", pady=(4, 0))
                return
            bg, fg = it.STATUS_COLORS[idea["status"]]
            head = tk.Frame(card, bg=bg)
            head.pack(fill=tk.X)
            tk.Label(head, text=f"#{iid}  {it.STATUS_LABELS[idea['status']]}  ·  {idea['category']}",
                     bg=bg, fg=fg, font=("Segoe UI", 9, "bold"), padx=6, pady=2).pack(side=tk.LEFT)
            self._wrap(card, idea["title"], font=("Segoe UI", 10, "bold")).pack(fill=tk.X, pady=(4, 0))
            if idea["description"]:
                self._wrap(card, idea["description"]).pack(fill=tk.X, pady=(2, 0))
            if idea.get("notes"):
                self._wrap(card, "Your notes: " + idea["notes"], fg="#1d4ed8",
                           font=("Segoe UI", 10, "italic")).pack(fill=tk.X, pady=(4, 0))
            if not is_open:
                return
            row = ttk.Frame(card)
            row.pack(fill=tk.X, pady=(6, 0))
            ttk.Label(row, text="On resolve:").pack(side=tk.LEFT)
            default = "keep" if idea["status"] == "approved" else "none"
            var = tk.StringVar(value=ACTION_LABELS[default])
            self.action_vars[iid] = var
            combo = ttk.Combobox(row, textvariable=var, state="readonly", width=30,
                                 values=[ACTION_LABELS[a] for a in ACTIONS])
            combo.pack(side=tk.LEFT, padx=6)
            combo.bind("<<ComboboxSelected>>", lambda e: self._touch())
            ttk.Button(row, text="Remove from conflict", command=lambda: self._remove_idea(iid)).pack(side=tk.RIGHT)
            ttk.Button(row, text="Edit idea…", command=lambda: self._edit_idea(iid)).pack(side=tk.RIGHT, padx=6)

        def _majority_category(self, c):
            cats = Counter(i["category"] for x in c["ideas"] if (i := it.find_idea(self.ideas_db, x)))
            return cats.most_common(1)[0][0] if cats else ""

        def _apply_option(self, idx):
            c = find_conflict(self.cdb, self.current)
            if c is None:
                return
            current_text = self.t_decision.get("1.0", "end-1c").strip()
            opt = c["options"][idx] if 0 <= idx < len(c["options"]) else None
            new_prefill = (opt.get("decision") or f"{opt['label']}. {opt.get('detail', '')}".strip()) if opt else ""
            if not current_text or current_text == self.prefilled_decision:
                self.t_decision.delete("1.0", tk.END)
                self.t_decision.insert("1.0", new_prefill)
                self.prefilled_decision = new_prefill
            presets = {int(k): v for k, v in (opt or {}).get("actions", {}).items()}
            for iid, var in self.action_vars.items():
                idea = it.find_idea(self.ideas_db, iid)
                fallback = "keep" if idea and idea["status"] == "approved" else "none"
                var.set(ACTION_LABELS[presets.get(iid, fallback)])
            if opt and opt.get("merge_title"):
                self.merge_var.set(True)
                self.m_title.set(opt["merge_title"])
                if opt.get("merge_category"):
                    self.m_category.set(opt["merge_category"])
                self.t_merge.delete("1.0", tk.END)
                self.t_merge.insert("1.0", opt.get("merge_description", ""))
            else:
                self.merge_var.set(False)
            self.touched = True

        # ---------------- actions ---------------- #
        def _resolve(self):
            if self.current is None:
                return
            c = find_conflict(self.cdb, self.current)
            if c is None or c["status"] != "open":
                return
            decision = self.t_decision.get("1.0", "end-1c").strip()
            idx = self.opt_var.get()
            option = c["options"][idx]["label"] if 0 <= idx < len(c["options"]) else ""
            if not decision:
                if not option:
                    messagebox.showwarning("No decision", "Pick a suggested resolution or write your decision.")
                    return
                decision = option
            actions = {iid: LABEL_TO_ACTION[v.get()] for iid, v in self.action_vars.items()}
            merged = None
            if self.merge_var.get():
                title = self.m_title.get().strip()
                if not title:
                    messagebox.showwarning("Merged idea", "Give the merged idea a title, or untick the box.")
                    return
                merged = {"title": title, "description": self.t_merge.get("1.0", "end-1c").strip(),
                          "category": self.m_category.get().strip(), "tags": it.parse_tags(self.m_tags.get())}
            summary = []
            for act, verb in (("deny", "Deny"), ("revisit", "Mark Revisit"), ("keep", "Add the decision to notes of")):
                ids = [f"#{i}" for i, a in actions.items() if a == act]
                if ids:
                    summary.append(f"• {verb}: {', '.join(ids)}")
            if merged:
                summary.append(f"• Create approved idea: “{merged['title']}”")
            if not messagebox.askyesno("Resolve conflict",
                                       f"Resolve C{c['id']} with:\n\n{decision}\n\n" + "\n".join(summary)):
                return
            try:
                new_id = apply_resolution(ideas_path, conflicts_path, c["id"], decision, option, actions, merged)
            except Exception as exc:
                messagebox.showerror("Resolve failed", str(exc))
                return
            done = c["id"]
            self.touched = False
            self._reload()
            nxt = self._next_open(done)
            self._show(nxt)
            if nxt is not None and self.tree.exists(str(nxt)):
                self.tree.selection_set(str(nxt))
                self.tree.see(str(nxt))
            self._set_status(f"Resolved C{done}." + (f" Created idea #{new_id}." if new_id else ""))

        def _next_open(self, after):
            opens = sorted(c["id"] for c in self.cdb["conflicts"] if c["status"] == "open")
            later = [x for x in opens if x > after]
            return (later or opens or [None])[0]

        def _dismiss(self):
            if self.current is None:
                return
            reason = simpledialog.askstring("Not a conflict",
                                            "Why don't these conflict? (optional; e.g. how they fit together)",
                                            parent=self.root)
            if reason is None:
                return
            cid = self.current
            dismiss_conflict(conflicts_path, cid, reason.strip())
            self.touched = False
            self._reload()
            self._show(self._next_open(cid))
            self._set_status(f"Marked C{cid} as not a conflict.")

        def _reopen(self):
            if self.current is None:
                return
            if not messagebox.askyesno("Reopen", "Reopen this conflict?\n\nIdea status changes and notes from the "
                                       "earlier resolution are NOT undone; change them in the Idea Tracker if "
                                       "needed."):
                return
            cid = self.current
            reopen_conflict(conflicts_path, cid)
            self._reload()
            self._show(cid)

        def _delete(self):
            if self.current is None:
                return
            cid = self.current
            if not messagebox.askyesno("Delete conflict", f"Permanently delete C{cid}? Ideas are not changed."):
                return
            mutate_conflicts(conflicts_path, lambda db: db["conflicts"].remove(find_conflict(db, cid)))
            self.touched = False
            self._reload()
            self._show(None)

        def _add_idea_to_conflict(self, text):
            ids = parse_ids(text)
            if not ids:
                return
            missing = [i for i in ids if it.find_idea(self.ideas_db, i) is None]
            if missing:
                messagebox.showwarning("Unknown idea", f"No idea {', '.join('#%d' % i for i in missing)}.")
                return
            cid = self.current

            def fn(db):
                c = find_conflict(db, cid)
                c["ideas"] = list(dict.fromkeys(c["ideas"] + ids))
                c["updated_at"] = it.now_iso()
            mutate_conflicts(conflicts_path, fn)
            self._reload(force_detail=True)

        def _remove_idea(self, iid):
            cid = self.current

            def fn(db):
                c = find_conflict(db, cid)
                c["ideas"] = [x for x in c["ideas"] if x != iid]
                c["updated_at"] = it.now_iso()
            mutate_conflicts(conflicts_path, fn)
            self._reload(force_detail=True)

        def _edit_idea(self, iid):
            idea = it.find_idea(self.ideas_db, iid)
            if idea is None:
                return
            win = tk.Toplevel(self.root)
            win.title(f"Edit idea #{iid}")
            win.geometry("720x560")
            win.transient(self.root)
            frm = ttk.Frame(win, padding=10)
            frm.pack(fill=tk.BOTH, expand=True)
            frm.columnconfigure(1, weight=1)
            v_title = tk.StringVar(value=idea["title"])
            v_cat = tk.StringVar(value=idea["category"])
            ttk.Label(frm, text="Title").grid(row=0, column=0, sticky="w")
            ttk.Entry(frm, textvariable=v_title).grid(row=0, column=1, sticky="ew")
            ttk.Label(frm, text="Category").grid(row=1, column=0, sticky="w", pady=(6, 0))
            ttk.Entry(frm, textvariable=v_cat).grid(row=1, column=1, sticky="ew", pady=(6, 0))
            ttk.Label(frm, text="Description").grid(row=2, column=0, sticky="nw", pady=(6, 0))
            t_desc = tk.Text(frm, height=12, wrap=tk.WORD, font=("Segoe UI", 10), relief=tk.SOLID, borderwidth=1)
            t_desc.insert("1.0", idea["description"])
            t_desc.grid(row=2, column=1, sticky="nsew", pady=(6, 0))
            ttk.Label(frm, text="Notes").grid(row=3, column=0, sticky="nw", pady=(6, 0))
            t_notes = tk.Text(frm, height=6, wrap=tk.WORD, font=("Segoe UI", 10), relief=tk.SOLID, borderwidth=1)
            t_notes.insert("1.0", idea.get("notes", ""))
            t_notes.grid(row=3, column=1, sticky="nsew", pady=(6, 0))
            frm.rowconfigure(2, weight=3)
            frm.rowconfigure(3, weight=1)

            def save():
                vals = {"title": v_title.get(), "category": v_cat.get(),
                        "description": t_desc.get("1.0", "end-1c"), "notes": t_notes.get("1.0", "end-1c")}
                if not vals["title"].strip():
                    messagebox.showwarning("Missing title", "The idea needs a title.", parent=win)
                    return

                def fn(db):
                    target = it.find_idea(db, iid)
                    if target is None:
                        raise KeyError(f"Idea #{iid} no longer exists")
                    it.update_fields(target, vals)
                try:
                    it.mutate(ideas_path, fn)
                except Exception as exc:
                    messagebox.showerror("Save failed", str(exc), parent=win)
                    return
                win.destroy()
                was_touched = self.touched
                self._reload(force_detail=not was_touched)
                self._set_status(f"Saved idea #{iid}." + (" (Press F5 to refresh the view.)" if was_touched else ""))

            btns = ttk.Frame(frm)
            btns.grid(row=4, column=0, columnspan=2, sticky="e", pady=(10, 0))
            ttk.Button(btns, text="Save", command=save).pack(side=tk.LEFT)
            ttk.Button(btns, text="Cancel", command=win.destroy).pack(side=tk.LEFT, padx=(6, 0))

        def _new_conflict(self, ideas_text="", title="", summary=""):
            win = tk.Toplevel(self.root)
            win.title("New conflict")
            win.geometry("640x380")
            win.transient(self.root)
            frm = ttk.Frame(win, padding=10)
            frm.pack(fill=tk.BOTH, expand=True)
            frm.columnconfigure(1, weight=1)
            v_title = tk.StringVar(value=title)
            v_ids = tk.StringVar(value=ideas_text)
            ttk.Label(frm, text="Title").grid(row=0, column=0, sticky="w")
            ttk.Entry(frm, textvariable=v_title).grid(row=0, column=1, sticky="ew")
            ttk.Label(frm, text="Idea #s").grid(row=1, column=0, sticky="w", pady=(6, 0))
            ttk.Entry(frm, textvariable=v_ids).grid(row=1, column=1, sticky="ew", pady=(6, 0))
            ttk.Label(frm, text="Why they clash").grid(row=2, column=0, sticky="nw", pady=(6, 0))
            t_sum = tk.Text(frm, height=8, wrap=tk.WORD, font=("Segoe UI", 10), relief=tk.SOLID, borderwidth=1)
            t_sum.insert("1.0", summary)
            t_sum.grid(row=2, column=1, sticky="nsew", pady=(6, 0))
            frm.rowconfigure(2, weight=1)

            def create():
                ids = parse_ids(v_ids.get())
                if not v_title.get().strip() or len(ids) < 2:
                    messagebox.showwarning("New conflict", "Give it a title and at least two idea numbers.",
                                           parent=win)
                    return
                missing = [i for i in ids if it.find_idea(self.ideas_db, i) is None]
                if missing:
                    messagebox.showwarning("Unknown idea", f"No idea {', '.join('#%d' % i for i in missing)}.",
                                           parent=win)
                    return
                new = mutate_conflicts(conflicts_path, lambda db: add_conflict(
                    db, v_title.get(), ids, t_sum.get("1.0", "end-1c")))
                win.destroy()
                self.f_status.set("Open")
                self._reload()
                self._show(new["id"])
                self.tree.selection_set(str(new["id"]))

            btns = ttk.Frame(frm)
            btns.grid(row=3, column=0, columnspan=2, sticky="e", pady=(10, 0))
            ttk.Button(btns, text="Create", command=create).pack(side=tk.LEFT)
            ttk.Button(btns, text="Cancel", command=win.destroy).pack(side=tk.LEFT, padx=(6, 0))

        def _scan_dialog(self):
            self._reload()
            cands = scan(self.ideas_db, self.cdb)
            win = tk.Toplevel(self.root)
            win.title("Scan for conflicts")
            win.geometry("1100x620")
            win.transient(self.root)
            frm = ttk.Frame(win, padding=10)
            frm.pack(fill=tk.BOTH, expand=True)
            self._wrap(frm, "Possible conflicts among approved ideas. Terms = the ideas use competing names for "
                       "the same thing; Cites = one approved idea refers to another; Similar = close wording "
                       "(often duplicates). Select rows (Ctrl/Shift for several), then add them as conflicts or "
                       "ignore them for good.", fg=MUTED).pack(fill=tk.X)
            tf = ttk.Frame(frm)
            tf.pack(fill=tk.BOTH, expand=True, pady=(8, 0))
            tree = ttk.Treeview(tf, columns=("kind", "score", "ideas", "title"), show="headings",
                                selectmode="extended")
            for col, text, w, stretch in (("kind", "Kind", 70, False), ("score", "Score", 56, False),
                                          ("ideas", "Ideas", 160, False), ("title", "Candidate", 700, True)):
                tree.heading(col, text=text)
                tree.column(col, width=w, stretch=stretch, anchor="w")
            sb = ttk.Scrollbar(tf, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=sb.set)
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            sb.pack(side=tk.RIGHT, fill=tk.Y)
            by_key = {}
            for cand in cands:
                by_key[cand["key"]] = cand
                ids = ", ".join(f"#{i}" for i in cand["ideas"])
                tree.insert("", tk.END, iid=cand["key"], values=(cand["kind"], cand["score"],
                                                                 ids if len(ids) < 40 else ids[:37] + "…",
                                                                 cand["title"]))
            detail = tk.Text(frm, height=7, wrap=tk.WORD, font=("Segoe UI", 10), relief=tk.SOLID, borderwidth=1,
                             background="#f6f6f6")
            detail.pack(fill=tk.X, pady=(8, 0))

            def on_sel(_e=None):
                sel = tree.selection()
                detail.configure(state=tk.NORMAL)
                detail.delete("1.0", tk.END)
                if sel:
                    cand = by_key[sel[0]]
                    lines = [cand["reason"], ""]
                    for i in cand["ideas"]:
                        idea = it.find_idea(self.ideas_db, i)
                        lines.append(f"#{i} {idea['title']}: {idea['description'][:220]}")
                    detail.insert("1.0", "\n".join(lines))
                detail.configure(state=tk.DISABLED)
            tree.bind("<<TreeviewSelect>>", on_sel)

            def add_selected():
                sel = list(tree.selection())
                if not sel:
                    return

                def fn(db):
                    for key in sel:
                        cand = by_key[key]
                        add_conflict(db, cand["title"], cand["ideas"], cand["reason"], source="scan", scan_key=key)
                mutate_conflicts(conflicts_path, fn)
                tree.delete(*sel)
                self.f_status.set("Open")
                self._reload()
                self._set_status(f"Added {len(sel)} conflict(s) from the scan.")

            def ignore_selected():
                sel = list(tree.selection())
                if not sel:
                    return
                mutate_conflicts(conflicts_path, lambda db: db["ignored"].extend(
                    k for k in sel if k not in db["ignored"]))
                tree.delete(*sel)
                self._reload()

            btns = ttk.Frame(frm)
            btns.pack(fill=tk.X, pady=(8, 0))
            ttk.Label(btns, text=f"{len(cands)} candidate(s)").pack(side=tk.LEFT)
            ttk.Button(btns, text="Close", command=win.destroy).pack(side=tk.RIGHT)
            ttk.Button(btns, text="Ignore selected", command=ignore_selected).pack(side=tk.RIGHT, padx=6)
            ttk.Button(btns, text="Add selected as conflicts", command=add_selected).pack(side=tk.RIGHT)

        def _open_tracker(self):
            script = Path(__file__).resolve().parent / "idea_tracker.py"
            subprocess.Popen([sys.executable, str(script), "--file", str(ideas_path)])

        def _show_help(self):
            messagebox.showinfo("How it works", (
                "1. Pick an open conflict on the left (or scan / add one).\n"
                "2. Read the ideas involved and your notes on them.\n"
                "3. Choose a suggested resolution or write your own decision.\n"
                "   Choosing a suggestion presets what happens to each idea.\n"
                "4. Per idea, choose: Keep (decision is added to its notes), Deny,\n"
                "   Mark Revisit, or Leave untouched.\n"
                "5. Optionally create a merged idea that replaces the originals.\n"
                "6. Resolve (Ctrl+Enter).\n\n"
                "'Not a conflict' closes it without touching ideas. Reopen does not undo\n"
                "idea changes. ⚠ marks open conflicts with fewer than two approved ideas left.\n\n"
                "Shortcuts: Ctrl+N new conflict, Ctrl+K scan, F5 reload."
            ))

        def _set_header(self, text, status):
            bg, fg = C_COLORS[status]
            self.header_var.set(text)
            self.header.configure(bg=bg, fg=fg)

        def _set_status(self, text):
            self.status_var.set(text)

    root = tk.Tk()
    app = ResolverApp(root)
    if mainloop:
        root.mainloop()
    return app


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--file", type=Path, default=argparse.SUPPRESS,
                        help=f"conflicts file (default: {DEFAULT_CONFLICTS})")
    common.add_argument("--ideas", dest="ideas_file", type=Path, default=argparse.SUPPRESS,
                        help=f"ideas file (default: {DEFAULT_IDEAS})")
    parser = argparse.ArgumentParser(description="Find and resolve conflicts between approved ideas.",
                                     parents=[common])
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("gui", parents=[common], help="open the GUI (default)")
    p_list = sub.add_parser("list", parents=[common], help="list conflicts")
    p_list.add_argument("--status", choices=C_STATUSES)
    p_show = sub.add_parser("show", parents=[common], help="show one conflict as JSON")
    p_show.add_argument("id", type=int)
    p_scan = sub.add_parser("scan", parents=[common], help="print suggested conflicts")
    p_scan.add_argument("--threshold", type=float, default=0.2)
    p_add = sub.add_parser("add", parents=[common], help="add a conflict")
    p_add.add_argument("title")
    p_add.add_argument("--idea-ids", "-i", required=True, help="comma-separated idea numbers")
    p_add.add_argument("-s", "--summary", default="")
    p_add.add_argument("--source", default="User")

    args = parser.parse_args(argv)
    cpath: Path = getattr(args, "file", DEFAULT_CONFLICTS)
    ipath: Path = getattr(args, "ideas_file", DEFAULT_IDEAS)

    if args.cmd in (None, "gui"):
        run_gui(ipath, cpath)
        return 0
    if args.cmd == "add":
        ids = parse_ids(args.idea_ids)
        c = mutate_conflicts(cpath, lambda db: add_conflict(db, args.title, ids, args.summary, source=args.source))
        print(f"Added C{c['id']}: {c['title']}")
        return 0

    cdb = load_conflicts(cpath)
    idb = it.load_db(ipath)
    if args.cmd == "list":
        rows = [c for c in cdb["conflicts"] if not args.status or c["status"] == args.status]
        for c in rows:
            live = len(approved_ids_in(c, idb))
            print(f"C{c['id']:<3} [{C_LABELS[c['status']]:<14}] {live}/{len(c['ideas'])} approved | {c['title']}")
        print(f"\n{len(rows)} conflict(s)")
    elif args.cmd == "show":
        c = find_conflict(cdb, args.id)
        if c is None:
            print(f"No conflict C{args.id}", file=sys.stderr)
            return 1
        print(json.dumps(c, indent=2, ensure_ascii=False))
    elif args.cmd == "scan":
        for cand in scan(idb, cdb, args.threshold):
            print(f"[{cand['kind']:<7}] {', '.join(f'#{i}' for i in cand['ideas'])}\n    {cand['title']}\n"
                  f"    {cand['reason']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
