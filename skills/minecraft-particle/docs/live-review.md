# Live draft review

Use the particlefx renderer embedded in a single offline HTML file for every new batch and follow-up. Send the file directly so the reviewer can download it and open it in Chrome. Some attachment previews block JavaScript. Generate GIF previews only on explicit request.

## Build

From the particlefx root, save the following UTF-8 manifest as `out/batch.json`. Both examples use library recipes and work in a clean checkout. For a real revision, replace the file stems, titles and descriptions and preserve the original numbers, including gaps.

~~~json
{
  "id": "combat-02-r2",
  "title": "전투 신호 02 · 2차",
  "items": [
    {"number": 2, "name": "watchful_gaze", "group": "상태 표시", "title": "은신 발각", "desc": "눈이 열리고 좌우를 살핀 뒤 감깁니다."},
    {"number": 7, "name": "split_current", "group": "직선 공격", "title": "물살 가르기", "desc": "물결이 양쪽으로 갈라지며 앞으로 나갑니다."}
  ]
}
~~~

~~~sh
python skills/minecraft-particle/tools/review.py out/batch.json
~~~

The default output is out/<id>.html. Use --out for an alternate file path. The generator needs this repository's web directory. It uses web/build.py with the selected recipes and their event dependencies. Optional origin, ref and url fields label a reference and its HTTPS link. The builder resolves candidates first and falls back to approved library recipes for follow-up comparisons. Use a new ID and filename for each independent batch or revision. Preserve the ID for a repair of the same review with unchanged candidate identities. Never overwrite a batch under active review. Keep pending candidates out of library until approved. Never publish or commit review output by default.

Include a [metadata companion](metadata.md) beside each new draft. The private panel shows both translations, styles and classification. An older frozen recipe without a companion displays a warning. Preserve its existing revision and votes. Before accepting such a recipe, copy its exact reviewed source to a private staging folder, add the missing companion there and verify both. Do not edit a frozen source in place. Use the [separate annotation review](metadata.md#review-the-classification) to suggest changes to published records.

## Record reasons privately

After a vote, select any applicable reasons and optionally add a note. Approvals have six strengths to choose from. Revision requests and rejections share six concerns. The [reason list](../review-reasons.json) defines the stable codes, labels and inspection prompts. The prompts are suggestions for a future author. The reviewer's actual selections remain private. Older votes without reasons are valid.

Editing a vote between approval and a concern clears incompatible reasons and keeps separate text for each side. Only the current verdict, checked reasons, current nonempty note and matching revision go into results. Clearing the vote omits the entry. A backup also contains unsubmitted state. Keep it local. Metadata reviews remain separate.

## Rolling queue

Use one private review for continuous generation. The lead maintains the page, receives verdicts and publishes approved recipes. Give each worker a separate directory and a reserved number of five-recipe rounds. Count active entries and reserved work before assigning more. Stay within 500 pending proposals and wait when fewer than five slots remain. Resume as decisions free complete rounds unless the user has stopped production.

1. Start the local viewer with `python -X utf8 -B skills/minecraft-particle/tools/rounds.py serve`. Reuse the running viewer if available. Share [the loopback page](http://127.0.0.1:8741/) on this PC and `out/Field-Live.html` for offline review. The downloaded copy uses the list at download time. The live page checks for updates every eight seconds and waits during note entry. Neither sends decisions to a server.
2. Each worker writes five standalone recipes, their `<name>.meta.json` files and a manifest in `out/rounds/<worker>/001/`, then 002 and so on. Use the manifest format above with five items and an `at` preview time in seconds. Run the recipe checks first. Create an empty `READY` file **last**. Use trusted local sources only. The watcher executes Python recipes. It validates the complete round, freezes each pair under a single revision and updates the review. Check `rounds.py status` for failed rounds. Fix the source and touch `READY` again to retry. Use `rounds.py sync` to rebuild without a server.
3. Save the reviewer's result as a private JSON file. Each entry maps the full identifier to a verdict, revision, optional reasons and optional note. For example, `{"mcfx:example":{"verdict":"수정","revision":"abc0123456789def","reasons":["stiff"],"note":"더 짧게"}}`. Omitted items have no decision. Never infer a verdict from the displayed position or a backup file.
4. Run `rounds.py plan out/votes.json` to validate each decision and get frozen paths. Follow the [release steps](field-effects.md#publish-an-approved-selection) for approved entries only. After a successful push run `rounds.py finish out/votes.json`. This verifies approved content against origin/main, removes approved and rejected items and preserves revision requests. A batch of only rejections or changes needs no push.
5. Use `rounds.py revise <folder>` with the updated recipe, metadata and a matching manifest to replace a pending revision. A changed source clears only that item's old verdict. To replace an accidental duplicate with a different proposal, set the new item's `replaces` to the old full identifier. Keep `out/rounds/index.json` and the frozen sources private. Stop workers and create `out/rounds/STOP` on a stop request. The offline review remains available.

## Verify before handing off

Use the [WebGL authoring workflow](authoring.md) to inspect the candidate with the same camera, time and seed as the reference. If the audit reports a warning, inspect the frame before changing the effect. Keep the evidence under `out/`. Summarize important findings alongside the live review.

- Include only the pending set. Position numbers are for navigation. Use full particle identifiers for autosave, JSON export and restore. Verify that a list reorder cannot change the meaning of a submitted result.
- Open the saved HTML offline in Chrome at phone and desktop widths. Check the first cast, repeat and disappearance in synchronized 4-view. Verify the caster, front, diagonal and overhead views. Test Free, Orbit, 3-view, replay, pause, speed and settings. Check directed effects at a second yaw and test indexed shapes at slow frame rates.
- Check the horizontal 승인 / 수정 / 거절 toggles. Tapping the active choice clears it. Check optional reasons and notes on each verdict. Confirm incompatible reasons and inactive notes are omitted from results. Verify navigation, filtering and reload.
- Press 1, 2 and 3 for 승인, 수정 and 거절 respectively. Use the left and right arrows to navigate. Verify that a repeated keydown, composition, modifiers, text editing, settings and open dialogs cannot change a vote. Number keys on the numeric keypad work with Num Lock enabled.
- Check autosave, selectable results below the copy button, manual copy when clipboard access fails, JSON download and separate JSON backup and restore. Storage failure must leave editing and export available. Tell the reviewer which checks were web-only.
- If the renderer's UI changes, update the private review integration in tools/review.py and tools/review together. Keep the engine, camera and particle data shared with the site.
