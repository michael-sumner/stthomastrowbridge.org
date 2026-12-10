# Urgent edits for ChurchEdit (manual checklist)

Checked against live site and crawl on 2026-11-30. Base URL: `https://stthomastrowbridge.org`.
In ChurchEdit: open the folder link, open the page, edit, save as draft, check, publish. Drafts do not go public until published.
Decision log: Kingfisher removed everywhere (2026-11-30). Vicar stays Rev Simon Pope.
Status 2026-12-10: Parts A and B done on the live site, including Stephen's extra Who's who edits (issue #3) and Small Groups (issue #5). Remaining: Stephen's review of Who's who, then Part C items below. New change requests are raised as GitHub issues, not edited into pages directly.

Estimated time: Part A 25 min, Part B 25 min.

## Part A: wrong facts, do first

### A1. All Age service is the 4th Sunday (not the 3rd)
Correct on `https://stthomastrowbridge.org/about-us/services/` already. No edit there.

- [x] **New here?** Open `https://stthomastrowbridge.org/control/content/folder/view/34`.
  Old: `On the third Sunday of the month we all stay together in the church.`
  New: `On the fourth Sunday of the month we all stay together in the church.`
- [x] **Children and Young People** Open `https://stthomastrowbridge.org/control/content/folder/view/59`. Three edits:
  1. Old: `except for the All Age Service on the 3rd Sunday in the month`
     New: `except for the All Age Service on the 4th Sunday in the month`
  2. Old line: `3rd Sunday - All Age Service: Everyone stays in church together`
     New line: `3rd Sunday - as 2nd Sunday`
  3. Old line: `4th Sunday - as 2nd Sunday`
     New line: `4th Sunday - All Age Service: Everyone stays in church together`
  (December: All Age moves to 20 Dec. Not on the page, no edit.)
- [x] **Services** `https://stthomastrowbridge.org/control/content/folder/view/38`: check only. `3rd Sunday - Morning Service` is correct.

### A2. Friday Night Games (same Children page, `https://stthomastrowbridge.org/control/content/folder/view/59`)
- [x] Old: `Friday Night Games  - (relaxed fun and friendship): Fridays 7.30-9pm, Year 10 upwards.`
  New: `Youth activities: please contact the Church Office for details of what is currently running.`
  Confirm with Frankie first (secretary says not in church rooms now).

### A3. Who's who `https://stthomastrowbridge.org/control/content/folder/view/40`
- [x] Delete the card `Youth Worker / Currently Vacant`.
- [x] Liz Atkins card. Old: `Safeguarding (Vulnerable Adults & Domestic Abuse)` then `Pastoral Team Leader`.
  New: keep `Pastoral Team Leader` only. Confirm with the office that Liz no longer holds the safeguarding role.
- [x] Add card: `Gemma Mason` / `Safeguarding (Vulnerable Adults)`. Home page already names her.
- [ ] Optional now, photos later: ask Simon Wright.

Further Who's who edits from Stephen Bull (issue #3, ticked by Stephen; Michael updated the live page 2026-12-10, https://stthomastrowbridge.org/about-us/whos-who/):
- [x] Correct PCC membership (list supplied by Stephen).
- [x] Remove leavers: Judy Wright, Kevin Wright, Pat Kerbey.
- [x] Remove people without a role: Jamie Farnell, Liz Atkins. (Stephen: Liz has also stepped down as Pastoral Team Leader.)
- [x] Correct order of listing: Vicar, Church Wardens, Licensed Lay Ministers (note spelling), PCC, Others.
- [x] Natasha Bristow: Licensed Lay Minister and PCC.
- [x] Martyn Whittock: "Parish Safeguarding Officer" instead of "Safeguarding".
- [x] Add Youth Worker: Hannah Lake.
- [x] Add Verger: Steve Bolt.
- [ ] Stephen to review the live page, then close issue #3. Stephen's 2026-12-10 email asks for the final order Vicar (top centre), Church Wardens, Treasurer, Safeguarding, Leadership Team, PCC, Administrator, Heads of departments, Verger. Check the live page against it, desktop view only (see decisions log).

PR #4 (Stephen's branch `patch-1`) added the same eight items as unchecked boxes. It duplicated issue #3 and was closed unmerged on 2026-12-10.

### A4. Daily message widget on Home
Home page shows `No Daily message available from BibleGateway at this time.`
- [x] Open `https://stthomastrowbridge.org/control/dailymessage/`. Turn the feed off, or replace with a fixed verse. If the home design block shows it, remove that block from the Home page (`https://stthomastrowbridge.org/control/content/index`, Home).

### A5. Typos
- [x] `https://stthomastrowbridge.org/control/content/folder/view/45` (St Thomas'): `everts` → `events`.
- [x] `https://stthomastrowbridge.org/control/content/folder/view/61` (Men's groups): `oppertunity` → `opportunity`.
- [x] `https://stthomastrowbridge.org/control/content/folder/view/49` (Rooms for hire): add one line: `The creche is not currently available for hire.` Then tell Frankie the hire leaflet needs updating.

## Part B: Kingfisher out (decided 2026-11-30)

Do after Part A. Publish all changes together so no link breaks.

- [x] **Our churches** `https://stthomastrowbridge.org/control/content/folder/view/33`. Old: `St Thomas' Parish in Trowbridge includes three churches: St Thomas', Holy Trinity (The Church on the Roundabout) and Kingfisher Church (meeting at the Mead School).`
  New: `St Thomas' Parish in Trowbridge includes St Thomas' and Holy Trinity (The Church on the Roundabout). We also share a Vicar with St John's, West Ashton.`
- [x] **Who's who** `https://stthomastrowbridge.org/control/content/folder/view/40`: Natasha Bristow card. Old role `PCC (Kingfisher Rep)`. New `PCC`. Ask Natasha or the office.
  - [x] Natasha Bristow's role: "Licensed Lay Minister and PCC" (Stephen confirmed; spelling is "Licensed").
- [x] **How we run ourselves** `https://stthomastrowbridge.org/control/content/folder/view/56`. Delete the sentence `The Kingfisher Church Team Leader is employed 2 days a week.`
- [x] **Kingfisher page** `https://stthomastrowbridge.org/control/content/folder/view/47`: delete or unpublish.
- [x] Check the menu no longer shows Kingfisher under Our churches.
- [x] Re-check `Services` for a Kingfisher link (secretary wanted one; decision is no).

## Part C: next, needs other people

| Item | Who | Where |
|---|---|---|
| ~~Small Groups rewrite (4 pages)~~ **Done 2026-12-10** (issue #5, closed). Text from Alison Farnell via Paul Edwards. Live: `https://stthomastrowbridge.org/church-life/small-groups/when-do-small-groups-meet/` | Alison Farnell, text | `https://stthomastrowbridge.org/control/content/folder/view/62`<br>`https://stthomastrowbridge.org/control/content/folder/view/87`<br>`https://stthomastrowbridge.org/control/content/folder/view/88`<br>`https://stthomastrowbridge.org/control/content/folder/view/89` |
| ~~Safeguarding PDF: overlapping graphics, old officer name~~ **Done**: text and PDF link updated, policy is current (meeting notes, Dec 2026) | Martyn Whittock | `https://stthomastrowbridge.org/control/content/folder/view/83` |
| Mission review | Andrew Sharland | `https://stthomastrowbridge.org/control/content/folder/view/36`<br>`https://stthomastrowbridge.org/control/content/folder/view/71`<br>`https://stthomastrowbridge.org/control/content/folder/view/75` |
| CATA paragraph swap (secretary's text) | You | `https://stthomastrowbridge.org/control/content/folder/view/75` |
| Weekly News heading `St Thomas' Weekly News` | You | `https://stthomastrowbridge.org/control/content/folder/view/57` |
| Merge Our churches menu to one page | You | `https://stthomastrowbridge.org/control/content/folder/view/33` |
| Photos | Simon Wright, consent via office | all |
| New logo | PCC artwork | Design Builder |

## Already done on live site (no action)
Allan removed. Hannah gone. Home button reads `Read More About Our Services`. Contact page says `the church`. Parking text no longer names Citizens Advice. Tom's Shed apostrophe fixed. Pastoral care already names Liz Atkins as coordinator and has no LPA count.

## Not in the crawl (check these)
ChurchEdit has folders the crawl did not. Only two are visible on the live site (confirmed by Michael, 2026-11-30). Check both for stale text:
- [x] `Paxcroft Mead Easter Egg Trail`: `https://stthomastrowbridge.org/control/content/folder/view/92`
- [x] `What's on`: `https://stthomastrowbridge.org/control/content/folder/view/97`

Hidden, no action: `Vacancies` (folder 96), `Development plans` (folder 51), `Baptisms, Weddings and Funerals` (folder 85).
