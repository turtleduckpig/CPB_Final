# Session Log — Crystal

<!-- AI DRAFT from the session transcripts, as the assignment's Step 5 describes. Edit it into your own words.
     Times are ET. [brackets] are for you to fill in: your reasons can't come from me. -->

## Dec 14, 10:58 PM – Dec 15, 12:38 AM: Reading before making

**What we did**
- Had Claude summarize the assignment back to me to check that it understood the deliverables.
- Asked how readable my 63 page photos were. Then had it rotate, crop and rename them into `Clean_CPB/` (CPB-01 is the index).
- Had every page transcribed by one AI agent and checked against the photo by a second, fresh agent. About 600 doubts were flagged, not guessed.
- Answered its handwriting questions, then had it compile everything into `Notes_CPB/notes.md`, organized by Beal's arc.
- Set up the git repo (Dec 14, 11:54 PM).

**What I decided**
- I told it to hold off on transcribing until the images were cleaned up.
- I identified "WTIS" as Beal's *When Time Is Short*.
- I told it my notes are shorthand summaries of lectures, not a textbook, so it shouldn't over-read single lines.

**Where the AI and I disagreed**
- The AI said "6 fold path" on p. 8 was clearly a 6 and kept it. I first agreed, then went back and asked whether it said 8. We changed it to 8. [why I doubted it]
- The checker agents found that the first transcriber had "tidied" my words (Taoist → Daoist, when → where). They put back what I actually wrote.

**Still open**
- Many doubtful readings in `Transcription_CPB/issues.md` still haven't been checked.

**Next time:** find a direction.

## Dec 15, 12:40 – 2:30 AM: Ideas and first prototypes

**What we did**
- Asked for ideas. Claude gave three, then eight more when I asked for both interactive and non-interactive concepts.
- Prototyped #8, The Watchful Page: the longer you read, the more eyes appear, and pointing at one makes it leave (Koyukon, pp. 23–24). It came in three versions: A (Margins), B (Lamp, over my handwritten p. 23) and C (Ledger).
- Asked what else in my notes fits. Added the full taboo list, non-animal watchers (hill, river, ground), the offering fire, trust and weather, Indra's net and "aweful."
- Fixed blurry eyes and made the debug panel collapsible.

**What I decided**
- Claude leaned toward #2 (Cremate, Compost, or Keep). I asked for more options instead, and chose #8. [why]
- I dropped C, the Ledger. [why]
- I kept only D, "Walking Out" (the Cree three-step journey: preparation, encountering strangers, returning). [why]
- I asked for a path connecting all the notes.

**Choices the AI made for me** (to keep or change)
- The eyes are generic and unnamed, chosen to avoid caricaturing Koyukon animal persons.
- The walk ends at the end of the path rather than on a timer.
- The opening instruction line and the fire's tooltip are in its words, not mine.

**Still open**
- The tension between a Koyukon spirit watching my conduct and an algorithm logging my clicks.

**Next time:** give the walk a structure.

## Dec 16, 3:04 – 3:32 PM: Structure from my own index

**What we did**
- I made the five subtopics from my handwritten index (p. 1) the structure of the walk: dominion, immortality vehicles, religions, earth creatureliness, hope. Each stretch has its own path and watchers.
- Clicking a note opens the photo of my handwritten page, with the passage highlighted. Doing this caught three wrong page references (Indra's net is on p. 30, Irigaray and "aweful" are on loose sheet a, and transhumanism is on pp. 44 and 50).
- Added a walker that becomes a worm at immortality vehicles ("god and worm," p. 46) and disappears at religions, plus a limit of 18 eyes.

**What I decided**
- The index is the map, and the theme "humans' place in the world / 'nature'" sits at the top.
- My handwriting should be one click from every note. [why]
- The person → worm → gone idea was mine. [what it means to me]

**Where the AI and I disagreed**
- I asked "Why is there a campfire in the corner?" The fire was the AI's idea, and it isn't explained on the page. [keep or cut?]
- The AI moved religions to 3rd place; my index has it 4th. [which order?]
- The AI chose where each highlight sits on my pages.

**Still open**
- `notes.md` probably has the same three page-reference mistakes.
- The piece needs a mouse; it doesn't work on touch screens.

**Next time:** the brief, the video and submitting.

## Dec 15–16: Requirements check and the brief

**What we did**
- Had Claude check what's done against the assignment.
- It drafted `Project_Brief.md`, but left the big topic and values for me, marked ✎.

**What I decided**
- I questioned whether AI wasn't allowed to write the brief. It had been overcautious: the guide says the brief should sound like me, not that AI can't help. I decided to rewrite the brief myself.
- I asked whether the brief is a deliverable or mainly a way to guide the AI. [what I concluded]

**Next time:** keep building.

## Dec 16, 3:57 – 6:46 PM: Our Place

**What we did**
- Put a demo on GitHub Pages. The page images didn't load because Pages doesn't serve Git LFS files. Made compressed WebP copies in `Web_CPB/` instead.
- Exported every AI conversation into `LLM_Conversations.md` to hand in.
- Renamed the piece **Our Place**, and made every page number clickable to open that page.
- Added a tree with a bees' nest at "land has use value" (p. 14). The path breaks off, and you can't go on until you cut the tree down to bridge the gap.
- Added a sheep that joins you after you give words to the fire. You become human again at the end of the path.
- Asked what could be better about the eyes. I picked A (each eye belongs to a place along the path, not to the screen), plus keeping them off the words, having them open when the tree falls, and having them close when you reach the end.
- Fixed eyes that looked frozen: shut eyes are now drawn as a closed lid with lashes.

**What I decided**
- The tree, the bees, the sheep and becoming human again were my ideas. [why destroying something has to be the price of moving on]
- I left the conversations about renaming myself out of the export. [why]
- The eyes belong to the land, not the screen. This answers my open question about spirits vs. software. [how]

**Choices the AI made for me** (to keep or change)
- Three clicks to cut the tree down, and the wording "The path breaks off here. A tree stands at the side."
- The sheep keeps walking on its own after I become a worm and disappear.
- Eyes I keep, and the one that stays after an offering, travel with me instead of staying in place.
- The eyes on the dominion road arrive shut.

**Still open**
- The end record doesn't mention the sheep.
- The repo moved to `turtleduckpig/CPB_Final`; my local copy still points at the old address.

**Next time:** rewrite the brief, record the video, submit.
