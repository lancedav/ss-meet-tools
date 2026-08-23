# SportSystems Meet Tools — changelog

Tester builds for meet organisers. Download zips from [Releases](https://github.com/lancedav/ss-meet-tools/releases).

---

## 0.38 — 2026-08-23

### Build / import
- Incoming **.sef** is treated as the source of truth for meet code, course (SC/LC), and qualifying from/to
- **Edit times** is **N** when the conditions say times come from the rankings database, and for licensed Level 1 and Level 2 meets (Level 3/4 and masters can still be Y)
- Accepted entry levels are **combinations** of Level 1–4 (checkboxes). Licence level and entry filter are no longer mixed up
- HDW age bands and event ages such as **09OV**; Individual Medley recognised
- Session warm-up / start times from the event order; blank session times no longer written
- Licence organisation / customer code can be set in **Settings**
- **Clear draft** keeps the output folder; Settings has a **default output folder**
- QTF can be viewed and edited; original SEF is copied into the built folder when present

### Other
- Home can check GitHub for a newer tester zip
- Tester expiry unchanged: **19 September 2026**

---

## 0.36 — 2026-08-22

### Build page
- Opening **Build v5.3 Meet** from Home **imports automatically** when the files changed (no extra Import click; you should not see the previous meet)
- **Basic** view (default): meet name, venue, pool type, lanes, level, session/event summary, problems if any, **Build Meet**
- **Advanced** view: paths, SEF/QTF, Conv / Masters / Edit times, fees, HDW list, extra tools
- **Settings**: your defaults for Conv / Masters / Edit times, pool, lanes, level, Basic vs Advanced (document values still win)

### Other
- Tester expiry unchanged: **19 September 2026**

---

## 0.35 — 2026-08-21

### Blank meet (type from scratch)
- **Blank meet (type details)…** on Home/Build — no conditions PDF required
- Session and event editors for dates, venues, and full schedule typing
- Event age **From / To** (09 alone → 0909; 09+12 → 0912; To=OV → 09 and over); **OP** → OPEN
- Suggested SportSystems-style titles (single ages as `9 Yrs`, not `09/09`)
- Distance/stroke/round dropdowns; **Next event other gender**; heats ↔ finals linking on build
- Pool type **SC / LC**; meet year defaults to current year; meet code guessed from title
- **HDW ages…** editor (From/To bands); auto-expand from event ages when empty
- **Save / Load template** for typed meets; clearer Build layout (**View log…** popup)

### Other
- Tester expiry unchanged: **19 September 2026**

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
