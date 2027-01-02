---
kind: task
tid: TE-1
type: epic
state: in work
approved: [2026-12-25-directive-everything-is-a-task.md, 2026-12-25-directive-use-2-10-first-complete-it-later.md, 2026-12-31-directive-the-road-to-2-10-second-version.md, 2026-12-31-directive-one-job-stays-whole.md]
tasks: [T-1, T-2, T-3, T-4, T-11, T-22, T-5, T-6, T-12, T-20, T-7, T-25, T-27, T-8, T-9, T-17, T-29, T-32, T-44, T-45, T-46, T-43, T-10, T-33, T-40, T-34, T-36, T-18, T-49, T-41, T-60, T-61, T-81, T-82, T-67, T-50, T-57, T-58, T-62, T-70, T-75, T-69, T-42, T-66, T-64, T-38, T-65, T-59, T-68, T-78, T-79, T-83, T-84, T-85, T-71, T-80, T-76, T-51, T-63, T-52, T-53, T-54, T-55, T-56]
made: 2026-12-25
---
# TE-1: ATRIO 2.10

## Objective
Ori thinks freely, decides with understanding, and gets what he meant.

## Key results
1. For 9 of 10 finished tasks he says: this is what I meant.
2. He can say of each of them what was built and why.
3. In a week of real use he did not open ChatGPT for this, without having decided to.

## Definition of done
- [ ] Every task is done, or dropped with a reason
- [ ] The whole was tried once as one, from meeting to merge
- [ ] All tests are green on Windows, Linux and macOS
- [ ] The docs say what is true
- [ ] Released, with the CEO's yes

## The final word
Three directives, all the CEO's: `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/decisions/2026-12-25-directive-everything-is-a-task.md` ("TE-1 as approved") and, for the order and what leaves 2.10,
`board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`. They are the original. T-11's program copies the approved text here.

**A fourth, on 2026-12-31:** `board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`, "ship it". It changes nothing in the objective, the key results and the list above; it says the way to the release, in eight steps, and adds three key results of its own: the bar is measured on real work and passed (T-55), both other projects have done one real task by 2.10 (T-53), no page tells the old way (T-54). "Finished" now means its eight steps too.

## The order since 16:00 on 2026-12-25
Before the CEO starts: T-5, T-6, T-12 (nearly done), then T-20, T-7, T-25, T-8, T-9. Then T-17 (the status command, the first real use), T-10 and the week of real use, with T-18 begun during it (CEO-54), then the release.
**T-13, T-14, T-15, T-16 and T-19 leave 2.10. Nobody begins them.** The Architect confirmed that nothing before the main window needs them (`atrio-20261222-22/architect/216`). They stand in `single/`; T-19 has no ticket.

