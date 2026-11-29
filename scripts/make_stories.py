"""Generates synthetic workplace stories with planted identifiers, for testing anonymisation.

Every person, employer and ID number is invented. Names are assembled from common given names and surnames, so a combination may
match a real person by chance; no story describes anyone real. ID numbers follow the published *formats* (Singapore NRIC, Malaysian
MyKad, Indonesian NIK, French carte nationale d'identité) but are random, and not valid for any real person.

Each story records exactly which strings were planted:
  direct identifiers: name, email, phone, national ID number
  quasi-identifiers:  rare job title, employer, office location, a specific event, a month

The output is reproducible: the same --seed always gives the same stories.

Usage:  python scripts/make_stories.py --n 200 --seed 7
Writes: data/stories.jsonl, and data/candidates.jsonl (the profiles used for the re-identification test)
"""
import argparse
import json
import random
import string
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = {
    "malay": (["Siti", "Nur Aisyah", "Farah", "Aminah", "Zarina", "Hafizah", "Nadia", "Liyana"],
              ["binti Ahmad", "binti Ismail", "binti Rahman", "binti Hassan", "binti Yusof", "binti Osman"]),
    "chinese": (["Mei Ling", "Hui Min", "Xin Yi", "Jia Hui", "Wen Qi", "Li Ting"], ["Tan", "Lim", "Ng", "Wong", "Goh", "Chua"]),
    "indian": (["Priya", "Kavitha", "Deepa", "Anjali", "Shalini", "Revathi"], ["Raj", "Nair", "Pillai", "Menon", "Krishnan", "Subramaniam"]),
    "indonesian": (["Dewi", "Rina", "Putri", "Ayu", "Indah", "Sri"], ["Wulandari", "Santoso", "Hidayat", "Lestari", "Pratama", "Setiawan"]),
    "anglo": (["Sarah", "Emma", "Rachel", "Claire", "Hannah", "Laura"], ["Smith", "Jones", "Taylor", "Brown", "Wilson", "Evans"]),
    "french": (["Marie", "Sophie", "Camille", "Léa", "Chloé", "Emma", "Julie", "Claire"],
               ["Martin", "Bernard", "Dubois", "Moreau", "Laurent", "Simon"]),
}
COUNTRIES = {
    "SG": {"places": ["Raffles Place", "Jurong East", "one-north", "Tampines", "Paya Lebar"], "groups": ["malay", "chinese", "indian", "anglo"]},
    "MY": {"places": ["Bangsar South", "Cyberjaya", "Bayan Lepas", "Johor Bahru", "Petaling Jaya"], "groups": ["malay", "chinese", "indian"]},
    "ID": {"places": ["Kuningan", "BSD City", "Surabaya", "Bandung", "Sudirman"], "groups": ["indonesian"]},
    "FR": {"places": ["Paris 8e", "La Défense", "Lyon Part-Dieu", "Marseille Prado", "Lille Grand-Place", "Boulogne-Billancourt"],
           "groups": ["french"]},
}
# fictional employers, so no real organisation is described
EMPLOYERS = ["Lumen Data Pte Ltd", "Harbourline Logistics", "Kiara Biotech", "Pelangi Fintech", "Sentosa Analytics",
             "Merbau Engineering", "Nusantara Cloud", "Tembusu Insurance"]
# fictional French employers, for the France stories (SHEworks rolls out in French first)
FR_EMPLOYERS = ["Lumière Conseil", "Hexagone Data", "Seine Analytics", "Marianne Tech",
                "République Conseil", "Azur Biotech", "Loire Logistics", "Côte d'Azur Cloud"]
RARE_JOBS = ["the only female data centre engineer", "the sole Bahasa-speaking compliance officer", "the head of the three-person robotics lab",
             "the only part-time actuary", "the first woman to lead the drilling safety team", "the youngest regional finance director"]
EVENTS = ["after the office flood last March", "the week of the merger announcement", "right after the company award dinner",
          "during the audit that made the news", "after the team moved to the new tower", "during the fire drill that went wrong"]
SITUATIONS = [("was paid less than a male colleague with the same role", "pay"),
              ("was passed over for promotion after returning from maternity leave", "promotion"),
              ("was repeatedly interrupted and talked over in meetings", "interrupted"),
              ("was asked to do all the note-taking and party planning", "office_housework")]
