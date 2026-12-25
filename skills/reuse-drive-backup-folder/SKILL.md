---
name: reuse-drive-backup-folder
description: "Set up or verify Google Drive backups for a new OpenDoers app, or reconcile duplicate publisher folders so each app writes under the same private parent ID per account."
metadata:
  category: Data ownership
---

# Reuse a Google Drive backup folder

## Inputs

Identify the account, the apps, their visible Drive writers and how each finds existing data. For OpenDoers use `My Drive / OpenDoers / <app>`. Preserve established folder names. The goal is one private publisher folder per account with separate app folders. Leave local downloads and hidden app data alone. Distinguish design, fixture testing and authorized changes to a live Drive.

## Procedure

1. **Identify the parent.** Trace the OAuth project, granted scopes, private markers, folder IDs and required parent chain for each app. With `drive.file`, a sibling app's folder can be invisible. An empty search, a matching name or another app's private marker cannot prove which parent to use. An ID alone grants no access.

   With Google Picker, enable the Picker API in each participating OAuth project. After selection, use the original account's grant to list untrashed folders of the expected name with `'root' in parents`. Require one matching private, owned folder and compare its ID with the returned ID. A separate `files.get('root')` can fail under `drive.file` even when this check succeeds. If the list itself fails or is incomplete, pause the write and retry verification without creating a folder.

2. **Connect a new app.** Reuse the verified account-specific parent. If the app cannot see it, offer an explicit folder selection such as Google Picker with file-specific access. Explain which folder to select. Offer creation only for a confirmed first setup without an existing parent. Cancellation, unavailable selection, ambiguous results or lost access must leave work pending locally without silently creating a second tree. Keep credentials and stored IDs separate per app and account. Never embed a personal ID in a build or widen scopes to solve discovery.
3. **Protect each write.** Verify the selected parent is a real, untrashed, private folder owned by the active user directly under My Drive. Resolve just this app's child by stable identity. Check its owner, privacy and parent, then confine all visible writers to that subtree. Keep the publisher folder and siblings out of app deletion. Serialize first writes, recheck after creation or a lost reply and stop on competing IDs. Preserve the binding across restarts. On account changes or revoked access, revalidate before writing.
4. **For an authorized consolidation**, require an independent owner view with full visibility before moving or cleaning up. List all pages of direct children. Even a fully paginated app query or filtered search can omit files. Check ownership, sharing and active writers. Keep the parent required by the stricter client. First simulate the move for the other client, including a hidden parent. If both require their own parent, resolve access before moving anything. Stop on collisions, incomplete visibility or uncertain ownership. Recheck the source and target, move only the intact app folder by ID and retain its original parent for rollback. Compare child IDs, sizes and sharing afterward. Leave the old parent alone unless cleanup is authorized and a fresh complete owner listing proves it empty. Use recoverable Trash for approved cleanup.
5. **Recheck after selection.** A user can spend minutes in the picker. Verify the returning account and compare the pending write's folder IDs and file versions with a fresh inventory. If a backup folder was replaced while the picker was open, stop and reload even when the publisher ID still matches. Pause background work silently. Make explicit reauthorization reachable from the screen where access is needed, including before unlock if restoring an encrypted journal requires it.
6. **Test the next write.** Use fictional records in an isolated account or fixture with separate visibility per app. Start with one app, add another, restart, write again and reopen the backups. Test reversed setup order, concurrent setup, canceled selection, wrong account, shared or trashed parents, revoked access after a password change, account recreation and a lost response. Check both app views against an independent full inventory. A successful upload can still land under a duplicate parent.

## Verdict

Report placement and subsequent writes separately. Pass placement when the expected distinct app folders have the same verified parent ID, no duplicate publisher folder remains and existing contents remain intact. Pass repeat use when the next backups stay in those folders and reopen without touching siblings. Fail on a second tree, wrong destination or unsafe write. Mark missing coverage unverified. Label simulations separately from live observations. Keep real identifiers, credentials and file contents out of reports and fixtures.

## Example

In a fixture, app A writes under `OpenDoers` with ID `P`. App B sees no matching folder and creates `Q` with the same name. Both uploads succeed and placement fails. On a fresh run B asks the user to select the existing folder. Canceling writes nothing. After selection, A and B retain distinct children of `P` through restart and another backup. An independent listing finds only `P`, and each app reopens its own data.
