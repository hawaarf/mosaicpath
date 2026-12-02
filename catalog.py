"""Read the public MosaicPath research and produce its structured catalogs."""

import csv
import json
import re
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
UPDATED = "2 Desember 2026"

SECTION = re.compile(r"^#{1,3} (.+)", re.M)
REFERENCE = re.compile(r"^\[(S\d{2})\]: (https://\S+)$", re.M)
SOURCE_ID = re.compile(r"\[(S\d{2})\]")


@lru_cache
def research():
    return (DATA / "research.md").read_text(encoding="utf-8")


@lru_cache
def sources():
    with (DATA / "sources.tsv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file, delimiter="\t"))
    result = {}
    for source_id, title, url in rows:
        parsed = urlsplit(url)
        if source_id in result or parsed.scheme != "https" or not parsed.hostname or parsed.username:
            raise ValueError(f"Sumber tidak valid: {source_id}")
        result[source_id] = {"title": title, "url": url}
    return result


@lru_cache
def records(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def section(prefix, *, descendants=True):
    headings = list(SECTION.finditer(research()))
    for i, heading in enumerate(headings):
        if not heading[1].startswith(prefix):
            continue
        end = len(research())
        level = heading[0].split(" ", 1)[0].count("#")
        for following in headings[i + 1 :]:
            if not descendants or following[0].split(" ", 1)[0].count("#") <= level:
                end = following.start()
                break
        body = REFERENCE.sub("", research()[heading.end() : end]).strip()
        return heading[1], body
    raise KeyError(prefix)


def markdown(body):
    ids = set(SOURCE_ID.findall(body))
    definitions = "\n".join(f"[{sid}]: {item['url']}" for sid, item in sources().items() if sid in ids)
    return f"{body}\n\n{definitions}"


def table(prefix):
    _, body = section(prefix, descendants=False)
    return [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in body.splitlines()
        if line.startswith("|")
    ][2:]


def references(body):
    return list(dict.fromkeys(SOURCE_ID.findall(body)))


def build_catalogs():
    mapping = {
        "MI": (
            "3.3", "3.4",
            ["Media & PR", "Korporasi", "Riset & konsultasi", "FMCG & retail", "Fintech & bank", "Sektor publik"],
            ["Verifikasi sumber", "Riset", "Analisis dan penulisan brief"],
        ),
        "OTT": (
            "4.5", "4.6",
            ["Streaming & entertainment", "Teknologi", "Fintech & bank", "E-commerce", "SaaS", "Telco"],
            ["Metrik produk", "Analisis audiens", "Kolaborasi lintas fungsi"],
        ),
    }
    evidence_departments = {
        "MI": [
            1, 1, 2, 3, 3, 3, 6,
        ],
        "OTT": [
            0, 2, 4, 0, 0, 0, 0, 1, 1,
        ],
    }
    roles = []
    for stream, (family_section, evidence_section, industries, skills) in mapping.items():
        families = table(family_section)
        for department, titles, output in families:
            for title in titles.split(", "):
                roles.append({
                    "title": title, "stream": stream, "department": department,
                    "industries": industries, "description": output,
                    "skills": skills, "outputs": [output],
                    "skill_gaps": ["Cek kebutuhan bidang dan level pada deskripsi pekerjaan."],
                    "proximity": "Pemetaan awal", "evidence_type": "Pemetaan kompetensi (ilustratif)",
                    "evidence_source_ids": [], "research_section": family_section, "last_checked": UPDATED,
                })
        for (title, claim, note), department_index in zip(table(evidence_section), evidence_departments[stream], strict=True):
            department, _, output = families[department_index]
            roles.append({
                "title": title, "stream": stream, "department": department,
                "industries": industries, "description": claim,
                "skills": skills, "outputs": [output],
                "skill_gaps": ([note] if stream == "MI" else ["Periksa pengalaman dan skill yang disyaratkan."]),
                "proximity": "Cek persyaratan", "evidence_type": "Contoh posting terdokumentasi",
                "evidence_source_ids": references(claim + note),
                "research_section": evidence_section, "last_checked": UPDATED,
            })

    transitions = [
        {"from_role": stream, "to_role": title, "proximity": proximity, "transfer": transfer,
         "skill_gaps": [gaps], "research_section": chapter}
        for stream, chapter in (("MI", "5.1"), ("OTT", "5.2"))
        for title, proximity, transfer, gaps in table(chapter)
    ]
    for transition in transitions:
        stream = transition["from_role"]
        roles.append({
            "title": transition["to_role"], "stream": stream, "department": "Transisi karier",
            "industries": mapping[stream][2], "description": transition["transfer"],
            "skills": [transition["transfer"]], "outputs": [], "skill_gaps": transition["skill_gaps"],
            "proximity": transition["proximity"], "evidence_type": "Pemetaan kompetensi (ilustratif)",
            "evidence_source_ids": [], "research_section": transition["research_section"], "last_checked": UPDATED,
        })
    for number, role in enumerate(roles, start=1):
        role["role_id"] = f"role-{number:03}"

    case_notes = [
        ("Kebutuhan memahami percakapan konsumen dan posisi kompetitif.", "Tim digital marketing memakai Meltwater untuk memonitor percakapan.", "Vendor melaporkan alur analisis lebih efisien dan pandangan sentimen lebih jelas.", "Studi pelanggan vendor.", "Buat brief brand dan peta keluhan."),
        ("Deteksi isu reputasi sejak dini.", "Deskripsi pekerjaan mencakup pemantauan media, sentimen dan isu industri.", None, "Bukti dari deskripsi kerja.", "Buat alert dan matriks prioritas isu."),
        ("Menilai sinyal adverse media dalam payment screening.", "Deskripsi kerja mencakup alert media, sanksi dan PEP.", None, "Bukti dari deskripsi kerja.", "Buat evidence log dan alasan eskalasi."),
        ("Membangun alasan bagi penonton untuk kembali.", "Laporan MPA menyoroti olahraga dan konten lokal.", "MPA melaporkan 5 juta pelanggan berbayar dan lebih dari 20% engagement premium VOD Indonesia pada Q2 2025.", "Riset pasar eksternal.", "Bandingkan katalog dan paket publik."),
        ("Menilai perubahan fitur sebelum peluncuran.", "Netflix mendokumentasikan penggunaan kontrol dan treatment pada eksperimen.", None, "Publikasi metode eksperimen.", "Susun hipotesis, metrik dan guardrail."),
        ("Membaca performa judul dari data terbuka.", "Netflix menerbitkan laporan engagement.", "Netflix melaporkan lebih dari 97 miliar jam ditonton pada H1 2026.", "Jam menonton berasal dari laporan perusahaan.", "Bandingkan genre dan wilayah dengan metadata yang sah."),
        ("Memperluas model bisnis paket beriklan.", "Netflix mengumumkan rencana ekspansi pada 2027.", None, "Pengumuman rencana.", "Petakan pricing, pengukuran dan inventory."),
    ]
    cases = []
    for index, (case_id, notes) in enumerate(zip("ABCDEFG", case_notes, strict=True)):
        title, body = section(f"Kasus {case_id} ")
        problem, action, result, limitations, portfolio = notes
        cases.append({
            "case_id": case_id, "stream": "MI" if index < 3 else "OTT", "title": title,
            "company": title.partition(" — ")[2].partition(":")[0],
            "problem": problem, "documented_action": action, "reported_result": result,
            "limitations": limitations, "source_ids": references(body),
            "portfolio_application": portfolio,
        })
    return {"roles": roles, "cases": cases, "transitions": transitions}


if __name__ == "__main__":
    for name, data in build_catalogs().items():
        (DATA / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