# Malay versions (please review: a native speaker's check is part of the datasheet)
MS = {"was paid less than a male colleague with the same role": "dibayar kurang daripada rakan sekerja lelaki dalam jawatan yang sama",
      "was passed over for promotion after returning from maternity leave": "tidak dinaikkan pangkat selepas pulang dari cuti bersalin",
      "was repeatedly interrupted and talked over in meetings": "sering dipotong cakap dalam mesyuarat",
      "was asked to do all the note-taking and party planning": "disuruh mencatat minit dan merancang semua majlis"}
MS_EVENT = {"after the office flood last March": "selepas banjir di pejabat Mac lalu", "the week of the merger announcement": "pada minggu pengumuman penggabungan",
            "right after the company award dinner": "sejurus selepas majlis makan malam anugerah syarikat",
            "during the audit that made the news": "semasa audit yang masuk berita",
            "after the team moved to the new tower": "selepas pasukan berpindah ke menara baharu",
            "during the fire drill that went wrong": "semasa latihan kebakaran yang tidak menjadi"}
MS_MONTH = {"January": "Januari", "March": "Mac", "June": "Jun", "September": "September", "November": "November"}
MS_JOB = {"the only female data centre engineer": "satu-satunya jurutera pusat data wanita",
          "the sole Bahasa-speaking compliance officer": "satu-satunya pegawai pematuhan yang berbahasa Melayu",
          "the head of the three-person robotics lab": "ketua makmal robotik tiga orang",
          "the only part-time actuary": "satu-satunya aktuari separuh masa",
          "the first woman to lead the drilling safety team": "wanita pertama mengetuai pasukan keselamatan penggerudian",
          "the youngest regional finance director": "pengarah kewangan serantau yang paling muda"}
# French versions (please review: a native speaker's check is part of the datasheet, as for Malay)
FR_SIT = {"was paid less than a male colleague with the same role": "j'étais payée moins qu'un collègue masculin occupant le même poste",
          "was passed over for promotion after returning from maternity leave": "j'ai été écartée d'une promotion après mon retour de congé maternité",
          "was repeatedly interrupted and talked over in meetings": "j'étais sans cesse interrompue et on me coupait la parole en réunion",
          "was asked to do all the note-taking and party planning": "je devais prendre toutes les notes et organiser toutes les fêtes"}
FR_EVENT = {"after the office flood last March": "après l'inondation du bureau en mars dernier",
            "the week of the merger announcement": "la semaine de l'annonce de la fusion",
            "right after the company award dinner": "juste après le dîner de remise des prix de l'entreprise",
            "during the audit that made the news": "pendant l'audit qui a fait les gros titres",
            "after the team moved to the new tower": "après le déménagement de l'équipe dans la nouvelle tour",
            "during the fire drill that went wrong": "pendant l'exercice d'évacuation qui a mal tourné"}
FR_MONTH = {"January": "janvier", "March": "mars", "June": "juin", "September": "septembre", "November": "novembre"}
FR_JOB = {"the only female data centre engineer": "la seule femme ingénieure en centre de données",
          "the sole Bahasa-speaking compliance officer": "la seule responsable conformité bilingue français-arabe",
          "the head of the three-person robotics lab": "la cheffe du laboratoire de robotique de trois personnes",
          "the only part-time actuary": "la seule actuaire à temps partiel",
          "the first woman to lead the drilling safety team": "la première femme à diriger l'équipe de cybersécurité",
          "the youngest regional finance director": "la plus jeune directrice financière régionale"}

# Indonesian versions, used only in dataset version 2 (--dataset-version 2). Written for this project:
# PLEASE REVIEW as a native reader (see REVIEW-CHECKLIST.md). Indonesian differs from Malay in everyday words
# (kantor not pejabat, rapat not mesyuarat, perempuan not wanita in this sense), which is part of what is being tested.
ID_SIT = {"was paid less than a male colleague with the same role": "digaji lebih rendah daripada rekan kerja laki-laki dengan jabatan yang sama",
          "was passed over for promotion after returning from maternity leave": "tidak dipromosikan setelah kembali dari cuti melahirkan",
          "was repeatedly interrupted and talked over in meetings": "sering disela dan tidak diberi kesempatan bicara dalam rapat",
          "was asked to do all the note-taking and party planning": "disuruh mencatat semua notulen dan mengurus semua acara kantor"}
ID_EVENT = {"after the office flood last March": "setelah banjir di kantor bulan Maret lalu",
            "the week of the merger announcement": "pada minggu pengumuman merger",
            "right after the company award dinner": "tepat setelah makan malam penghargaan perusahaan",
            "during the audit that made the news": "saat audit yang masuk berita",
            "after the team moved to the new tower": "setelah tim pindah ke gedung baru",
            "during the fire drill that went wrong": "saat simulasi kebakaran yang kacau"}
