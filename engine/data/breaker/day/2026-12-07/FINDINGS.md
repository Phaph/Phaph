# 1.0 patch: potentially broken findings (discovery scan, 2026-12-07)

Source: `breaker_day.sh` with PATCH=data/patches/1_0.json (375 changes from the official notes,
https://pathofexile2.com/community/post/683), run on the PC; raw outputs in this folder (commit 44bde3e).
Written by the PC worker. **A finding here is a lead, not a proven broken build**: each needs a full build to confirm.

How it was checked:
- Every number below is copied from the scan's files (`dps_moved.txt`, `conditions*.json`, `text_new.txt`, `unsupported_new.txt`).
- Every quoted note line was checked against the live official post on 2026-12-08 (UTC): all matched word for word (spacing ignored).
- Every link was opened by a real click in Chrome and landed on, and highlighted, its line. The links highlight only
  when clicked or opened fresh in Chrome / Edge (Chrome text fragments); some other browsers ignore the highlight part.
- Scan limits: round-1 builds (gear + supports, no passive tree), pre-1.0 PoB plus the changes file. New tree, classes and
  gems are not in it. Notes without numbers were left out of the changes file.

## A. Potentially broken (ranked by how much the patch moves them)

### 1. Cooldown removed: Flameblast, Eye of Winter, Snap, Lightning Conduit
Note: "The following skills have had their Cooldown removed: Flameblast, Eye of Winter, Snap, and Lightning Conduit."
Link: https://pathofexile2.com/community/post/683#:~:text=The%20following%20skills%20have%20had%20their%20Cooldown%20removed
Scan (damage per second, before -> after the patch):
- Flameblast 88,628 -> 2,994,623 (+3279%). **This number is wrong (too high).** PoB uses the channel time only for
  display; Flameblast's speed came from the 10 s cooldown. With no cooldown, PoB counts a full 10-stage blast every cast
  (0.25 s base) with no channelling. The real gain is still likely large (one blast per channel instead of one per 10 s),
  but it is NOT measured. Checked in PoB's CalcOffence.lua (output.ChannelTime is never used for the hit rate).
- Eye of Winter 1,592 -> 4,548 (+186%), despite its own damage nerf (note: https://pathofexile2.com/community/post/683#:~:text=Eye%20of%20Winter%3A%20Now%20deals%209%2D13%20Cold%20Damage)
- Lightning Conduit 11,836 -> 30,604 (+159%), despite its damage nerf (note: https://pathofexile2.com/community/post/683#:~:text=Lightning%20Conduit%3A%20No%20longer%20has%20%2B1%20second)
- Snap 122,153 -> 240,729 (+97%) (note: https://pathofexile2.com/community/post/683#:~:text=Snap%3A%20Now%20has%20a%20Cast%20Time%20of%200.75%20seconds)
These three are not channelled, so the cast-time maths applies normally; not checked further.

### 2. Shockburst Rounds, renamed Galvanic Rounds
Link: https://pathofexile2.com/community/post/683#:~:text=Shockburst%20Rounds%3A%20Has%20been%20renamed%20to%20Galvanic%20Rounds
Scan: 24,400 -> 127,758 (+424%). Only the damage numbers are in the changes file; the new chaining lightning beams
("deal the same amount of damage as the projectile, and chain twice"), shocking and 400% more shock chance are NOT
modelled, so the real gain is likely higher (estimate, not measured).

### 3. Coward's Legacy + Pain Attunement (an idea from two flagged lines, not measured)
- Coward's Legacy now: "You count as on Low Life" (always; before: at 75% life or below). Existing items unaffected.
  PoB can't read this line (unsupported_new.txt). Link: https://pathofexile2.com/community/post/683#:~:text=Rebalanced%20Unique%20item%3A%20Coward's%20Legacy
- Pain Attunement reworked: "Deal 20% more Damage for 8 seconds when you are Hit by an Enemy when on Low Life" and
  "Hits against you have 50% more Critical Damage Bonus". Link: https://pathofexile2.com/community/post/683#:~:text=The%20Pain%20Attunement%20Keystone%20Passive%20Skill%20has%20been%20reworked
Together: always on Low Life, so Pain Attunement's 20% more damage would be up whenever you are hit. Whether the game
treats "count as on Low Life" as Low Life for Pain Attunement is not checked (guess: yes). Not built.

### 4. Spell Totem: 20% more damage per Power Charge consumed (was 10%)
Link: https://pathofexile2.com/community/post/683#:~:text=Spell%20Totem%3A%20now%20causes%20socketed%20skills
Flagged by the text scan as "PoB can't calculate". Not built; size depends on how many charges a totem consumes.

### 5. Spiral Volley: 60% more damage per Frenzy Charge consumed (was 30%), chains 2 per charge (was 1)
Link: https://pathofexile2.com/community/post/683#:~:text=Spiral%20Volley%3A%20Now%20has%20%2B0.4%20seconds%20Added%20Attack%20Time
Scan: 11,806 -> 13,083 (+11%) in a round-1 build, which very likely has no Frenzy Charges (guess), so the charge part is untested.

### 6. Bloodbarrier: Corrupted Blood equal to 200% of your maximum Life when you Block
Link: https://pathofexile2.com/community/post/683#:~:text=Reworked%20Unique%20item%3A%20Bloodbarrier
PoB can't read either new line (unsupported_new.txt). Scales with max life; not built.

### 7. Stone of Lazhwar: +5% chance to Block per 10% of Maximum Mana you have (new items only)
Link: https://pathofexile2.com/community/post/683#:~:text=Reworked%20Unique%20item%3A%20Stone%20of%20Lazhwar
PoB can't read the block line. Big mana could reach high block; pairs with item 6 (both care about Block) - a guess, not built.

### 8. Molten Tenet (was Infernoclasp): enemies in your Presence gain 10% of their Physical Damage as Extra Fire
Link: https://pathofexile2.com/community/post/683#:~:text=Reworked%20Unique%20item%3A%20Infernoclasp
PoB can't read that line or "10% of Fire Damage prevented Recouped as Life". Not built.

### 9. Umbilicus Immortalis: Undead Minions cannot be Killed
Link: https://pathofexile2.com/community/post/683#:~:text=Reworked%20Unique%20item%3A%20Umbilicus%20Immortalis
PoB can't read it (or "Undead Minions deal 5% less Damage per 5% of maximum Life they have missing"). Survival, not damage. Not built.

## B. Solid buffs the scan confirms (big but in line with their notes)
- Tornado 16,691 -> 25,036 (+50%): note says 50% more Physical Damage. https://pathofexile2.com/community/post/683#:~:text=Tornado%3A%20Now%20deals%2050%25%20more%20Physical%20Damage
- Arc 65,374 -> 95,228 (+46%): base damage up, Lightning Infused bonus down. https://pathofexile2.com/community/post/683#:~:text=Arc%3A%20Now%20deals%203%2D59%20Lightning%20Damage

## C. Numbers to distrust (the scan disagrees with the note)
- Twister: scan +75% (6,717 -> 11,783), but its notes are nerfs (damage 65-171%, was 80-232%; hit once per 1 s, was 0.66 s).
  https://pathofexile2.com/community/post/683#:~:text=Twister%3A%20Now%20deals%2065%2D171%25%20Attack%20Damage  https://pathofexile2.com/community/post/683#:~:text=Twister's%20fired%20at%20the%20same%20time
- Wind Blast: scan -58% (36,927 -> 15,403), but the note is "10% more damage". https://pathofexile2.com/community/post/683#:~:text=Wind%20Blast%3A%20Now%20deals%2010%25%20more%20damage
- Skills with NO line in the notes also moved: Detonate Dead +48%, Wolf Pack -35%, Skeletal Reaver -24%, Unearth -21%.
So the scan's per-skill moves include noise from the search picking different gear or supports (likely cause, not
checked). Moves under about +/-50% need a full build before they mean anything; Grim Pillars -48% does match its nerf (https://pathofexile2.com/community/post/683#:~:text=Grim%20Pillars%3A%20Eruption%20now%20deals%2074%20to%20111).

## D. Combos (enemy-condition scan): nothing new
The biggest payoffs are the same before and after the patch (e.g. Siege Cascade vs Pinned +114% before, +114.3% after;
Skeletal Reaver vs Armour Broken +95.7% -> +105.1%). Only small rises vs moving enemies: Flash Grenade +23.4% -> +42.8%,
Cluster Grenade +20.6% -> +41.6%, Detonate Dead +36.2% -> +51.5%, Oil Grenade +24.5% -> +39.2%; which note causes them is not found.

## E. Flagged but NOT from the 1.0 notes
The text scan compares with the last full scan (11-18), not with the patch. Unleash, Accelerated Growth II and Xibaqua's
Rending were flagged but have no line in the changes file: they come from PoB data changes since 11-18, not 1.0.

## F. Effect on tonight's other jobs (needs a decision)
The Flameblast error (item 1) is already in step 3: the weapon search picked **Flameblast as #1 for Staff (Infernalist)
and Wand (Blood Mage)**, so those two rows will be inflated. Proposed fix (engine change, not made yet): when a channelled
skill has no cooldown, use one blast per channel time (PoB's output.ChannelTime) for its rate; then re-run Staff and Wand.
