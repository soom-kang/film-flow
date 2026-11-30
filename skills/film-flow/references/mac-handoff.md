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

## Verify the delivered bytes

1. Restore the **actual ZIP** to a different absolute path using only the recipient README. Use a separate Mac or an isolated local profile/library that cannot fall back to the sender's source media. Never rename or disconnect the user's originals for a test. Verify the extracted manifest, and check that each timeline reference resolves to its intended bundled asset or a declared receiver prerequisite. Missing media, wrong same-name clips and undeclared external dependencies fail this check.
2. Open the restored project in CapCut. Confirm the correct active timeline and duration, play picture and sound, scrub a risky mask and both caption boundaries, and select an editable subtitle or effect. Compare those points with the included reference video and SRT. A ZIP integrity check alone cannot establish native editability.
3. In the delivery review record the package path and ZIP digest, manifest result, CapCut version, restore method, media-link and editor results, and remaining work. Report actual receiving-Mac evidence separately from a local relocation test. If a second Mac is unavailable, mark that check **NOT_RUN** and provide the recipient's verification steps. Missing required media or a failed restore keeps the package incomplete. Produce the package locally; sending or uploading it requires the user's authorization.
