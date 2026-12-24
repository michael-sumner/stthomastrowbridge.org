# Proposed structure and homepage content

From 39 pages to about 22. Plain-word menu labels. Utility links always visible.

Updated 2026-12-12 with the tournament findings in `research/church-websites/03-tournament-winners.md`. Eight items now, not seven: **Families** and **Kids and Youth** are separate menu items (parish decision).

## Header

- Logo slot: `logo-main` placeholder (see `01`, section 5).
- Utility bar: **Weekly News**, **Contact**, Search, phone number `01225 777331`. **Give** lives under Groups and Care for now (secretary's suggestion). Revisit once ChurchSuite giving exists. Footer also links to Give.
- Service time and address also sit in the utility bar, on every page: **Sundays 10.30am, St Thomas Church, York Buildings, Trowbridge BA14 8PT**. Taken from St Erkenwald's Barking, the tournament runner-up, where it means a visitor never has to hunt for when we meet.
- **Plan Your Visit is a persistent header button**, not a menu item, so it cannot be scrolled or folded away. This was the single highest-value finding from the tournament: St Erkenwald's does it and no other site in the top 25 does.
- Main menu (8 items, wide drop-downs):

| Menu | Contains | Replaces |
|---|---|---|
| **Plan Your Visit** | Sunday services and times, What to expect, Parking and accessibility, Watch online | `/new-here/`, `/about-us/services/`, `/church-life/worship/`, `/church-life/sermons/` |
| **Families** | Parent and Toddlers, Messy Church, Sunday groups for under-11s, Safeguarding for parents | `/church-life/children-and-young-people/` |
| **Kids and Youth** | Sunday groups for 11 to 18, Impax, youth workers, holiday club, confirmation prep | `/church-life/children-and-young-people/` |
| **What's On** | ChurchSuite calendar, Weekly and Monthly News | `/whats-on/`, `/church-life/weekly-news/`, `/church-life/monthly-newsletter/` |
| **Our Churches** | St Thomas', St John's West Ashton, Holy Trinity | `/our-churches/*` minus Kingfisher |
| **Groups and Care** | Small groups, Men's and women's groups, Morning Break, Prayer, Pastoral care, Give | `/church-life/*` |
| **Weddings, Baptisms and Funerals** | Three short pages | `/about-us/weddings`, `baptisms`, `funerals` |
| **About Us** | Vision and values, Our team, How we run ourselves, Serving Trowbridge (mission), Hire a venue, Annual report and documents, Contact | rest of `/about-us/`, `/mission/*`, `/contact-us/*` |

### Why Families and Kids and Youth are separate

Both labels appear in the tournament's top three, and the parish has decided to
use both rather than choose.

- **Families** is the label Christ Church Mayfair (the tournament winner) uses at
  the top level. Only 33% of the 5,399 measured church websites surface family
  content in the menu at all, and far fewer put it at the top level.
- **Kids and Youth** is the label St Erkenwald's Barking (runner-up) uses. It
  reaches the 11-to-18 group, which "Families" does not clearly cover.
- Christ Church Mayfair also lists **Students** separately, on the reasoning that
  18-to-25-year-olds do not think of themselves as either a family or a child.
  St Thomas' covers that group through **Kids and Youth** rather than adding a
  ninth item, because Impax and the youth workers already serve them.

The split is by age, not by activity: under-11s and their parents under Families,
11 to 18 under Kids and Youth. Every page in the current
`/church-life/children-and-young-people/` section lands in one of the two.

Footer: *The Parochial Church Council of the Parish of St Thomas the Apostle, Trowbridge*, registered charity number 1132916, St Thomas Church, York Buildings, Trowbridge BA14 8PT, safeguarding contacts, privacy and accessibility statements, Facebook, YouTube, A Church Near You, `logo` placeholders for the other churches.

## Redirect map (keep old addresses working)

| Old | New |
|---|---|
| `/our-churches/kingfisher/` | `/our-churches/` |
| `/church-life/` | `/groups-and-care/` |
| `/church-life/children-and-young-people/` | `/families/` (under-11 content) with a pointer to `/kids-and-youth/` for 11 to 18 |
| `/giving/` and `/church-life/giving/` | `/groups-and-care/give/` |
| `/about-us/services/` | `/plan-your-visit/` |
| `/new-here/` | `/plan-your-visit/` |
| All other moved pages | New equivalent per audit table in `02` |

## Homepage, top to bottom

Mobile first. Large type. One idea per block.

1. **Hero.** Real photo of people, multigenerational, including children. Not the empty nave. Heading: "Welcome to St Thomas' Trowbridge". Line: "Join us on Sundays at 10.30am." Buttons: **Plan your visit**, **See what's on**. Two CTAs, both action-shaped, following the tournament winner.
2. **Reassurance line.** Four concrete facts in one line, in the style of St Erkenwald's "About 2 hours · Coffee after · Everyone welcome · 20+ nationalities". Ours: "About an hour and a half · Coffee after · Children welcome · Come as you are". `[to confirm the wording]`
3. **This Sunday card.** Service type (Communion, Morning, All Age), time, short note for families. Fed by the single rule agreed for the All Age Sunday. Consider a countdown to the next service, as St Erkenwald's does; ChurchSuite already supplies the calendar so this is an integration, not new content work.
4. **Families and Kids and Youth strip.** Two cards side by side, matching the two menu items. Families: Parent and Toddlers (Mondays in term time), Messy Church, under-11s. Kids and Youth: 11 to 18 groups, Impax, holiday club. One line: "Many of our families first met us at Parent and Toddlers."
5. **Our family of churches.** Three cards: St Thomas', St John's, Holy Trinity. Name, one line, time, link.
6. **Faces and quotes.** Three to six consented photos and two short quotes. "Meet the team" link.
7. **For regulars.** Latest Weekly News (readable on page), Watch online, Calendar. Large buttons.
8. **Vision line.** "Christ Focussed, Community Facing, Church Family", plus a verse chosen by leadership (Andrew Palmer's proposal).
9. **Safeguarding line.** One sentence, link to policy and contacts. Not a menu item: 74% of the measured market puts it in the menu, and it is a compliance signal rather than a visitor one. Footer and the Families pages carry it instead.
10. **Find us.** Address, map, office hours, phone, email.

Do not lead with a seasonal headline. Holy Trinity Horfield, in the research sample, runs a red underlined "Christmas and Advent" heading that is wrong for most of the year.

## Plan Your Visit page, outline

Opens with the tone St Erkenwald's uses: **"No pressure. Just come and see."**

1. Sunday at 10.30am: what happens, how long (about an hour and a half), refreshments.
2. Children: groups by age, babies and toddlers space, DBS and safeguarding. Split the same way as the menu, under-11s then 11 to 18, so the page matches the two destinations a visitor can click through to.
3. What to wear, what we ask of you (nothing), how we give.
4. Getting here: St Thomas Church, York Buildings, Trowbridge BA14 8PT. Parking. Step-free access `[to confirm]`.
5. Other services: first Sunday evening Encounter at 7pm (usually not November and December, check What's On), third Wednesday BCP Communion at 2pm.
6. Can't be there? Watch online.
7. Print version.

## Writing rules for this audience

- British English, plain words, short sentences, no church jargon without a gloss ("Communion: sharing bread and wine").
- Invitational, not instructional: "You are welcome" beats "Please note".
- One phone number, one email, one contact form. No duplicate versions.
- No names of individuals unless they have agreed.

## Content owners (proposed, church to confirm)

| Section | Owner | Source |
|---|---|---|
| Plan Your Visit, Home | Church office | Paul Edwards approves |
| Families (under 11) | Martyn Whittock | Children's team |
| Kids and Youth (11 to 18) | Martyn Whittock | Children's team; Impax and youth workers confirm |
| Groups, Small groups | Alison Farnell | Her new text |
| Pastoral care | TBC | Liz Atkins has stepped down, vicar responsible pro tem |
| Serving Trowbridge (mission) | Andrew Sharland | Review requested by secretary. Andrew Sharland is current mission co-ordinator but current focus is overseas mission; discussion required on scope of mission section and responsible person / people |
| Rooms for hire | Frankie Smith | Hire leaflet |
| Photography | Simon Wright | Consent forms via church office |
| Safeguarding policy | Martyn Whittock | PDF fix |
