# Project Safety And Recovery Standard

Version: **1.0.0**. Effective: **2026-12-28**. Authority: **sgwoods/public**.

This is the shared baseline for secrets, durable project state and recoverable operation across the owner's projects. The central repository owns this generic policy and the [adoption template](PROJECT-SAFETY-AND-RECOVERY-TEMPLATE.md). Each project owns its implementation, private evidence and unresolved work. Publishing the standard does not establish compliance for any project.

## Authority And Adoption

Apply this standard alongside the project's instructions and existing approval boundaries. Stricter local protections still apply. Adopting this policy does not authorize credential rotation, history rewriting, visibility/sharing changes, deployment or new scheduled services beyond the owner's existing authorization.

Link the project's normal entry point and agent instructions to this document, and record the reviewed version plus its exact central Git commit in an adoption record. Use a commit-pinned link for that reviewed edition and a separate link to the latest edition. Review later revisions before updating the project's adopted version; do not execute downloaded policy or treat a link as automatic rollout.

All requirement IDs below are stable. Use semantic versions: clarify without changing obligations in a patch, add compatible obligations in a minor release, and use a major release for incompatible obligations. Keep earlier editions reachable in Git history and record migration work privately.

## Public And Private Boundaries

Only generic rules, empty templates and approved public information belong in this repository. Keep project-specific credential inventories, vault item references, private endpoints/paths, recovery locations, detailed scan findings, access reviews and restore receipts in approved private repositories or secret stores. A public project may link its public instructions to this standard while retaining its operational evidence in separate private storage.

Secret values, private recovery identities, session cookies and reusable authorization material never belong in Git, public reports, application bundles, screenshots, chat or ordinary logs. Private GitHub is access-controlled storage, not permission to commit credentials or a substitute for independent encryption. Existing publication allowlists remain unchanged; policy adoption does not authorize public discovery of private projects or their security status.

## S1. Inventory Authority, Credentials And Required State

Maintain a value-free private inventory naming each required credential's purpose, owner, scope/environment, authoritative secret store, runtime consumer and renewal, revocation or reauthorization procedure. Mark optional and required settings explicitly. A helper's candidate list is not a complete inventory.

Also inventory code, locked dependencies, original evidence, structured records/history, decisions, browser-only state, databases, uploaded objects, service configuration and ignored/external files. Assign each an authoritative location, backup path, retention rule and restore procedure. Identify exclusions and consistency requirements. Ignored files and cloud-synced folders are not assumed backed up; a code clone does not restore external state.

## S2. Persist Runtime Credentials With Restricted Access

Use the OS secret store or another approved secret manager for long-lived runtime credentials. Document how the intended service identity accesses them after restart and how rotating tokens are persisted before subsequent use. Treat expired authorization, a locked store and renewed user consent as explicit operational states. Do not introduce an unapproved plaintext fallback or reuse another application's credentials.

Where a local credential file is necessary, keep it outside public artifacts, exclude it from Git and restrict it to its intended owner. On POSIX systems the normal baseline is `0600` for credential files and `0700` for private credential/restore directories, with restrictive creation permissions such as `umask 077`. Check ownership, parent access, ACLs and symlink handling where applicable; mode bits alone are not a complete access review. Document equivalent controls on other systems and justified exceptions privately.

Provide repeatable presence and permission checks that report status without values. Avoid putting secrets in process arguments, shell history, debug traces or exported diagnostic output. Frontend code may receive only intentionally public configuration, never privileged credentials. Verify persistence through an actual restart and renewal where applicable; a Keychain item existing does not prove that the service can use it.

## S3. Check Exposure And Record Coverage Honestly

Review relevant current content, reachable Git history/branches, ignored runtime material, build artifacts, logs, browser/session captures and sharing boundaries using redacted tools. Verify remote identity and intended visibility before publishing. Record the exact scan scope, tool/version, time, exclusions, errors and unavailable provider protections privately. Review and explain exceptions without including raw matches in reports.

Use existing private monitoring and supported pre-commit, CI or push protection where appropriate; do not create competing inventories or scanners. Scheduled monitoring is periodic, not continuous. An ignored file, clean path check or unavailable security API does not establish a clean historical scan. Missing/failed coverage is unknown, never zero findings. No scan proves that a secret has never leaked.

If exposure is found, stop reproducing the value, keep redacted evidence private and follow the project's authorized containment/revocation process. Removing the current file alone does not invalidate exposed credentials or remove historical copies. Obtain any required owner decision before rotation, history rewriting or access changes; continue unaffected authorized work.

## S4. Save Reviewed Code And Durable Knowledge To GitHub