## Tasks without a ticket yet
T-17 the status command (first its own meeting; what is approved of it stands in the third directive; the design of 2026-12-23: `docs/consults/atrio-20261222-22-5.md`); T-18 other projects get it; T-10 the three bugs (three tickets once somebody has looked). Each gets its must-haves before it comes among the next ten.
T-5, T-7 and T-15 change the same file: never two Team Leads on them.
No release between T-9 and T-42: in that time `main` holds the new standard beside the old templates.
T-25 was added by the CTO on 2026-12-25: T-9 cannot be green without it.
T-35 (moving a project from old ATRIO words) left 2.10 on 2026-12-26; T-41 and T-42 came in its place, since the projects that wait have roles of their own.
T-40 was cut from T-34 on 2026-12-26: first the new pages come, then the old forms go.
T-38 was added on 2026-12-26 on the CEO's yes to CEO-64.
T-18 was cut on 2026-12-26, on the Architect's design (`docs/consults/T-18.md`): T-32, T-33, T-40, T-34, then T-18, T-41, T-42, T-36, T-38. No release before T-42. T-32 begins now, before the status command (CEO-62, yes).
T-45 and T-46 were added on 2026-12-27 on the CEO's "ship it" (`2026-12-27-directive-live-decisions.md`): T-45 comes after T-17 and T-44; T-46 is built in the extension's repository by its own Team Lead.
T-44 was added on 2026-12-26, a fault that T-32 brought: it stands before T-10 and T-33, which need it.
T-43 was added on 2026-12-26 on the CEO's answer to CEO-68, and T-36 moved before T-18: on the answer to CEO-67 the larger project comes first and takes pull requests only, and `/atrio`'s text (T-18) is then written once.
T-29 was added on 2026-12-26 on the CEO's word; its place after T-17 is the CTO's proposal, and the Architect's design comes first.
T-49 was added on 2026-12-30, a repair of what other projects were promised (item 203 of the finds): it stands before T-41, so that no other project gets the fault. The order of the CEO's for the rest stays (`2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
T-50 was added on 2026-12-30, a repair too, after T-49: both change the same program.
T-51 to T-56 were added on 2026-12-31 on the CEO's "ship it" to the road: more correct (T-51), faster (T-52), the two other projects (T-53), the docs and the website (T-54), the measure (T-55), the release (T-56). T-51 is tried on T-42 before its words come in; the order of the CEO's, T-41, T-42, T-38, stays.
On 2026-12-31 T-41 moved before T-50 (the CTO): T-50 is private and needs a whole test run on this PC, which is taken until the afternoon; T-41's tests run at GitHub.
T-57 and T-58 were added on 2026-12-31: two small repairs (items 219 and 222) that must be done before the other projects move (step 5 of the road); T-58 is also the small repair that T-55 measures with.
T-59 was added on 2026-12-31 on the CEO's yes (`2026-12-31-answer-shall-every-setup-ask-what-the-organisation-demands-with-no.md`); it stands before T-53, so that the two other projects gain from it.
T-60 and T-61 were added on 2026-12-31 on the CEO's "ship it" to `board/decisions/2026-12-31-directive-one-job-stays-whole.md`: a job that one session can build stays whole, and one private comparison shows what it brings. T-60's words come in the same `/atrio` window as those of T-51, T-52 and T-59, before the two other projects move. The directive changes nothing in the objective, the key results and the list above.
T-62 was added on 2026-12-31, a small private repair (the CTO); before the two other projects move.
On 2026-12-31 T-57 and T-58 moved before T-42 (the CTO): the CEO asked for more pace, and they share no file with T-42, so a second Team Lead can build them beside it. The first Team Lead takes T-42 after T-41 and T-50.
The same night, on the Architect's word: T-38 and T-51 were cut, so that their programs can be built beside T-42 (T-38, T-64); T-63 is the question in `/atrio`. The second Team Lead takes T-57, T-58, T-62, T-38, T-64, in that order.
T-66 was added on 2027-01-01 on the CEO's yes, "Build right after 42" (`2027-01-01-answer-shall-atrio-be-built-around-your-decision-tree-right-after-t.md`): `/atrio` goes by the CEO's own decision tree. It stands right behind T-42 and so before T-38 in the first Team Lead's order; a second Team Lead may build T-38 beside it.
T-67 was added on 2027-01-01 (the CTO, on the CEO's "Run in parallel what ever possible"): a private merge takes over an hour because its tests run one after the other. It comes before T-62, the next private one. The second Team Lead takes T-57, T-58, T-67, T-62, T-38, T-64.
The same night T-67 moved before T-50: T-50's merge can't end in time without it. The second Team Lead takes T-67 first, then T-50's merge is due (the first Team Lead's), then T-57, T-58, T-62, T-38, T-64.
T-68 and T-69 were added on 2027-01-01 at 13:11 (the CTO), after the Architect's look at the whole. T-68: without it each merge in the two other projects would begin anew whenever a role writes on the board, so it comes before T-53. T-69 was item 208: a merge here still takes half an hour. Both lie in the merge tool, so the second Team Lead takes them one after the other, behind T-62: T-58, T-62, T-68, T-69, T-38, T-64.
At 13:18 T-69 was dropped again on the Architect's numbers, and T-70 came in its place: the check at GitHub waits for computers, and every merge waits for it. The second Team Lead takes T-58, T-62, T-70, T-68, T-38, T-64; while T-70's design is missing, T-68.
T-75 was added on 2027-01-01, 13:56 (the CTO, a repair; the CEO: "pass both to the CTO"): small, and an outsider meets the fault today, so whoever is free first takes it.
T-71 was added on 2027-01-01 at 13:24 on the CEO's yes; its words come into the same `/atrio` window as those of T-51.
On 2027-01-01, 08:20, the second Team Lead's window opened. Its order: T-67, then T-50's merge, which goes over to it with branch and worktree (the CTO: so the first one stays with T-42), then T-57, T-58, T-62, T-38, T-64. T-38 waits for T-42's pages.
The same morning T-60 and T-61 moved to the front (the CTO, on the CEO's wake-up call of 2027-01-01, about 09:30: "We need to move fast, but also good"): the leaner way and the test of it wait for nothing that is being built. T-51 comes after them.
T-81 and T-82 were added on 2027-01-01, 22:21, on the CEO's "Ship it" to `board/decisions/2027-01-01-directive-start-lean.md`: ATRIO begins with the fewest steps and takes one back only when it catches a fault that matters; first on test jobs. They stand at the front, since the benchmark's own Team Lead does them and no seat waits. If they are not done by the release, they leave 2.10 (the directive). Objective, key results and the list above stay.
