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

## Verify before handing off

- Include only this batch. On revisions include every pending variant in that series. Preserve numbers across gaps in the list, search and copied text. Use recipe names as save keys under the batch ID.
- Open the saved HTML offline in Chrome at phone and desktop widths. Check the first cast, repeat and disappearance in synchronized 4-view. Verify the caster, front, diagonal and overhead views. Test Free, Orbit, 3-view, replay, pause, speed and settings. Check directed effects at a second yaw and test indexed shapes at slow frame rates.
- Check the horizontal 승인 / 수정 / 거절 toggles. Tapping the active choice clears it. Show the note box only for 수정 or 거절. Hide and preserve notes for other states and omit them from copied text. Verify navigation, filtering and reload.
- Check autosave, selectable results below the copy button, manual copy when clipboard access fails, TXT download and JSON backup and restore. Storage failure must leave editing and export available. Tell the reviewer which checks were web-only.
- If the renderer's UI changes, update the private review integration in tools/review.py and tools/review together. Keep the engine, camera and particle data shared with the site.
