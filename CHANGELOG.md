# SportSystems Meet Tools — changelog

Tester builds for meet organisers. Download zips from [Releases](https://github.com/lancedav/ss-meet-tools/releases).

---

## 0.71 — 2027-01-02

### Build / import
- SEF `MEET.EDF` writes HDW age groups at byte **301** (SportSystems’ real slot; ours had been blank)
- Team / relay fee (e.g. **£12**) from the pack is written on TM/TL
- Masters 800/1500 keep the standard individual fee in IM/IL (not the distance fee)

### Other
- Tester expiry unchanged: **31 January 2027**

---

## 0.70 — 2027-01-01

### Build / import
- 4x50 relays in a **50m** pool write GDF **4x1L** (not short-course 4x2L); 4x200 Free writes **800**
- Masters HDW capped at **20** SportSystems session bands (**90/OV**, not 95/OV) so File Schedule can be edited
- Import no longer keeps the previous pack’s name/code (Race for Regionals **CR** on a DASA Masters import)

### Other
- Tester expiry unchanged: **31 January 2027**

---

## 0.69 — 2026-12-20

### Other
- Tester expiry extended to **31 January 2027**

---

## 0.68 — 2026-12-20

### Build / import
- **QT to** is the entries closing date from the conditions (not the meet weekend on the cover)
- Club vs distance fees: **£8.50** / **£12.00** for 800/1500; **Higher fee → Group 2** on those races
- Level **3 and 4**: Edit times **Y** and Masters times **Y** unless the pack excludes them; Level **1 and 2** stay rankings-only (cannot edit)
- Race for Regionals-style HDW (**09/11**, 12/13, 14/15, 16/OV) and ULT grid → `{code}{year}REV5.QTF` in the SEF
- DASA Masters: unnumbered Session One/Two, HDW through **95/OV**
- Last-year template year / age-at / QTF no longer overwrites this year’s pack
- Meet-code guess skips small words (`Race for Regionals` is not RF)

### Other
- Tester expiry unchanged: **31 December 2026**

---

## 0.67 — 2026-12-02

### Build / import
- **Template meet folder** is kept on Import (not replaced by the CUMeet26 skeleton)
- Last year’s folder **BEMeet25** is guessed as meet code **BE** for this year
- Distance Time Trials: Sunday events are SportSystems **Group 2 (X)** so Friday and Sunday 400 Free are separate races
- Session dates write as **DD/MM/YY**; Distance Time Trials name, age-at, venue, and session times from the pack

### Other
- Tester expiry unchanged: **31 December 2026**

---

## 0.41 — 2026-09-10

### Build / import
- County packs such as DASA Short Course: schedule of events, HDW ages including **17/19** and **20&Over**, QT from “after 1 January”, QT to the closing date
- Entry fee **£9** with **£12** for 800/1500; **Higher fee → Group 2** applies only to those races (other events stay Group 1)
- **Masters times (Y/N)** means ranking times are accepted. It does **not** turn the meet into a masters championship. Only masters galas put every individual in Group 2
- Consideration-time tables in the PDF become a QTF on import; the Conditions box accepts a **URL**
- Programme rows we can number but not parse are listed as **Needed** in Review (event number kept)
- Hints saved next to another pack in the same folder no longer overwrite this meet’s fields
- **800m Freestyle** GDF is distance `800` / event code **5** (not a 4x200 relay). OPEN titles omit “Yrs”

### Other
- View schedule from Build
- Tester expiry extended to **19 October 2026**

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
