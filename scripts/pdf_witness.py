#!/usr/bin/env python3
"""Index and split a pinned historical PDF into complete, uncropped chapter pages.
PDF bytes and generated excerpts stay local until redistribution rights are reviewed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import pymupdf

BOOKS = dict(zip(
    "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev".split(),
    "Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|Song of Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation".split("|")
))
COUNTS = [50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]
EXPECTED = [f"{b}.{i}" for b,n in zip(BOOKS,COUNTS) for i in range(1,n+1)]
assert len(EXPECTED)==1189
URL = "https://dir.sermon-online.com/english/MatthewHenry/Matthew_Henrys_Concise_Commentary_On_The_Bible.pdf"
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(s):
    return re.sub(r"[^a-z0-9]","",s.lower())
NAME = {norm(v):k for k,v in BOOKS.items()}
NAME.update({"psalm":"Ps","songofsongs":"Song","canticles":"Song","revelationofjohn":"Rev","actsoftheapostles":"Acts"})
REF = re.compile(r"^([1-3]?\s*[A-Za-z][A-Za-z .]+?)\s+(\d+):\s*(\d+)$")
HEADING = re.compile(r"^(?:CHAPTER|PSALM)\s+(\d+)\.?$",re.I)
BOOK_TITLE = re.compile(r"^(?:AN EXPOSITION|THE (?:FIRST|SECOND|THIRD|FOURTH|FIFTH|BOOK|GOSPEL|EPISTLE|ACTS|REVELATION|PROPHECY|SONG|PROVERBS|PSALMS))\b")
def lines(doc):
    out=[]
    for p in doc:
        for i,s in enumerate(p.get_text("text",sort=True).splitlines()):
            s=" ".join(s.split())
            if s:
                out.append((p.number+1,i+1,s))
    return out
def make_index(pdf,output):
    dispositions = json.loads((Path(__file__).resolve().parents[1] / "witnesses/pdf/ANCHOR_DISPOSITIONS.json").read_text())
    if dispositions["source_sha256"] != sha(pdf):
        raise ValueError("Unreviewed PDF revision")
    overrides = {(x["page"], x["label"]): x["chapter"] for x in dispositions["reference_labels"]}
    used = set()
    with pymupdf.open(pdf) as doc:
        if len(doc)!=1736:
            raise ValueError(f"Unexpected PDF page count: {len(doc)}")
        rows=lines(doc)
        anchors={}
        observed=[]
        unknown=set()
        for i,(page,line,t) in enumerate(rows):
            if (page,t) in overrides:
                if (page,t) in used:
                    raise ValueError("Nonunique reviewed label")
                used.add((page,t))
                key=overrides[(page,t)]
            else:
                m=REF.fullmatch(t)
                if not m:
                    continue
                b=NAME.get(norm(m[1]))
                if not b:
                    unknown.add(m[1])
                    continue
                key=f"{b}.{int(m[2])}"
            if key not in EXPECTED:
                continue
            if key not in anchors:
                observed.append(key)
            anchors.setdefault(key,[]).append(i)
        if used != set(overrides):
            raise ValueError("Reviewed PDF labels missing")
        missing=[x for x in EXPECTED if x not in anchors]
        print(json.dumps({"chapters_with_anchors":len(anchors),"missing":missing,"unmapped_reference_book_labels":sorted(unknown),"canonical_order":observed==EXPECTED}))
        if missing or observed!=EXPECTED:
            raise ValueError("Reference anchor inventory/order requires review")
        starts=[]
        for i,key in enumerate(EXPECTED):
            first=anchors[key][0]
            prev=anchors[EXPECTED[i-1]][-1]+1 if i else 0
            if prev>first:
                raise ValueError(f"Overlapping reference anchors: {key}")
            book,chapter=key.split(".")
            heads=[j for j in range(prev,first) if (m:=HEADING.fullmatch(rows[j][2])) and int(m[1])==int(chapter)]
            if chapter=="1":
                # First chapter includes the book introduction; look for actual
                # all-capital title lines after the previous chapter's last anchor.
                titles=[j for j in range(prev,first) if BOOK_TITLE.match(rows[j][2]) and rows[j][2].isupper() and rows[j][0]>=11]
                if titles:
                    start=titles[0]
                    basis="book_title_before_first_reference"
                elif len(heads)==1:
                    start=heads[0]
                    basis="chapter_heading_only_book_intro_needs_review"
                else:
                    raise ValueError(f"Missing unique book/chapter heading: {key}")
            elif len(heads)==1:
                start=heads[0]
                basis="unique_chapter_heading_before_first_reference"
            else:
                raise ValueError(f"Missing or ambiguous chapter heading {key}: {len(heads)}")
            starts.append((start,basis))
        rec=[]
        for i,(key,(start,basis)) in enumerate(zip(EXPECTED,starts)):
            end=starts[i+1][0]-1 if i+1<len(starts) else len(rows)-1
            if not start<=anchors[key][0]<=anchors[key][-1]<=end:
                raise ValueError(f"Incorrect interval {key}")
            rec.append({"chapter":key,"first_page":rows[start][0],"last_page":rows[end][0],
                        "start_line":rows[start][1],"first_reference_page":rows[anchors[key][0]][0],
                        "last_reference_page":rows[anchors[key][-1]][0],"boundary_basis":basis})
        if any(a["last_page"] not in (b["first_page"],b["first_page"]-1) for a,b in zip(rec,rec[1:])):
            raise ValueError("Chapter page intervals have a gap")
        if any(r["boundary_basis"].endswith("needs_review") for r in rec):
            raise ValueError("Book introduction boundary needs manual review")
        result={"schema":1,"source_url":URL,"source_sha256":sha(pdf),"source_page_count":len(doc),
                "page_numbering":"1-based PDF page index","status":"automatic_boundary_index_not_print_edition_certification",
                "redistribution_rights":"not_yet_confirmed","chapters":rec}
        Path(output).parent.mkdir(parents=True,exist_ok=True)
        Path(output).write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({"indexed":len(rec),"shared_boundaries":sum(a["last_page"]==b["first_page"] for a,b in zip(rec,rec[1:])),"source_sha256":result["source_sha256"]}))
def page_digest(p):
    pix=p.get_pixmap(matrix=pymupdf.Matrix(1,1),alpha=False)
    return (p.rect.width,p.rect.height,p.rotation,pix.width,pix.height,hashlib.sha256(pix.samples).hexdigest(),
            hashlib.sha256(p.get_text().encode()).hexdigest())
def split(pdf,index,out,receipt):
    data=json.loads(Path(index).read_text())
    if data["source_sha256"]!=sha(pdf) or [r["chapter"] for r in data["chapters"]]!=EXPECTED:
        raise ValueError("Wrong pinned PDF or chapter inventory")
    out=Path(out)
    out.mkdir(parents=True,exist_ok=False)
    source_cache={}
    count=0
    with pymupdf.open(pdf) as src:
        if len(src)!=data["source_page_count"]:
            raise ValueError("Page count mismatch")
        for r in data["chapters"]:
            a,b=r["first_page"]-1,r["last_page"]-1
            if not 0<=a<=b<len(src):
                raise ValueError("Invalid source page interval")
            p=out/(r["chapter"]+".pdf")
            with pymupdf.open() as dst:
                dst.insert_pdf(src,from_page=a,to_page=b)
                dst.save(p,garbage=0,deflate=False)
            with pymupdf.open(p) as dst:
                if len(dst)!=b-a+1:
                    raise ValueError(f"Incorrect excerpt page count: {p}")
                for i,j in enumerate(range(a,b+1)):
                    if j not in source_cache:
                        source_cache[j]=page_digest(src[j])
                    if page_digest(dst[i])!=source_cache[j]:
                        raise ValueError(f"Rendered/text page mismatch: {p}/{i+1}")
                    count+=1
    result={"source_sha256":data["source_sha256"],"chapters":1189,"excerpt_pages_verified":count,
            "unique_source_pages_verified":len(source_cache),"render_dpi":72,
            "page_render_and_text_equal":True,"pdf_bytes_published":False}
    Path(receipt).write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("index");a.add_argument("pdf");a.add_argument("output")
    b=sub.add_parser("split");b.add_argument("pdf");b.add_argument("index");b.add_argument("output");b.add_argument("receipt")
    args=p.parse_args()
    if args.cmd=="index":make_index(args.pdf,args.output)
    else:split(args.pdf,args.index,args.output,args.receipt)
