# The Moon Finally Answers Back — entry

![make.fun badge](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)
![rank badge](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/783283/make-fun-moon-answers-back/rank.svg)
![reward badge](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/783283/make-fun-moon-answers-back/reward.svg)

Bounty: [The Moon Finally Answers Back on make.fun](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)

## Bounty

- **Title:** The Moon Finally Answers Back
- **Slug:** `u-mang-the-moon-finally-answers-back-781a7ec1`
- **Reward:** $2 total (1st $0.70, 2nd $0.50, 3rd $0.35, 4th $0.25, 5th $0.20)
- **Deadline:** 2026-11-28 14:50 CST (2026-11-28T06:50:00Z)
- **Submissions so far:** 210 (at time of build, 2026-11-25)
- **Status:** open, accepting submissions; blind rounds (next round 2026-11-26T06:48:57Z)

## Entry text

> Four billion years of wishes, and not one of you ever wished on the Sun. He's the one with the day job — I just reflect his light and take the blame for the tides.

- **Characters:** 163 (gate: 1–240) ✅
- **Bytes (UTF-8):** 165
- **Lines:** 1, no trailing newline ✅
- **sha256 of the entry text:** `8b8e8d7eba857e190b3bb5299cb36552656ae16450ab48fc5fffb433d8fdd5bb`

## Program

`repo/main.py` — a small deterministic Python program that writes the fixed
entry string to `/output/entry.txt` (or `$MOON_ENTRY_OUTPUT` when set, used
for local test runs so the shared `/output/entry.txt` is not touched).
It self-checks the gate (1–240 chars, single clean line) before writing.

**Validation:** ran twice against the isolated path
`/tmp/moon-answers-back/entry.txt`; both outputs byte-identical
(`cmp` clean, same sha256 `8b8e8d7e…`). Gate checks pass.

## Angle analysis (210 existing submission titles checked)

The `submissions` array in the detail JSON carries entry titles, not the
entry texts themselves, so the check is on angles signalled by titles
(90 of the 210 are the generic default title "The Moon Finally Answers Back").

Saturated angles avoided:

| Angle | Titles using it |
|---|---|
| "Four billion years of wishes" as the whole joke | 32+ |
| "Nobody ever wished me a good night back" | 15 |
| "I'm a rock, not a genie / therapist / HR department" | ~10 (rock), 2 genie, 2 HR |
| Howling / wolves | 10 |
| "I heard every wish, granted none" | several |
| Tides / moving the ocean as the punchline | 6 tides, 4 ocean |
| "The answer is no" / "No refunds" | several |
| Parking space / promotion / raise / ex back wishes | 2/1/1/1 |
| Customer service / drive-thru / "Please hold" | ~5 |
| "You love someone to the moon and back" | 1 |
| "Nobody asked how I'm doing / wished me a birthday" | several |

Fresh angle chosen: **deflecting the wishes to the Sun** — zero of the 210
titles mention the Sun, and none mention "satellite" either. The Moon
answers by pointing out that after four billion years of wishes, nobody
ever wished on the Sun, "the one with the day job", while the Moon just
reflects his light and takes the blame for the tides. It speaks as the
Moon, is wry and tired, and the turn ("He's the one with the day job")
lands before the line ends. The "four billion years" setup is shared
framing from the brief, not the joke itself.

## Kit verification

- Kit tarball `kit-u-mang-the-moon-finally-answers-back-781a7ec1.tar.gz`
  sha256 `2ed389c0aa5e09323247b4d4d755a0507c714df5720534229c35c5b0b802ace0`
  matches the server header `x-kit-tarball-sha256` (and `x-kit-sha256`
  `8959c874d660d9027409a794f1a86eeb0cebc931e63fb964aff2ee8adee66d08`).
- RULES.txt and competition.yaml extracted read-only to
  `/tmp/moon-answers-kit/` and read to confirm the gate: program/v1,
  `/output/entry.txt`, UTF-8, 1–240 characters, not whitespace-only.
  No kit CLI was run and no kit code was executed.
- Bundle sha256 from the detail JSON:
  `06be9cd951533af59b34de1797988325f87ff555ad94ac7682d6e900ef595ad2`.

## Submission status

**NOT submitted.** Submission requires the user to log in to make.fun
(and a wallet signature / repo or source bundle plus session transcripts),
which only the user can do. This build is local-only: program + validation
+ this README. Nothing was logged into, no account or repo was created.
