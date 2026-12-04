#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CLI tool to filter and retrieve records from the Rice CAS Tier-1 Developmental Omics Atlas."""

import argparse
import json
from pathlib import Path
import sys

def find_default_json() -> Path:
    candidates = [
        Path(__file__).resolve().parent.parent / "references" / "rice_cas1_dev_omics_atlas.json",
        Path(__file__).resolve().parent / "rice_cas1_dev_omics_atlas.json",
        Path("/home/antigravity/rice_cas1_dev_omics_atlas/rice_cas1_dev_omics_atlas.json"),
    ]
    for p in candidates:
        if p.exists():
            return p
    raise FileNotFoundError("Cannot locate rice_cas1_dev_omics_atlas.json; pass --db <path>.")

def main() -> None:
    parser = argparse.ArgumentParser(description="Query Rice CAS Tier-1 Developmental & Reproductive Omics Atlas")
    parser.add_argument("--db", type=Path, default=None, help="Path to rice_cas1_dev_omics_atlas.json")
    parser.add_argument("--id", type=str, default=None, help="Exact or prefix ID (e.g. RICE-CAS1-01)")
    parser.add_argument("--organ", type=str, default=None, help="Filter by organ tag substring (e.g. endosperm, root, zygote, panicle, anther, leaf)")
    parser.add_argument("--modality", type=str, default=None, help="Filter by sequencing modality substring (e.g. Stereo-seq, snRNA, ATAC, BS-seq, Ribo-seq)")
    parser.add_argument("--cultivar", type=str, default=None, help="Filter by cultivar substring (e.g. ZH11, Nipponbare, 93-11, MH63)")
    parser.add_argument("--module", type=str, default=None, help="Filter by module code/name substring (e.g. M1, M4, M5)")
    parser.add_argument("--keyword", type=str, default=None, help="Full-text keyword search across title, stages, summary, authors")
    parser.add_argument("--cas1-only", action="store_true", help="Exclude the 8 supplementary memo entries and return strictly 2025 CAS Tier-1 entries")
    parser.add_argument("--core-only", action="store_true", help="Only return core WT developmental atlas entries (exclude auxiliary-only)")
    parser.add_argument("--format", choices=["markdown", "json", "tsv"], default="markdown", help="Output format")
    args = parser.parse_args()

    db_path = args.db or find_default_json()
    payload = json.loads(db_path.read_text(encoding="utf-8"))
    records = payload["records"]

    out = []
    for r in records:
        if args.cas1_only and not r["is_cas_tier1_2025"]:
            continue
        if args.core_only and not r["role_tag"].startswith("核心"):
            continue
        if args.id and args.id.lower() not in r["id"].lower():
            continue
        if args.organ and not any(args.organ.lower() in t.lower() for t in r["organ_tags"]) and args.organ.lower() not in r["dev_stages"].lower():
            continue
        if args.modality and not any(args.modality.lower() in m.lower() for m in r["modalities"]):
            continue
        if args.cultivar and args.cultivar.lower() not in r["cultivar"].lower():
            continue
        if args.module and args.module.lower() not in (r["module_code"] + " " + r["module_name"]).lower():
            continue
        if args.keyword:
            blob = json.dumps(r, ensure_ascii=False).lower()
            if args.keyword.lower() not in blob:
                continue
        out.append(r)

    if args.format == "json":
        print(json.dumps({"matched": len(out), "records": out}, ensure_ascii=False, indent=2))
    elif args.format == "tsv":
        print("id\tyear\tjournal\trole_tag\tcultivar\tmodalities\tdev_stages\ttitle\tdoi_or_pmid")
        for r in out:
            ident = r["doi"] or f"PMID:{r['pmid']}"
            print(f"{r['id']}\t{r['year']}\t{r['journal']}\t{r['role_tag']}\t{r['cultivar']}\t{'; '.join(r['modalities'])}\t{r['dev_stages']}\t{r['title']}\t{ident}")
    else:
        print(f"Matched {len(out)} / {len(records)} records:\n")
        for r in out:
            ident = f"DOI: {r['doi']}" if r["doi"] else f"PMID: {r['pmid']}"
            print(f"- **{r['id']}** [{r['role_tag']} | {r['cas_status']}] {r['authors']} ({r['year']}) *{r['journal']}* ({ident})")
            print(f"  - 标题: {r['title']}")
            print(f"  - 材料与时期: {r['cultivar']} | {r['dev_stages']}")
            print(f"  - 测序数据: {', '.join(r['modalities'])} ({r['scale_resolution']})")
            print(f"  - 详情: {r['data_summary']}")
            if r["known_portals_accessions"]:
                print(f"  - 入口/编号: {r['known_portals_accessions']}")

if __name__ == "__main__":
    main()