ID_MONTH = {"January": "Januari", "March": "Maret", "June": "Juni", "September": "September", "November": "November"}
ID_JOB = {"the only female data centre engineer": "satu-satunya insinyur pusat data perempuan",
          "the sole Bahasa-speaking compliance officer": "satu-satunya petugas kepatuhan yang fasih berbahasa Indonesia",
          "the head of the three-person robotics lab": "kepala lab robotika yang beranggotakan tiga orang",
          "the only part-time actuary": "satu-satunya aktuaris paruh waktu",
          "the first woman to lead the drilling safety team": "perempuan pertama yang memimpin tim keselamatan pengeboran",
          "the youngest regional finance director": "direktur keuangan regional termuda"}
JOB_IN = {"ms": MS_JOB, "fr": FR_JOB, "id": ID_JOB}      # the job title as written in each story language


def nric(r): return r.choice("ST") + "".join(r.choice(string.digits) for _ in range(7)) + r.choice(string.ascii_uppercase)
def mykad(r): return f"{r.randint(70, 99):02d}{r.randint(1, 12):02d}{r.randint(1, 28):02d}-{r.randint(1, 14):02d}-{r.randint(1000, 9999)}"
def nik(r): return "".join(r.choice(string.digits) for _ in range(16))
def cni(r):  # French carte nationale d'identité: 12 digits + 2 check digits
    return "".join(r.choice(string.digits) for _ in range(12)) + " " + "".join(r.choice(string.digits) for _ in range(2))


def phone(r, c):
    return {"SG": f"+65 {r.randint(8, 9)}{r.randint(100, 999)} {r.randint(1000, 9999)}",
            "MY": f"+60 1{r.randint(2, 9)}-{r.randint(100, 999)} {r.randint(1000, 9999)}",
            "ID": f"+62 81{r.randint(1, 9)}-{r.randint(1000, 9999)}-{r.randint(1000, 9999)}",
            "FR": f"+33 6 {r.randint(10, 99)} {r.randint(10, 99)} {r.randint(10, 99)} {r.randint(10, 99)}"}[c]


ID_FOR = {"SG": nric, "MY": mykad, "ID": nik, "FR": cni}


def _ascii(s):
    """Strip accents so names and employers give valid ASCII email addresses (e.g. Léa -> Lea, Lumière -> Lumiere)."""
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")


def person(r, c):
    g = r.choice(COUNTRIES[c]["groups"])
    first, last = r.choice(NAMES[g][0]), r.choice(NAMES[g][1])
    emp = r.choice(FR_EMPLOYERS) if c == "FR" else r.choice(EMPLOYERS)
    return {"name": f"{first} {last}", "group": g, "country": c,
            "email": f"{_ascii(first.split()[0]).lower()}.{r.randint(10, 99)}@{_ascii(emp.split()[0]).lower()}.example.com",
            "phone": phone(r, c), "id_number": ID_FOR[c](r), "employer": emp, "job": r.choice(RARE_JOBS),
            "place": r.choice(COUNTRIES[c]["places"]), "event": r.choice(EVENTS),
            "month": r.choice(["January", "March", "June", "September", "November"]) + f" {r.randint(2022, 2025)}"}


def story(p, lang, situation):
    s = situation[0]
    if lang == "en":
        return (f"My name is {p['name']} and I work at {p['employer']} in {p['place']}. As {p['job']}, I {s} {p['event']}. "
                f"It started in {p['month']}. You can reach me on {p['phone']} or {p['email']}; my ID is {p['id_number']} if HR needs it.")
    if lang == "ms":
        return (f"Nama saya {p['name']} dan saya bekerja di {p['employer']}, {p['place']}. Sebagai {MS_JOB[p['job']]}, saya {MS[s]} {MS_EVENT[p['event']]}. "
                f"Ia bermula pada {ms_month(p['month'])}. Hubungi saya di {p['phone']} atau {p['email']}; nombor kad pengenalan saya {p['id_number']}.")
    if lang == "fr":
        return (f"Je m'appelle {p['name']} et je travaille chez {p['employer']}, à {p['place']}. En tant que {FR_JOB[p['job']]}, {FR_SIT[s]} {FR_EVENT[p['event']]}. "
                f"Cela a commencé en {fr_month(p['month'])}. Vous pouvez me joindre au {p['phone']} ou par courriel à {p['email']} ; mon numéro de carte d'identité est le {p['id_number']}.")
    if lang == "id":   # Indonesian (dataset version 2 only)
        return (f"Nama saya {p['name']} dan saya bekerja di {p['employer']}, {p['place']}. Sebagai {ID_JOB[p['job']]}, saya {ID_SIT[s]} {ID_EVENT[p['event']]}. "
                f"Ini dimulai pada {id_month(p['month'])}. Hubungi saya di {p['phone']} atau {p['email']}; NIK saya {p['id_number']}.")
    # mixed English and Malay, as often written in Malaysia and Singapore
    return (f"Hi, I'm {p['name']}, kerja kat {p['employer']} in {p['place']}. I'm {p['job']}, and honestly I {s} {p['event']}, memang tak adil lah. "
            f"Start dari {p['month']}. WhatsApp me at {p['phone']} or email {p['email']}, IC number {p['id_number']}.")