Keep code, lockfiles, safe configuration templates, schemas, setup scripts, decisions and recovery instructions in the correct GitHub repository. Verify its identity, visibility and relevant access before a push containing sensitive material. Review exact changed/staged paths and preserve unrelated work; do not use a blanket add of ignored or external state.

Sensitive application records and original evidence may be versioned only in approved private repositories under the project's retention policy. Credentials remain in secret storage. Large or external data needs its own versioned backup and manifest. Record the exact pushed checkpoint and read it back; local commits, a clean working tree and a conversation are not substitutes for verified remote persistence.

## S5. Maintain Independent Encrypted Recovery Copies

Back up required state to an approved destination independent of the working machine, using established encryption tools and reviewed configuration. Document the destination's failure domain: an attached disk, offsite storage and a separate provider protect against different losses. Choose coverage appropriate to the project and mark unverified offsite protection explicitly.

Keep the private recovery identity separately in the owner's password manager, with documented account recovery/emergency access. Exclude it from Git and from the backup it unlocks. Prefer reauthorization instructions for runtime credentials; include credential files only through a specifically approved encrypted recovery lane, never a general data export or plaintext repository backup.

Preserve exact checkpoint manifests, original bytes/history and consistent database/object exports. Verify destination access, uploaded size and checksums; a restricted parent does not prove every child or linked object is restricted. Retain prior good versions under a deliberate retention policy. Mark assisted uploads separately from installed, observed automation.

## S6. Prove Recovery Using Independently Retrieved Material

Download or read back the actual stored backup and verify its ciphertext hash. Retrieve the identity from the password manager separately from the original local identity or Keychain. Validate the intended recipient without exposing the identity, then decrypt into a new owner-private restore directory. Do not overwrite the live project or restore into production as a test.

Inspect archive provenance and members before extraction or execution. Verify the exact checkpoint, per-file hashes, Git integrity, retained history and required database/object relationships. Run relevant locked-dependency and application checks in isolation. A successful decryption, login page or code clone alone does not prove a complete application restore.

Save a non-secret private receipt with checkpoint, backup identity, time, key provenance, retrieval context, verification results, exclusions and remaining gates. Distinguish these levels explicitly:

| Evidence | What it establishes |
| --- | --- |
| Existing local file or OS secret-store key decrypts | The local identity works with that archive |
| Attachment retrieved from an existing vault session decrypts | That vault attachment is usable for that archive |
| Fresh-device/new-login vault retrieval and isolated restore succeed | The tested independent account/device recovery path works |

Do not promote one level to another without evidence. Receipts postdate their frozen checkpoints. A project's backup does not implicitly cover sibling projects, hosted authentication/platform state, account MFA/recovery or a full-machine backup. Document new-machine service installation and provider reauthorization separately.

## S7. Operate Reliably And Expose Failures

Where unattended operation is required, use documented native services or approved schedulers that run independently of an assistant conversation. Serialize conflicting writers, save state atomically, preserve last-good data on failure and use bounded retry behavior. Test restart, credential renewal and missed-run/failure reporting within the project's scope.

Track local save, remote push, successful source retrieval, underlying source freshness, encrypted upload, actual restore, independent key retrieval and monitoring coverage separately. Do not collapse them into one green status. A monitor on the failed machine cannot alone establish off-machine failure notification.

Each project must choose an owner, acceptable data-loss window, recovery-time target, backup schedule, retention, restore-drill cadence and alert destination. Mark proposals/unset targets as open. Do not invent an operating guarantee or install a scheduler merely by adopting this policy.

## S8. Keep Dated Adoption And Exceptions

Use the [adoption template](PROJECT-SAFETY-AND-RECOVERY-TEMPLATE.md) in the appropriate private location. For each requirement record scope, status, dated evidence, owner and next action. Allowed statuses are **verified**, **open**, **unknown** and **not applicable**; not applicable needs a reason. Verification covers only the named scope and time. Keep expired evidence and historical receipts distinguishable from current results.

Record the reviewed standard version/commit, exceptions, outstanding owner steps and rollout state privately. Do not publish a registry of private projects or their gaps. Reference adoption from normal project/agent entry points so future work uses the same baseline. Keep project-specific runbooks authoritative for implementation details rather than copying and diverging the shared rules.

Recheck affected evidence after material credential/store, sharing, backup-format, scheduler, schema or recovery changes, and at the project's chosen cadence. A policy link is adoption of guidance, not proof that every requirement is implemented.

## Related Guidance

- [Public operating model](PUBLIC-OPERATING-MODEL.md)
- [Repository persistence inventory](REPOSITORY-PERSISTENCE.md)
- [Project state and recovery](PROJECT-STATE-AND-RECOVERY.md)
- [Adoption record template and reusable prompt](PROJECT-SAFETY-AND-RECOVERY-TEMPLATE.md)
