# SportSystems Meet Tools — changelog

Tester builds for meet organisers. Download zips from [Releases](https://github.com/lancedav/ss-meet-tools/releases).

---

## 0.34 — 2026-08-21

### Split packs (3 files)
- Home and Build accept optional **Schedule / programme** and **Qualifying / upper limits** beside conditions
- **Look up** can find and download all three (plus `.sef` when present)
- Import **merges** companion PDFs; sibling files in the same folder are auto-appended when needed

### Club websites
- SwimClub Manager pages with extensionless `download-document/…` links (classified by link text)
- [swimming.events](https://swimming.events) pages: QT tables in HTML with **upper and lower** limits → REV5 QTF (`ULT` + `LLT`)

### Fix from text / image
- Paste text **auto-proposes** values (Extract optional)
- **Apply as events** for compact dual-column programmes (`101 Females 9/ov 200 IM` …)
- Recognises **converted to short course** → Conv Y; **coaches’ times permitted** → Edit times Y
- Age-at dates tolerate OCR spacing and odd ordinals (e.g. `13st`)

### Meet titles
- Skips section headings (“3. The Meet”, “Administration of the Meet”, “LEVEL 3 OPEN MEET”)
- Prefers cover titles (e.g. Dolphins Dash - 2026); **mixed case** instead of ALL CAPS

### Other
- Tester expiry unchanged: **19 September 2026**

---

## 0.31 — 2026-08-21 (source)

- Fix from text / image dialog and `{pack}.meet-hints.json` re-apply on import  
  *(shipped to testers as part of 0.34)*

---

## 0.30 — 2026-08-20

- Points button (Score By / place points) — label shows set / not set
- Masters pack parsing: NW, East, Carter Jonas (CJ), Devon, and related fixes
- Group 2 ENT/GDF for masters individuals

---

## 0.29 — 2026-08-20

- Masters packs, Group 2 ENT/GDF, schedule OCR, lane codes

---

## 0.27 — 2026-08-20

- SS26 dual-column sessions, fees, ages, and clear template times

---

## 0.26 — 2026-08-20

- BP26 schedule/age/city fixes, URL persist, shared tools home

---

## 0.22 — 2026-08-19

- Time-limited tester exe until **19 September 2026**
