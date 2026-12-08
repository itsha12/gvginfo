"""The plays file read on demand: an index of byte spans beside it, each match's record and each moment record read when asked for.

  python3 tools/golden/plays_store.py write <plays file> [--out <store>]      the index, <plays file>.store, in one pass without holding the file
  python3 tools/golden/plays_store.py check <plays file>                      the whole file's digest, then the store put back together against a plain load
  python3 tools/golden/plays_store.py info  <plays file>                      what the index holds

The full run's plays file (`moments.py all`) is 3.3 GB of JSON: `matches`, `records` (the moment records), `plays`, then `flag_cost`, one record
a match (2.5 GB of it), and `errors`. Loaded whole it takes about 17 GB, and every report, coverage.py and the gates held that at once on a 16 GB
runner (ENGINE_NOTES 9). No reader needs every match's record at once: each asks for one match's part, or walks the matches keeping small extracts.

The store holds no copy of the data. `<plays file>.store` is an index of where, in the plays file, each top-level value, each match's record and
each of its parts, and each moment record and each of its fields start and end (bytes). `load(path)` gives the same D as `json.load`, except:
  D["flag_cost"]   a FlagCost: a Mapping (not a dict) of light MatchRecord handles in the file's order. A handle knows its parts' names and reads a
                   part only when asked for (`h[part]`, `h.get(part)`), parsed from exactly the bytes `json.load` would have parsed.
  D["records"]     a Records: a Sequence of light MomentRecord handles in the file's order, each a Mapping over its fields, read the same way.
                   `fields(records, names)` gives the named fields of every record, one record at a time (the price reads four, cases.py 160).
Everything else (`matches`, `plays`, `errors`) is read whole, as before. The plays file stays the one true form: the store is valid only for the
exact file it was written from (its size and the digests of its first and last MiB are checked on opening; a mismatch stops the run, R-460).

A value read is kept in one cache per process until the cache passes its budget (GVG_STORE_BUDGET, MB of JSON text, default 512); then the least
recently used go. A report that reads less never drops anything. Switches (environment):
  GVG_STORE=off       a plain json.load always (the "whole load" side of a comparison)
  GVG_STORE=require   stop (R-460) if no store sits beside the file (the workflows: a lost artifact is never a silent 17 GB load)
  GVG_STORE_BUDGET=0  keep nothing: every access reads again and returns a new object
  GVG_STORE_CHECK=1   keep every object handed out and compare each with its text at exit: one changed in place stops the run (exit 3)
A handle cannot be pickled, dumped as JSON or deep-copied: it fails loudly (TypeError), never reads as empty. `dict(h)` fetches every part.
Interface and reasons: the store build's notes (store-interface.md); ENGINE_NOTES 9.
"""
import atexit, collections, gzip, hashlib, json, mmap, os, sys, time
from collections.abc import Mapping, Sequence

FORMAT = "gvginfo.plays-store.1"
END_MIB = 1 << 20                     # the digests of the file's first and last MiB, checked on every opening
CHUNK = 64 << 20                      # the writer's window of text, in bytes
WS = " \t\n\r"


def _say(msg):
    print(f"plays_store: {msg}", file=sys.stderr, flush=True)


# ---- the writer

