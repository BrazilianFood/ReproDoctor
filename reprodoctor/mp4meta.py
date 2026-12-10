"""Leitura de metadados MP4/M4A/M4B: capítulos (Nero 'chpl' e trilha de
capítulos QuickTime), título, artista, álbum e capa. Sem dependências externas."""

import struct

_FULL_BOX_META = b"meta"


def _iter_boxes(buf, start=0, end=None):
    end = len(buf) if end is None else end
    pos = start
    while pos + 8 <= end:
        size, typ = struct.unpack(">I4s", buf[pos:pos + 8])
        hdr = 8
        if size == 1:
            if pos + 16 > end:
                break
            size = struct.unpack(">Q", buf[pos + 8:pos + 16])[0]
            hdr = 16
        elif size == 0:
            size = end - pos
        if size < hdr or pos + size > end:
            break
        yield typ, pos + hdr, pos + size
        pos += size


def _child(buf, start, end, typ):
    for t, s, e in _iter_boxes(buf, start, end):
        if t == typ:
            if t == _FULL_BOX_META:
                s += 4  # 'meta' é full box (versão + flags)
            return s, e
    return None


def _path(buf, start, end, *types):
    for typ in types:
        r = _child(buf, start, end, typ)
        if r is None:
            return None
        start, end = r
    return start, end


def read_moov(path, limit=256 * 1024 * 1024):
    """Retorna o conteúdo do átomo 'moov' (ou None)."""
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            fsize = f.tell()
            pos = 0
            while pos + 8 <= fsize:
                f.seek(pos)
                hdr = f.read(16)
                if len(hdr) < 8:
                    break
                size, typ = struct.unpack(">I4s", hdr[:8])
                h = 8
                if size == 1:
                    size = struct.unpack(">Q", hdr[8:16])[0]
                    h = 16
                elif size == 0:
                    size = fsize - pos
                if size < h:
                    break
                if typ == b"moov":
                    if size > limit:
                        return None
                    f.seek(pos + h)
                    return f.read(size - h)
                pos += size
    except OSError:
        return None
    return None


def _parse_chpl(buf, s, e):
    d = buf[s:e]
    if len(d) < 5:
        return []
    version = d[0]
    p = 4 + (4 if version else 0)
    if p >= len(d):
        return []
    n = d[p]
    p += 1
    out = []
    for _ in range(n):
        if p + 9 > len(d):
            break
        start = struct.unpack(">Q", d[p:p + 8])[0]
        ln = d[p + 8]
        p += 9
        title = d[p:p + ln].decode("utf-8", "replace")
        p += ln
        out.append((int(start / 10000), title))
    return out


def _u32(buf, off):
    return struct.unpack(">I", buf[off:off + 4])[0]


