---
name: reuse-drive-backup-folder
description: "Set up or verify Google Drive backups for a new OpenDoers app, or reconcile duplicate publisher folders so each app writes under the same private parent ID per account."
metadata:
  category: Data ownership
---

# Reuse a Google Drive backup folder

## Inputs

Identify the account, apps, visible Drive writers and how each finds existing data. Aim for one private publisher folder per account with separate app folders. For OpenDoers use `My Drive / OpenDoers / <app>`. Preserve established folder names. Leave local downloads and hidden app data alone. Distinguish design, fixture tests and authorized live changes.

## Procedure

1. **Identify the parent.** Trace each app’s OAuth project, granted scopes, private markers, folder IDs and required parent chain. With `drive.file`, a sibling app’s folder can be invisible. An empty search, matching name or another app’s private marker cannot identify the parent reliably. IDs alone grant no access.

   For Google Picker, enable the Picker API in each participating OAuth project. After selection, use the original account’s grant to list untrashed folders with the expected name and `'root' in parents`. Require one private, owned match and compare its ID with the ID Picker returned. A separate `files.get('root')` can fail under `drive.file` despite a valid match. On a failed or incomplete listing, pause writes and retry verification without creating a folder.

2. **Connect a new app.** Reuse the account’s verified parent. If invisible, offer explicit selection with file-specific access, such as Google Picker. Explain which folder to select. Offer creation only on confirmed first setup without an existing parent. On cancellation, unavailable selection, ambiguity or lost access, keep work pending locally. Never silently create a second tree. Separate credentials and stored IDs by app and account. Never embed personal IDs in builds or widen scopes for discovery.
3. **Protect each write.** Verify the selected parent is a real, untrashed, private folder owned by the active user directly under My Drive. Resolve only this app’s child by stable identity. Check its owner, privacy and parent. Confine all visible writers to its subtree. Exclude the publisher folder and siblings from app deletion. Serialize first writes, recheck after creation or a lost reply and stop on competing IDs. Preserve bindings across restarts. Revalidate before writing after account changes or revoked access.
4. **Consolidate only with authorization.**
   - Before moving or cleaning up, require independent, full owner visibility. List every page of direct children. Even fully paginated app queries or filtered searches can omit files. Check ownership, sharing and active writers.
   - Keep the stricter client’s parent. Simulate the move for the other client first, including a hidden parent. If each client requires its own parent, resolve access before moving anything. Stop on collisions, incomplete visibility or uncertain ownership.
   - Recheck source and target. Move only the intact app folder by ID. Retain its original parent for rollback. Compare child IDs, sizes and sharing afterward. Leave the old parent alone unless cleanup is authorized and a fresh, complete owner listing proves it empty. Use recoverable Trash for approved cleanup.
5. **Recheck after selection.** The picker can stay open for minutes. Verify the returning account. Compare the pending write’s folder IDs and file versions against a fresh inventory. If a backup folder was replaced during selection, stop and reload even if the publisher ID matches. Pause background work silently. Make explicit reauthorization reachable from the screen where access is needed, including before unlock if encrypted journal recovery requires it.
6. **Test the next write.** Use fictional records in an isolated account or fixture with separate visibility per app. Start one app, add another, restart, write again and reopen backups. Test reversed and concurrent setup, canceled selection, wrong account, shared or trashed parents, revoked access after a password change, account recreation and lost replies. Compare both app views with an independent full inventory. Successful uploads can still land under duplicate parents.

## Verdict

Report two results separately.

- **Placement** passes when distinct expected app folders share one verified parent ID, no duplicate publisher folder remains and existing contents stay intact.
- **Repeat use** passes when subsequent backups stay in those folders and reopen without touching siblings.

Fail on a second tree, wrong destination or unsafe write. Mark missing coverage unverified. Separate simulations from live observations. Omit real identifiers, credentials and file contents from reports and fixtures.

## Example

In a fixture, app A writes under `OpenDoers` with ID `P`. B sees no match and creates `Q` with the same name. Both uploads succeed. Placement fails.

On a fresh run B asks the user to select the existing folder. Canceling writes nothing. After selection, A and B retain distinct children of `P` through restart and another backup. An independent listing finds only `P`. Each app reopens its own data.