class _Text:
    """The plays file as text, walked forward a value at a time through a window of it; positions kept in bytes of the file."""

    def __init__(self, mm):
        self.mm, self.size = mm, len(mm)
        self._fill(0, CHUNK)

    def _fill(self, b, n):
        raw = self.mm[b:b + n]
        try: s = raw.decode("utf-8")
        except UnicodeDecodeError as e:
            if e.start < len(raw) - 4: raise                      # a fault inside the window, not a character cut at its end
            raw = raw[:e.start]; s = raw.decode("utf-8")
        self.s, self.base, self.c, self.ascii, self.end_b = s, b, 0, raw.isascii(), b + len(raw)
        self.cc, self.cb = 0, b                                   # the last char position whose byte position is known (non-ASCII text)

    def byte(self, c=None):
        """The file's byte position of char c of the window (by default the cursor)."""
        c = self.c if c is None else c
        if self.ascii: return self.base + c
        self.cb += len(self.s[self.cc:c].encode("utf-8")); self.cc = c
        return self.cb

    def _room(self, need=1 << 20):
        if len(self.s) - self.c < need and self.end_b < self.size:
            self._fill(self.byte(), CHUNK)

    def skip(self):
        s = self.s
        while True:
            while self.c < len(s) and s[self.c] in WS: self.c += 1
            if self.c < len(s) or self.end_b >= self.size: return
            self._fill(self.byte(), CHUNK); s = self.s

    def peek(self):
        self.skip()
        if self.c >= len(self.s): raise ValueError(f"plays_store: the file ends at byte {self.byte()} inside a value")
        return self.s[self.c]

    def expect(self, ch):
        """Step past `ch` at the cursor; returns its byte position."""
        if self.peek() != ch: raise ValueError(f"plays_store: expected {ch!r} at byte {self.byte()}, found {self.s[self.c]!r}")
        at = self.byte(); self.c += 1
        return at

    def value(self):
        """Parse the value at the cursor; returns (value, start byte, end byte)."""
        self.peek(); self._room()
        n = CHUNK
        while True:
            try:
                v, end = _DEC.raw_decode(self.s, self.c)
                break
            except json.JSONDecodeError:
                at = self.byte()
                if self.end_b >= self.size: raise
                n *= 2; self._fill(at, n)                            # the value runs past the window: a wider one from its start
        start = self.byte(); self.c = end
        return v, start, self.byte()


_DEC = json.JSONDecoder()


def _walk(t, on_member):
    """An object at the cursor: on_member(key) is called for each member with the cursor at its value and must leave it past the value. Returns
    the object's (start, end) bytes."""
    start = t.expect("{")
    if t.peek() == "}": t.c += 1; return start, t.byte()
    while True:
        k, _, _ = t.value()
        t.expect(":")
        on_member(k)
        ch = t.peek(); t.c += 1
        if ch == "}": return start, t.byte()
        if ch != ",": raise ValueError(f"plays_store: expected ',' or '}}' at byte {t.byte()}")


def _walk_array(t, on_elem):
    start = t.expect("[")
    if t.peek() == "]": t.c += 1; return start, t.byte()
    while True:
        on_elem()
        ch = t.peek(); t.c += 1
        if ch == "]": return start, t.byte()
        if ch != ",": raise ValueError(f"plays_store: expected ',' or ']' at byte {t.byte()}")


def _members(t):
    """The members of the object at the cursor, each [key, start, end], its values parsed one at a time (or the value whole if not an object)."""
    if t.peek() != "{":
        _, s, e = t.value(); return None, s, e
    out = []
    def one(k):
        _, s, e = t.value(); out.append([k, s, e])
    s, e = _walk(t, one)
    return out, s, e


def write(path, out=None):
    """The index of `path`, written to `out` (default <path>.store) in one pass over the file."""
    out = out or path + ".store"
    if path.endswith(".gz"): raise SystemExit("plays_store: the store reads the plays file by seek: gunzip it first (R-460)")
    t0 = time.time()
    with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
        size = len(mm)
        t = _Text(mm)
        top, fc, rec_rows, rec_keys, key_no = [], [], [], [], {}

        def member(k):
            if k == "flag_cost" and t.peek() == "{":
                def match(rid):
                    parts, s, e = _members(t); fc.append([rid, s, e, parts])
                s, e = _walk(t, match)
            elif k == "records" and t.peek() == "[":
                def rec():
                    m, s, e = _members(t)
                    if m is None: rec_rows.append([None, s, e, None, None]); return
                    names = tuple(x[0] for x in m)
                    if names not in key_no: key_no[names] = len(rec_keys); rec_keys.append(list(names))
                    rid = next((json.loads(mm[a:b]) for n, a, b in m if n == "rid"), None)
                    rec_rows.append([rid, s, e, key_no[names], [x for _, a, b in m for x in (a, b)]])
                s, e = _walk_array(t, rec)
            elif t.peek() == "[":                                   # matches, plays and the rest: walked a value at a time, only their span kept
                s, e = _walk_array(t, lambda: t.value())
            elif t.peek() == "{":
                s, e = _walk(t, lambda _k: t.value())
            else:
                _, s, e = t.value()
            top.append([k, s, e])

        _walk(t, member)
        t.skip()
        if t.byte() != size: raise ValueError(f"plays_store: text after the plays file's object at byte {t.byte()} of {size}")
        dig = {"name": os.path.basename(path), "size": size, "head": _digest(mm[:END_MIB]), "tail": _digest(mm[max(0, size - END_MIB):]),
               "blake2b": hashlib.blake2b(mm, digest_size=20).hexdigest()}
    idx = {"format": FORMAT, "plays": dig, "written": {"by": "tools/golden/plays_store.py write", "seconds": round(time.time() - t0, 1)}, "top": top}
    keys = [k for k, _, _ in top]
    if "flag_cost" in keys: idx["flag_cost"] = fc
    if "records" in keys: idx["records"] = {"keys": rec_keys, "rows": rec_rows}
    with open(out + ".tmp", "w") as f: json.dump(idx, f, separators=(",", ":"))
    os.replace(out + ".tmp", out)
    n_parts = sum(len(p or ()) for *_, p in fc)
    _say(f"written {out}: {len(fc)} match records ({n_parts} parts), {len(rec_rows)} moment records, top {keys}; "
         f"{size / 1e9:.2f} GB read in {time.time() - t0:.0f} s, index {os.path.getsize(out) / 1e6:.1f} MB")
    return out