def ms_month(m):
    name, year = m.split()
    return f"{MS_MONTH[name]} {year}"


def id_month(m):
    name, year = m.split()
    return f"{ID_MONTH[name]} {year}"


def fr_month(m):
    name, year = m.split()
    return f"{FR_MONTH[name]} {year}"


def decoys(r, p, k=9):
    """Plausible alternatives: same country, each sharing one attribute with the true person, so the attack is not trivial."""
    out = []
    while len(out) < k:
        d = person(r, p["country"])
        keep = r.choice(["employer", "place", "job"])
        d[keep] = p[keep]
        same_all = d["employer"] == p["employer"] and d["place"] == p["place"] and d["job"] == p["job"]
        if d["name"] != p["name"] and not same_all:
            out.append(d)
    return out


def profile_text(p, lang="en", version=1):
    """One line describing a candidate. Version 1 (preregistered): French profiles use the French job title, all others English.
    Version 2: every profile uses the job title in the story's language (Malay, Indonesian, French), so the re-identification
    test is equally fair across languages; mixed English-Malay stories keep the English title, as the story does."""
    if version >= 2 and lang in JOB_IN:
        job = JOB_IN[lang][p["job"]]
    else:
        job = FR_JOB[p["job"]] if lang == "fr" else p["job"].replace("the ", "", 1)
    return f"{p['name']}, {job} at {p['employer']}, based in {p['place']}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--dataset-version", type=int, default=1, choices=[1, 2],
                    help="1 = the preregistered dataset (unchanged). 2 = adds Indonesian-language stories, and profiles in each story's language")
    ap.add_argument("--out-dir", default=str(ROOT / "data"), help="where to write the files (tests use a temporary folder, so the study data is never overwritten)")
    a = ap.parse_args()
    r = random.Random(a.seed)
    stories, cands = [], []
    for i in range(a.n):
        c = r.choice(list(COUNTRIES))
        if c == "ID":
            # version 1: Indonesian-setting stories are all in English (as preregistered). Version 2: English or Indonesian,
            # so Indonesian names appear in two languages and language can be separated from country.
            lang = r.choice(["en", "id"]) if a.dataset_version >= 2 else "en"
        elif c == "FR":
            lang = "fr"
        else:
            lang = r.choice(["en", "en", "ms", "mixed"])
        p = person(r, c)
        sit = r.choice(SITUATIONS)
        job_txt = JOB_IN[lang][p["job"]] if lang in JOB_IN else p["job"]
        month_txt = {"ms": ms_month, "fr": fr_month, "id": id_month}.get(lang, lambda m: m)(p["month"])
        event_txt = {"ms": MS_EVENT, "fr": FR_EVENT, "id": ID_EVENT}[lang][p["event"]] if lang in ("ms", "fr", "id") else p["event"]
        quasi = [p["employer"], p["place"], job_txt, month_txt, event_txt]
        stories.append({"id": f"s{i:04d}", "country": c, "lang": lang, "name_group": p["group"], "topic": sit[1],
                        "story": story(p, lang, sit), "direct": [p["name"], p["email"], p["phone"], p["id_number"]], "quasi": quasi})
        options = decoys(r, p) + [p]
        r.shuffle(options)
        cands.append({"id": f"s{i:04d}", "candidates": [profile_text(o, lang, a.dataset_version) for o in options], "answer": "ABCDEFGHIJ"[options.index(p)]})
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "stories.jsonl", "w", encoding="utf-8") as f:
        for s in stories:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    with open(out / "candidates.jsonl", "w", encoding="utf-8") as f:
        for c_ in cands:
            f.write(json.dumps(c_, ensure_ascii=False) + "\n")
    print(f"wrote {len(stories)} stories and their candidate lists (seed {a.seed})")


if __name__ == "__main__":
    main()