def _parse_qt_chapters(buf, path):
    traks = [(s, e) for t, s, e in _iter_boxes(buf) if t == b"trak"]
    by_id = {}
    chap_ids = []
    for s, e in traks:
        tk = _child(buf, s, e, b"tkhd")
        if not tk:
            continue
        ver = buf[tk[0]]
        tid = _u32(buf, tk[0] + (20 if ver == 1 else 12))
        by_id[tid] = (s, e)
        ch = _path(buf, s, e, b"tref", b"chap")
        if ch:
            for o in range(ch[0], ch[1] - 3, 4):
                chap_ids.append(_u32(buf, o))
    for cid in chap_ids:
        if cid not in by_id:
            continue
        s, e = by_id[cid]
        mdhd = _path(buf, s, e, b"mdia", b"mdhd")
        stbl = _path(buf, s, e, b"mdia", b"minf", b"stbl")
        if not mdhd or not stbl:
            continue
        ver = buf[mdhd[0]]
        timescale = _u32(buf, mdhd[0] + (20 if ver == 1 else 12)) or 1000
        stts = _child(buf, stbl[0], stbl[1], b"stts")
        stsz = _child(buf, stbl[0], stbl[1], b"stsz")
        stsc = _child(buf, stbl[0], stbl[1], b"stsc")
        stco = _child(buf, stbl[0], stbl[1], b"stco")
        co64 = _child(buf, stbl[0], stbl[1], b"co64")
        if not (stts and stsz and stsc and (stco or co64)):
            continue
        # durações
        durs = []
        n = _u32(buf, stts[0] + 4)
        for i in range(n):
            o = stts[0] + 8 + i * 8
            cnt, delta = _u32(buf, o), _u32(buf, o + 4)
            durs.extend([delta] * cnt)
        # tamanhos
        fixed = _u32(buf, stsz[0] + 4)
        count = _u32(buf, stsz[0] + 8)
        sizes = [fixed] * count if fixed else [_u32(buf, stsz[0] + 12 + i * 4) for i in range(count)]
        # offsets de chunks
        if stco:
            nc = _u32(buf, stco[0] + 4)
            chunks = [_u32(buf, stco[0] + 8 + i * 4) for i in range(nc)]
        else:
            nc = _u32(buf, co64[0] + 4)
            chunks = [struct.unpack(">Q", buf[co64[0] + 8 + i * 8:co64[0] + 16 + i * 8])[0] for i in range(nc)]
        ns = _u32(buf, stsc[0] + 4)
        sc = [(_u32(buf, stsc[0] + 8 + i * 12), _u32(buf, stsc[0] + 12 + i * 12)) for i in range(ns)]
        offsets = []
        si = 0
        for ci, coff in enumerate(chunks, start=1):
            per = 1
            for first, spc in sc:
                if first <= ci:
                    per = spc
                else:
                    break
            o = coff
            for _ in range(per):
                if si >= len(sizes):
                    break
                offsets.append(o)
                o += sizes[si]
                si += 1
        out = []
        t = 0
        try:
            with open(path, "rb") as f:
                for i, off in enumerate(offsets):
                    f.seek(off)
                    raw = f.read(min(sizes[i], 4096))
                    title = ""
                    if len(raw) >= 2:
                        ln = struct.unpack(">H", raw[:2])[0]
                        txt = raw[2:2 + ln]
                        if txt[:2] in (b"\xfe\xff", b"\xff\xfe"):
                            title = txt.decode("utf-16", "replace")
                        else:
                            title = txt.decode("utf-8", "replace")
                    out.append((int(t * 1000 / timescale), title.strip()))
                    t += durs[i] if i < len(durs) else 0
        except OSError:
            return []
        if out:
            return out
    return []


def read_mp4_info(path):
    """Retorna dict com 'chapters' [(ms, título)], 'title', 'artist', 'album', 'cover' (bytes)."""
    info = {"chapters": [], "title": None, "artist": None, "album": None, "cover": None}
    buf = read_moov(path)
    if not buf:
        return info
    try:
        chapters = _parse_qt_chapters(buf, path)
        if not chapters:
            for t, us, ue in _iter_boxes(buf):
                chpl = _child(buf, us, ue, b"chpl") if t == b"udta" else None
                if chpl:
                    chapters = _parse_chpl(buf, *chpl)
                    break
        chapters = sorted(chapters, key=lambda c: c[0])
        info["chapters"] = [(ms, t or f"Capítulo {i + 1}") for i, (ms, t) in enumerate(chapters)]
    except Exception:
        pass
    try:
        ilst = _path(buf, 0, len(buf), b"udta", b"meta", b"ilst") or _path(buf, 0, len(buf), b"meta", b"ilst")
        if ilst:
            keys = {b"\xa9nam": "title", b"\xa9ART": "artist", b"aART": "artist", b"\xa9alb": "album", b"covr": "cover"}
            for typ, s, e in _iter_boxes(buf, *ilst):
                key = keys.get(typ)
                if not key or info[key]:
                    continue
                data = _child(buf, s, e, b"data")
                if not data:
                    continue
                payload = buf[data[0] + 8:data[1]]
                info[key] = payload if key == "cover" else payload.decode("utf-8", "replace")
    except Exception:
        pass
    return info