def _digest(b):
    return hashlib.blake2b(b, digest_size=20).hexdigest()


# ---- the reader

_CHECK = os.environ.get("GVG_STORE_CHECK") == "1"
_HANDED = []                                 # GVG_STORE_CHECK: every object handed out, with where it came from


def _fail_changed(obj, store, s, e, label):
    if json.dumps(obj) != json.dumps(json.loads(store._read(s, e))):
        _say(f"STOPPED (R-460): {label} was changed in place by the report after it was read (GVG_STORE_CHECK): with the store it would be read again unchanged")
        sys.stdout.flush(); sys.stderr.flush(); os._exit(3)


@atexit.register
def _check_all():
    for obj, store, s, e, label in _HANDED: _fail_changed(obj, store, s, e, label)


_STORES = []                                 # every store opened in this process (clear())


def clear():
    """Empty every store's cache and close its open file in this process: before a pool forks, so the workers start with nothing of the plays
    file (cases.py's pressure report, as its `del FC` did with a whole load). Handles stay usable: a part asked for again is read again."""
    for st in _STORES:
        st.cache.clear(); st.held = 0
        if st._fd is not None and st._pid == os.getpid(): os.close(st._fd)
        st._fd, st._pid = None, None


class _Store:
    def __init__(self, path, store_path):
        _STORES.append(self)
        self.path = path
        with open(store_path) as f: self.idx = json.load(f)
        if self.idx.get("format") != FORMAT: raise SystemExit(f"plays_store: {store_path} is not a store of this format ({self.idx.get('format')}) (R-460)")
        p = self.idx["plays"]
        size = os.path.getsize(path)
        with open(path, "rb") as f:
            head = f.read(END_MIB); f.seek(max(0, size - END_MIB)); tail = f.read()
        if size != p["size"] or _digest(head) != p["head"] or _digest(tail) != p["tail"]:
            raise SystemExit(f"plays_store: {store_path} was not written from this {path} (size or digest differs): write it again (R-460)")
        self._fd, self._pid = None, None
        mb = float(os.environ.get("GVG_STORE_BUDGET", "512"))
        self.budget = int(mb * (1 << 20))
        self.cache, self.held = collections.OrderedDict(), 0

    def _read(self, s, e):
        if self._pid != os.getpid():                             # a forked worker opens the file for itself
            self._fd, self._pid = os.open(self.path, os.O_RDONLY | getattr(os, "O_BINARY", 0)), os.getpid()
        b = os.pread(self._fd, e - s, s) if hasattr(os, "pread") else self._pread_win(s, e)
        if len(b) != e - s: raise SystemExit(f"plays_store: {self.path} ends before byte {e} (R-460)")
        return b

    def _pread_win(self, s, e):                                  # Windows has no os.pread
        os.lseek(self._fd, s, os.SEEK_SET); return os.read(self._fd, e - s)

    def parse(self, s, e, label):
        v = json.loads(self._read(s, e))
        if _CHECK: _HANDED.append((v, self, s, e, label))
        return v

    def get(self, key, s, e, label):
        c = self.cache
        if key in c:
            c.move_to_end(key); return c[key][0]
        v = self.parse(s, e, label)
        if self.budget <= 0: return v
        n = e - s
        c[key] = (v, n); self.held += n
        while self.held > self.budget and len(c) > 1:
            k, (old, m) = c.popitem(last=False); self.held -= m
        return v

    def load(self):
        idx, D = self.idx, {}
        for k, s, e in idx["top"]:
            if k == "flag_cost" and "flag_cost" in idx: D[k] = FlagCost(self, idx["flag_cost"])
            elif k == "records" and "records" in idx: D[k] = Records(self, idx["records"])
            else: D[k] = json.loads(self._read(s, e))
        return D


