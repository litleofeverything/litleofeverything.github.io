# Daily review of new recipes

Every day, check the recipes added since the last review in all six languages: `ar`, `en`, `hi` (the default `r.blocks` and `r.hi`), and `am`, `om`, `tl` (in `ETH` or in `r.L`).

## Steps

1. Find the new recipes. Compare the ids in `index.html` with the last commit whose message starts with "Daily review".
2. Read each new recipe in all six languages. Check:
   - Every language has the same blocks and the same number of lines as English.
   - The numbers and amounts match the Arabic.
   - The translation means the same thing and uses real words in that language. In Oromo, spices are `mi'eessituu`, not `qurxummii` (which means fish).
   - No source notes, such as "(as written in the caption)", "(as shown in the video)" or "(amount not stated)".
3. Fix full translations by writing `am_fix.txt`, `om_fix.txt` and `tl_fix.txt` in an empty folder, in the format from `_tools/eth/README.md`, then running:
   `python3 _tools/eth/integrate.py index.html <folder>`
4. Fix single lines with an edits file. A key is `id:blockIndex:itemIndex` (the block index counts the note block):

   ```
   @1033:5:6
   ar: …
   en: …
   hi: …
   am: …
   om: …
   tl: …
   ```

   Run:
   `python3 _tools/review/clean_and_edit.py index.html edits.txt`

   This also removes the source-note parentheses. It changes only the recipe data, never the page code.
5. Run `python3 _tools/review/audit.py index.html` and open the page to check that it has no errors.
6. Commit with a message that starts with "Daily review:" and push.

## Old recipes backlog

`_tools/review/old_queue.txt` lists the older recipes still waiting for a full review, worst Oromo first. Each daily run, after the new recipes:

- Take the first 100 ids. Split them into 5 groups of 20 and review the groups in parallel (one subagent per group writing fix files into its own folder), then apply all fixes.
- Review them in all six languages the same way, and rewrite the Oromo or Amharic in full where it is weak.
- Remove those ids from the queue file and commit it with the fixes.
