# Deliver an editable CapCut project to another Mac

Sol owns the transfer package. Finish saving and close the draft before copying it. Use one revision for the editable project, SRT and reference video.

## Collect the project

- Prefer the installed CapCut version's local editable project export with media included, when available. Keep its native file intact. If using a draft-folder copy, include the complete project, active timeline, subprojects, editable text, masks, keyframes and effects. Omit transient session locks and the sender's library index. A video export can serve as a visual reference only. [CapCut desktop project export](https://www.capcut.com/help/how-to-set-replaceable-material-clips)
- Walk the timeline's dependencies. Collect the authorized footage, audio, images, B-roll, overlays and masks at their editing quality. Include required LUTs, fonts and custom effects when redistribution is allowed. Preserve clip identity when different files share a basename. Materialize external symlinks and aliases. Original unmasked footage in an editable project is source media and subject to the user's sharing scope.
- Prefer CapCut's native project-relative media links. For a readable folder draft, check the selected timeline, mirrors and draft metadata as well as the top-level document. Collect external assets first. Where absolute sender paths remain, include a **tested** destination-aware restore step or precise CapCut relink instructions with a mapping to the packaged files. Never guess a proprietary path token, modify an opaque draft in place, or rely on the sender's home, volumes, caches, cloud session or shared project index.
- Document the producing CapCut/macOS versions and any legitimate receiver-installed resources or entitlements. If a required asset cannot travel, use an authorized equivalent and recheck the result, or identify the missing prerequisite and keep compatibility open.

## Assemble the transfer ZIP

Create a fresh folder named for the project and revision. Put the native project or complete draft in it, include all collected media, and add the final SRT and reference video. Write a short recipient README in the user's language with the exact open/import or copy-and-relink steps for the exported format, required versions and resources, and a known timecode for checking the result. For a folder restore, use the receiving installation's actual project location and a new project directory. Preserve existing drafts.

Record each payload file's package-relative path and SHA-256 in a manifest, including the README and any restore helper. The manifest excludes itself. Write the ZIP to a new, versioned path. The archive checksum covers the manifest too. Typical macOS commands, run with the actual delivery paths:

```sh
ditto -c -k --norsrc --keepParent "$package_dir" "$archive"
shasum -a 256 "$archive"
ditto -x -k "$archive" "$empty_restore_dir"
```

### Readable drafts with absolute path fields

If the native package or project-relative links already work, the recipient needs no helper. For a known JSON draft layout that still needs absolute paths, ship [restore_paths.py](../scripts/restore_paths.py) and a `path-map.json` next to it. In the **packaging copy** replace each verified absolute field with `film-flow:` followed by its target from the map. Preserve working native placeholders. A target is a file path relative to the copied draft, `@project` for the draft directory, or `@library` for its parent. Inspect mirrors, active and nested timelines, and embedded or opaque data for unresolved dependencies; this helper handles only declared JSON fields.

Example map for a draft with one remaining absolute video link:

```json
{
  "draft_content.json": [[["materials", "videos", 0, "path"], "media/A/shot.mov"]],
  "draft_meta_info.json": [
    [["draft_fold_path"], "@project"],
    [["draft_root_path"], "@library"]
  ]
}
```

For that branch the recipient README must specify Python 3.9+ and the actual new project path. Verify archive checksums before rebinding. With the newly copied draft in its final location and its editor closed, run `python3 restore_paths.py "/path/to/new/draft"`, then open it in CapCut. The helper checks bundled targets before changing any fields. For unsupported layouts or a receiver without Python, use a tested native export or CapCut relink procedure.

## Restore a folder draft in CapCut Desktop 9.9.0

This sequence opened a restored, editable project on macOS with CapCut Desktop 9.9.0. It applies to a delivery with a readable `draft/`, packaged media, a manifest, and a restore helper. Use the actual names from the delivery README.

1. Place the delivery ZIP and its matching `.sha256` file together. From that directory, run `shasum -a 256 -c "<archive>.zip.sha256"`. Extract the ZIP into a fresh directory. From the extracted package root, run `shasum -a 256 -c SHA256SUMS`. Resolve any mismatch before copying the draft. Rebinding changes project documents, so check the manifest first.
2. In CapCut Settings, find the current local project folder under **Save to**. Finish any open edit and quit CapCut. In the shell below, set `package` to the extracted folder containing the helper, `draft` to the directory name inside `draft/`, and `library` to the folder shown in Settings. Start with a freshly extracted draft whose links have not yet been rebound.

   ```sh
   package='/absolute/path/to/extracted-package'
   draft='draft-directory-from-the-package'
   library='/absolute/path/from-capcut-settings'
   test -d "$package/draft/$draft" && test -d "$library" &&
     mkdir "$library/$draft" &&
     ditto "$package/draft/$draft" "$library/$draft" &&
     python3 "$package/restore_paths.py" "$library/$draft"
   ```

   `mkdir` stops the copy if the destination already exists. Choose a fresh destination for each test. Run the helper in the draft's final location. If a known packaged clip is missing, extract the intact ZIP again and verify its manifest before retrying.
3. Relaunch CapCut and open the uniquely named project card in **Home**. In the tested version, opening `draft_info.json` directly only opened Home. If the card is absent, recheck the configured library and directory structure. Leave the shared library index and existing projects intact.
4. On a disposable copy, select the native title, change its wording, undo and compare its visible bounds to the same frame in the reference video. Scrub the frame before a protected subject reappears and the first visible frames. Toggle the protection layer to see the source detail and restore the layer before playback.
5. If dialogue is a separate SRT, set the playhead to timeline zero, import the file from **Text → Local captions**, and add it to the test timeline. Deselect the caption. At cue-in, inspect the last frame without text and the first with text. At cue-out, inspect the last frame with text and the first without it. Play the original speech across both boundaries. Record actual listening separately from meter activity. When a native title clips, calibrate its scale and position against the reference, create a new versioned ZIP and reopen a fresh extraction to verify the correction.

## Verify the delivered bytes

1. Restore the **actual ZIP** to a different absolute path using only the recipient README. Use a separate Mac or an isolated local profile/library that cannot fall back to the sender's source media. Never rename or disconnect the user's originals for a test. Verify the extracted manifest, and check that each timeline reference resolves to its intended bundled asset or a declared receiver prerequisite. Missing media, wrong same-name clips and undeclared external dependencies fail this check.
2. Open the restored project in CapCut. Confirm the correct active timeline and duration, play picture and sound, scrub a risky mask and both caption boundaries, and select an editable subtitle or effect. Compare those points with the included reference video and SRT. A ZIP integrity check alone cannot establish native editability.
3. In the delivery review record the package path and ZIP digest, manifest result, CapCut version, restore method, media-link and editor results, and remaining work. Report actual receiving-Mac evidence separately from a local relocation test. If a second Mac is unavailable, mark that check **NOT_RUN** and provide the recipient's verification steps. Missing required media or a failed restore keeps the package incomplete. Produce the package locally; sending or uploading it requires the user's authorization.

## v6

ACCEPTED 이후 Sol이 납품 전용 빈 폴더에 요청한 결과만 배치한다. `delivery_manifest.verify_delivery(root, state, paths, inventories, excluded_hashes, results)`에 승인된 상대 경로, ZIP 및 프로젝트 내부 파일별 SHA-256, 이전 비교본·중립 사본·임시 파일·매핑의 전체 제외 해시, 독립 확인 결과를 제공한다. 현재 쌍은 자동으로 제외한다. 경로 이탈, 링크, 중복 이름, 중첩 ZIP, 허용 목록 밖 파일, 이름만 바꾼 비교본과 변경된 후보는 거절한다. 성공한 반환값으로만 DELIVERED를 기록한다. 실제 Mac 복원, 수신 기기 재생과 청취는 각각 확인한 범위만 보고한다.