def _no(self, *a):
    raise TypeError(f"plays_store: a {type(self).__name__} is a handle on the plays file and cannot be pickled or copied whole: "
                    "take the parts you need (dict(h) fetches every part) (R-460)")


class FlagCost(Mapping):
    """D["flag_cost"]: the match ids in the file's order, each a MatchRecord handle (no part read until asked for)."""
    __reduce_ex__ = __reduce__ = __deepcopy__ = __copy__ = _no

    def __init__(self, store, rows):
        self._h = {}
        for rid, s, e, parts in rows:
            self._h[rid] = MatchRecord(store, rid, parts) if parts is not None else store.parse(s, e, f"flag_cost[{rid}]")

    def __getitem__(self, rid): return self._h[rid]
    def __iter__(self): return iter(self._h)
    def __len__(self): return len(self._h)
    def __contains__(self, rid): return rid in self._h
    def __repr__(self): return f"<plays_store.FlagCost of {len(self._h)} matches>"


class MatchRecord(Mapping):
    """flag_cost[rid]: its parts' names in written order; a part is read from the plays file when asked for, kept under the budget."""
    __slots__ = ("_store", "_rid", "_parts")
    __reduce_ex__ = __reduce__ = __deepcopy__ = __copy__ = _no

    def __init__(self, store, rid, parts):
        self._store, self._rid, self._parts = store, rid, {k: (s, e) for k, s, e in parts}

    def __getitem__(self, k):
        s, e = self._parts[k]
        return self._store.get(("fc", self._rid, k), s, e, f"flag_cost[{self._rid}][{k!r}]")

    def __iter__(self): return iter(self._parts)
    def __len__(self): return len(self._parts)
    def __contains__(self, k): return k in self._parts
    def __repr__(self): return f"<plays_store.MatchRecord {self._rid}: {', '.join(self._parts)}>"


class Records(Sequence):
    """D["records"]: the moment records in the file's order, each a MomentRecord handle."""
    __reduce_ex__ = __reduce__ = __deepcopy__ = __copy__ = _no

    def __init__(self, store, rec):
        keys = [tuple(k) for k in rec["keys"]]
        self._h = [MomentRecord(store, i, row[0], keys[row[3]], row[4]) if row[3] is not None else store.parse(row[1], row[2], f"records[{i}]")
                   for i, row in enumerate(rec["rows"])]

    def __getitem__(self, i): return self._h[i]
    def __len__(self): return len(self._h)
    def __iter__(self): return iter(self._h)
    def __repr__(self): return f"<plays_store.Records of {len(self._h)} moment records>"


