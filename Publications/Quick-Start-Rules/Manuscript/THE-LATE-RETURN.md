# The Late Return — a solo introduction to Blackbox Protocol

*An optional first scenario for one player. You do not need it to play Zero Day.*

Status: Quick Start tutorial, revised 2026-12-06 after review (see `Development/Audits/QUICKSTART-TUTORIAL-REVIEW-2026-12-06.md`). Scope approved; print layout, artwork and human playtest are pending.

This short scenario teaches the one thing you do most in Blackbox Protocol: roll percentile dice against a target number and read the result. It is set in the ordinary 2026 world. There is no combat, no danger and no Game Master. Nobody can be hurt, and the problem can be solved without a single lucky roll.

## What you need

- A pencil, paper and a percentile die: two ten-sided dice, one for tens and one for units (a **00** and a **0** together mean **100**). A twenty-sided die for the optional extra roll in section 2.
- Either a finished character (a pregenerated one is fine) or the two **tutorial targets** below. Tutorial targets are teaching numbers only; they do not change any character.

**Tutorial targets:** Research 55 and Persuasion 50.

## How a roll works

You roll the percentile die and try to roll **equal to or below your target**. A target of 55 means a roll of 1 to 55 is a success. Better results sit lower:

| Result | Roll (target 55) | Roll (target 50) |
|---|---|---|
| Critical success | 01 | 01 |
| Exceptional | 02–11 | 02–10 |
| Strong | 12–27 | 11–25 |
| Standard success | 28–55 | 26–50 |
| Failure | 56–99 | 51–99 |
| Critical failure | 100 | 100 |

(If you use a character, your target is the skill value, adjusted for the situation. Exceptional is a roll at or below one fifth of the target, strong is at or below half, standard is at or below the target. The best category you reach counts. Roll 01 is always a critical success and 100 is always a critical failure.)

Write down your tutorial targets, then begin.

## 1. An ordinary request

The public library has received a box of donated neighborhood photographs. One envelope bears a name but no return address, and the donor's receipt was filed under the wrong date. The librarian asks whether you can work out who the owner is before the library closes. Nobody has done anything wrong; someone has simply misplaced a record.

Write down your character's name, why they agreed to help, and (if you like) one connection or personal goal. You may be a librarian, student, retired worker or visitor. Then go to 2.

## 2. The receipt, and the optional extra roll

The librarian shows you the envelope and the receipt. Both carry the same accession number, and the receipt names the neighborhood association as the donor. This is the key fact and you learn it without rolling. Write it down.

**The optional extra roll.** Some questions are about luck rather than skill. Here the question is: *will the librarian be free right now to arrange contact?* You may choose to settle it with a twenty-sided die. If you want to, declare the question now and roll the D20 together with your first percentile roll in section 3 or 4. Roll it once only. If you do not want to, skip it; the scenario works either way.

| D20 | What happens |
|---|---|
| 1–3 | The librarian is unavailable for the rest of today. Contact has to wait until the next opening day. |
| 4–7 | The librarian finishes a routine duty first, so there is a short delay. |
| 8–17 | No change. |
| 18–20 | A second chance opens: the association holds a public meeting where you can meet people. |

This die never overrules your percentile roll, and it never takes away what you already know.

You can look at the association's records (go to 3) or speak to an association volunteer (go to 4). Either one is enough to find the owner, and you may do both. Do each once.

## 3. The records

The association's public meeting minutes mention a photograph collection put together by a local resident, Ruth Calder. A note says the librarian holds an updated contact list and can reach Ruth for you. You know who owns the photographs. No roll is needed for that.

You may roll **Research** (target 55) to find out something extra: why Ruth assembled the collection.

- **Critical success, exceptional, strong or standard:** the minutes say Ruth assembled the photographs for a local anniversary. On a **strong or better** result you also find the date of a publicly advertised exhibition.
- **Failure:** the reason stays unclear. You still know the owner.
- **Critical failure:** the librarian points out you misread an unrelated note. Cross it out and keep only the facts you have checked.

Nobody is hurt by any result. Go to 4 if you have not been there, or to 5.

## 4. The volunteer

The volunteer remembers Ruth donating the collection and confirms the accession number. You know who owns the photographs. No roll is needed for that.

You may ask the volunteer to help arrange an introduction. Roll **Persuasion** (target 50).

- **Critical success, exceptional, strong or standard:** the volunteer offers to pass your request along. On a **strong or better** result the volunteer also gives you the time of a public meeting.
- **Failure:** the librarian still has their own way to reach Ruth.
- **Critical failure:** the volunteer has to leave for another commitment. You lose nothing else.

Go to 3 if you have not been there, or to 5.

## 5. A decision

You now have two independent routes to the same owner. Either ask the librarian to contact Ruth and hold the envelope safely, or leave your contact details for a future meeting. Do not give out a private address and do not take the collection. Write down your choice. If you decline the request, the librarian keeps the receipt and can follow it up later.

## 6. What you learned

Write down the fact you established, anything extra you found, any delay, and any promise you made. You solved the problem by looking and choosing. You did not defeat anyone.

- Rolling is for **uncertain, interesting** questions. The owner's name needed no roll at all.
- A bad roll costs time or detail. It does not end the story. If both of your rolls had failed, you would still have known who owned the photographs.
- Results come in degrees. The better the roll, the more you get.

Nothing in this tutorial changes a campaign character, and it awards no points or levels. When you are ready to play with a group, move on to the Zero Day adventure.

---

## Production notes (remove before print)

- The one-line rule that the Game Master declares the extra D20 question is adapted here: with no GM, the player declares the question once, before rolling, and never to reverse a result.
- Mechanics verified against the R01–R06 owner document: critical on 01, floor(target/5) exceptional, floor(target/2) strong, target standard, 100 critical failure; extra D20 bands 1–3, 4–7, 8–17, 18–20. Both tables above are checked by `tests/canonical-integrity-quickstart.test.mjs`.
- Ruth Calder matches an existing canonical resident (a local historian). No place name is given, so no history is disclosed or implied.
- Open: print layout, artwork and a new-player comprehension test (human playtest).