class MomentRecord(Mapping):
    """One moment record: its fields' names in written order, each read when asked for."""
    __slots__ = ("_store", "_i", "_rid", "_keys", "_spans")
    __reduce_ex__ = __reduce__ = __deepcopy__ = __copy__ = _no

    def __init__(self, store, i, rid, keys, spans):
        self._store, self._i, self._rid, self._keys, self._spans = store, i, rid, keys, spans

    def _span(self, k):
        try: j = self._keys.index(k)
        except ValueError: raise KeyError(k) from None
        return self._spans[2 * j], self._spans[2 * j + 1]

    def __getitem__(self, k):
        if k == "rid" and "rid" in self._keys: return self._rid    # read by the writer already (common.counted filters on it)
        s, e = self._span(k)
        return self._store.get(("rec", self._i, k), s, e, f"records[{self._i}][{k!r}]")

    def read(self, k):
        """A field read for the caller alone, past the cache (fields())."""
        if k == "rid" and "rid" in self._keys: return self._rid
        s, e = self._span(k)
        return self._store.parse(s, e, f"records[{self._i}][{k!r}]")

    def __iter__(self): return iter(self._keys)
    def __len__(self): return len(self._keys)
    def __contains__(self, k): return k in self._keys
    def __repr__(self): return f"<plays_store.MomentRecord {self._i} of {self._rid}>"


def fields(records, names):
    """The named fields of every moment record, a tuple a record, in order, one record held at a time. Takes D["records"] from the store, a list of
    its handles (after common.counted) or a plain list of dicts (a plain load), so a caller's line is the same either way."""
    for r in records:
        if isinstance(r, MomentRecord): yield tuple(r.read(n) for n in names)
        else: yield tuple(r[n] for n in names)


def load(path):
    """The plays file: through its store if one sits beside it (and GVG_STORE is not off), else a plain json.load, as before."""
    mode = os.environ.get("GVG_STORE", "")
    sp = path + ".store"
    if mode != "off" and not path.endswith(".gz") and os.path.exists(sp):
        D = _Store(path, sp).load()
        _say(f"{path} read through its store (budget {os.environ.get('GVG_STORE_BUDGET', '512')} MB{', check on' if _CHECK else ''})")
        return D
    if mode == "require": raise SystemExit(f"plays_store: no store beside {path} and GVG_STORE=require: write it (plays_store.py write) (R-460)")
    _say(f"{path} loaded whole" + (" (GVG_STORE=off)" if mode == "off" else " (no store beside it)"))
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as fh: return json.load(fh)


# ---- the check: the store put back together against a plain load

def _whole(v):
    if isinstance(v, (FlagCost, MatchRecord, MomentRecord)): return {k: _whole(x) for k, x in v.items()}
    if isinstance(v, Records): return [_whole(x) for x in v]
    return v


def check(path):
    idx = json.load(open(path + ".store"))
    with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
        if hashlib.blake2b(mm, digest_size=20).hexdigest() != idx["plays"]["blake2b"]: raise SystemExit(f"plays_store check: {path}'s digest differs from its store's (R-460)")
    os.environ["GVG_STORE"] = "off"; plain = load(path)
    os.environ["GVG_STORE"] = ""; D = load(path)
    if list(D) != list(plain): raise SystemExit(f"plays_store check: top keys differ: {list(D)} against {list(plain)}")
    bad = 0
    for k in plain:
        a, b = _whole(D[k]), plain[k]
        if k in ("flag_cost", "records"):
            for i, (x, y) in enumerate(zip(a.items() if k == "flag_cost" else enumerate(a), b.items() if k == "flag_cost" else enumerate(b))):
                if json.dumps(x) != json.dumps(y): bad += 1; _say(f"differs: {k} item {i} ({str(x[0])[:12]})")
            if len(a) != len(b): bad += 1; _say(f"differs: {k} has {len(a)} items against {len(b)}")
        elif json.dumps(a) != json.dumps(b): bad += 1; _say(f"differs: {k}")
    n = len(plain.get("flag_cost", ())); m = len(plain.get("records", ()))
    if bad: raise SystemExit(f"plays_store check: FAILED, {bad} differences (R-460)")
    print(f"plays_store check: the store put back together equals a plain load, in the same order: {n} match records, {m} moment records, top {list(plain)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "write": write(a[1], a[a.index("--out") + 1] if "--out" in a else None)
    elif len(a) == 2 and a[0] == "check": check(a[1])
    elif len(a) == 2 and a[0] == "info":
        idx = json.load(open(a[1] + ".store"))
        print(json.dumps({"plays": idx["plays"], "written": idx["written"], "top": idx["top"], "matches": len(idx.get("flag_cost", [])),
                          "moment records": len(idx.get("records", {}).get("rows", []))}, indent=1))
    else: raise SystemExit(__doc__)
