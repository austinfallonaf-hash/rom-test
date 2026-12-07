# Project backup

Latest snapshot: **Command HUD alpha**. Translates Actions, Hunger, Stress and
Today's Menu. Coverage: 4,049 drafts, 1,489 UI entries, 299 choices and twenty-seven
captions in eleven resources. All 200 tests pass. See docs/command-hud-alpha.md.

The encrypted archive is split into ordered parts so each is below GitHub's file
limit. `robopon64-command-hud-alpha-2FB9C219.zip.gpg.parts.json` records the
ordered filenames, byte counts and hashes, plus the whole ciphertext identity.
The parts together contain the original/current ROMs, emulator, source catalogs,
tools/tests/docs/patches, historical/current runtime evidence, screenshot/input
dependencies and native saves. The exact-ROM emulator profile is included.

The archive contains **2,049 payload files**, verified by size and SHA-256. The
source suite passes all 200 tests, including after clean restoration.

The archive uses AES-256 and the existing recovery passphrase supplied in the project conversation. The passphrase, Git credentials, repository metadata, raw conversation PDF and duplicate historical ROM builds are excluded. Earlier ROMs can be rebuilt from the original and their included cumulative patches.

## Local checkout size

This workspace uses non-cone sparse checkout to keep the current and preceding
encrypted snapshots on disk. Older encrypted files remain available through Git and on
GitHub; they were omitted only after their working copies matched committed
blob IDs on the verified canonical remote. This omits historical redundant working ciphertext copies. Source, patches, original ROM and native saves stay
present. The historical snapshots listed below remain available through Git.

Current patterns (the stars are literal Git patterns):

```sh
git sparse-checkout set --no-cone --stdin <<'PATTERNS'
/*
!/backups/*
/backups/README.md
/backups/robopon64-challenge-banners-alpha-*
/backups/robopon64-command-hud-alpha-*
PATTERNS
```

For the next milestone, update the included backup slugs before staging new
parts. Keep current/preceding snapshots locally; changing these patterns does
not delete history or Git objects. A trial repository verified that the patterns
preserve source and ignored private assets, accept the next included backup and
reverse correctly. To retrieve one omitted file, use `git show HEAD:backups/FILENAME`
and redirect it to a new staging file. `git sparse-checkout disable` restores the
full tracked tree, requiring the omitted working copies' disk space again.
Git configuration is not archived in the private ZIP; these commands apply to
a Git checkout, not a plain restored source directory.

## Restore

Download every numbered part listed in the JSON index, the index itself and all
three checksum files from this directory. Keep their filenames intact. Verify and join in order:

```sh
sha256sum -c robopon64-command-hud-alpha-2FB9C219.zip.gpg.parts.sha256
cat robopon64-command-hud-alpha-2FB9C219.zip.gpg.part[0-9][0-9][0-9] > robopon64-command-hud-alpha-2FB9C219.zip.gpg
sha256sum -c robopon64-command-hud-alpha-2FB9C219.zip.gpg.sha256
gpg --output robopon64-command-hud-alpha-2FB9C219.zip --decrypt robopon64-command-hud-alpha-2FB9C219.zip.gpg
sha256sum -c robopon64-command-hud-alpha-2FB9C219.zip.sha256
```

Use a new staging directory to avoid overwriting an earlier decrypted copy.
A missing, damaged or out-of-order part fails the checksum checks. Each part
contains only ciphertext; it is not independently decryptable.

Enter the existing passphrase when prompted. From the latest source checkout, verify and restore into a new directory:

```sh
python tools/verify_backup.py /path/to/robopon64-command-hud-alpha-2FB9C219.zip
python -m tools.restore_backup /path/to/robopon64-command-hud-alpha-2FB9C219.zip /path/to/new-directory
```

Follow the restored `rom-test/RESTORE.md` and `RESUME.md`. `BACKUP_MANIFEST.json` records each payload's size and SHA-256. The restore tool preserves executable modes and the emulator library symlink, and refuses an existing destination.

Keep the latest verified restore tree and clear superseded generated test copies
under `/workspace/work/` when needed. Preserve old manifests and check extracted
files for changes before removing their test trees. Extra files must match
canonical copies; preserve unmatched files. A superseded decrypted staging
ZIP can be removed after its hash matches the recorded checksum. This retention
step prevents repeated recovery tests from filling the cloud workspace.

The default native EEPROM remains the verified day-2 file A with 500G, the entered player name and Merlin. It uses the current ROM's `2FB9C219` filename. Separate runtime checkpoints under `local/interface-copies-evidence/`, `local/inventory-overlays-evidence/`, `local/name-entry-evidence/`, `local/inventory-notices-evidence/`, `local/training-results-evidence/`, `local/ship-actions-evidence/`, `local/recall-rename-evidence/`, `local/evolution-interface-evidence/`, `local/parts-graphics-evidence/`, `local/save-file-graphics-evidence/`, `local/status-graphics-evidence/`, `local/facility-captions-evidence/`, `local/book-interface-evidence/`, `local/late-dialogue-evidence/`, `local/bot-book-evidence/`, `local/equipment-labels-evidence/`, `local/chore-dialogue-evidence/`, `local/minigame-guide-evidence/`, `local/bot-reactions-evidence/`, `local/bot-interaction-evidence/`, `local/bot-food-evidence/`, `local/roster-names-evidence/`, `local/sunny-blue-variants-evidence/`, `local/sunny-blue-finale-evidence/`, `local/sunny-blue-rematches-evidence/`, `local/land-blue-variants-evidence/`, `local/land-blue-story-evidence/`, `local/gold-blue-variants-evidence/`, `local/gold-blue-story-evidence/`, `local/roulette-variants-evidence/`, `local/roulette-story-evidence/`, `local/water-blue-story-evidence/`, `local/fire-blue-variants-evidence/`, `local/fire-blue-story-evidence/`, `local/battler-dome-evidence/`, `local/moon-blue-story-evidence/`, `local/blue-pass-evidence/`, `local/interface-headings-evidence/`, `local/battle-moves-evidence/`, `local/battle-hud-evidence/` and `local/simulator-evidence/` are test copies, identified by their notes; keep the immutable reference EEPROM intact.

The earlier shop snapshot `robopon64-progress-2026-11-05_135201-PST.zip.gpg` and bed/save snapshot `robopon64-progress-2026-11-05_012741-PST.zip.gpg` remain historical backups. They do not contain the reconstructed simulator milestone. Historical emulator states belong only to their exact ROMs.

The preceding simulator snapshot `robopon64-simulator-alpha-20B19F3D.zip.gpg` remains available with its original 421-file manifest.

The preceding battle HUD snapshot `robopon64-battle-hud-alpha-7A9FF097.zip.gpg` remains available with its original 441-file manifest.

The preceding battle moves snapshot `robopon64-battle-moves-alpha-79D7C6D9.zip.gpg` remains available with its original 459-file manifest.

The preceding interface headings snapshot `robopon64-interface-headings-alpha-212AB2AA.zip.gpg` remains available with its original 477-file manifest.

The preceding Blue Pass snapshot `robopon64-blue-pass-alpha-A1FA9CE0.zip.gpg` remains available with its original 488-file manifest.

The preceding Moon Blue story snapshot `robopon64-moon-blue-story-alpha-A6628793.zip.gpg` remains available with its original 499-file manifest.

The preceding Battler Dome snapshot `robopon64-battler-dome-alpha-93E5FFD1.zip.gpg` remains available with its original 510-file manifest.

The preceding Fire Blue story snapshot `robopon64-fire-blue-story-alpha-07EC747C.zip.gpg` remains available with its original 535-file manifest. Its opening state belongs only to that earlier ROM.

The preceding Fire Blue variants snapshot `robopon64-fire-blue-variants-alpha-9A031850.zip.gpg` remains available with its original 551-file manifest.

The preceding Water Blue story snapshot `robopon64-water-blue-story-alpha-2B41A32E.zip.gpg` remains available with its original 568-file manifest.

The preceding Roulette story snapshot `robopon64-roulette-story-alpha-353AEA96.zip.gpg` remains available with its original 585-file manifest.

The preceding Roulette variants snapshot `robopon64-roulette-variants-alpha-C87382BA.zip.gpg` remains available with its original 602-file manifest.

The preceding Gold Blue story snapshot `robopon64-gold-blue-story-alpha-166993B3.zip.gpg` remains available with its original 619-file manifest.

The preceding Gold Blue variants snapshot `robopon64-gold-blue-variants-alpha-90537926.zip.gpg` remains available with its original 636-file manifest.

The preceding Land Blue story snapshot `robopon64-land-blue-story-alpha-0838AE41.zip.gpg` remains available with its original 653-file manifest.

The preceding Land Blue variants snapshot `robopon64-land-blue-variants-alpha-85BA29DD.zip.gpg` remains available with its original 670-file manifest.

The preceding Sunny Blue rematches snapshot `robopon64-sunny-blue-rematches-alpha-B38C0083.zip.gpg` remains available with its original 687-file manifest.

The preceding Sunny Blue finale snapshot `robopon64-sunny-blue-finale-alpha-4FFCDEDA.zip.gpg` remains available with its original 704-file manifest.

The preceding Sunny Blue variants snapshot `robopon64-sunny-blue-variants-alpha-2E67F751.zip.gpg` remains available with its original 721-file manifest.

The preceding roster names snapshot `robopon64-roster-names-alpha-F386293C.zip.gpg` remains available with its original 743-file manifest.

The preceding bot food snapshot `robopon64-bot-food-alpha-DE539AAB.zip.gpg` remains available with its original 765-file manifest.

The preceding bot interaction snapshot `robopon64-bot-interaction-alpha-83F535F2.zip.gpg` remains available with its original 783-file manifest. Earlier single-file archives use their adjacent ciphertext and plaintext checksums directly.

The preceding bot reactions snapshot `robopon64-bot-reactions-alpha-84DFA87A.zip.gpg.parts.json` remains available with its two ciphertext parts and original 801-file manifest.

The preceding minigame guide snapshot `robopon64-minigame-guide-alpha-207D8DD0.zip.gpg.parts.json` remains available with both ciphertext parts and its original 822-file manifest.

The preceding chore dialogue snapshot `robopon64-chore-dialogue-alpha-40285335.zip.gpg.parts.json` remains available with both ciphertext parts and its original 840-file manifest.

The preceding equipment labels snapshot `robopon64-equipment-labels-alpha-89C91C55.zip.gpg.parts.json` remains available with both ciphertext parts and its original 865-file manifest.

The older bot-book snapshot `robopon64-bot-book-alpha-6AB9FC59.zip.gpg.parts.json` remains available with both ciphertext parts and its original 896-file manifest.

The older late-dialogue snapshot `robopon64-late-dialogue-alpha-DC99F55B.zip.gpg.parts.json` retains its original 933-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older book-interface snapshot `robopon64-book-interface-alpha-D85FAF7B.zip.gpg.parts.json` retains its original 964-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older facility-captions snapshot `robopon64-facility-captions-alpha-AD3B8484.zip.gpg.parts.json` retains its original 996-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older status-graphics snapshot `robopon64-status-graphics-alpha-5DF41F0A.zip.gpg.parts.json` retains its original 1,036-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older save-file-graphics snapshot `robopon64-save-file-graphics-alpha-F2D9DED6.zip.gpg.parts.json` retains its original 1,077-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older Parts snapshot `robopon64-parts-graphics-alpha-3616DA43.zip.gpg.parts.json` retains its original 1,120-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older evolution-interface snapshot `robopon64-evolution-interface-alpha-267BE64B.zip.gpg.parts.json` retains its original 1,156-file manifest; its ciphertext remains recoverable from Git/GitHub.

Thirty-nine older generated ROM working copies were independently reproduced byte-for-byte from manifest-verified committed BPS patches and original ROM, then removed (1,308,622,848 bytes). Original/current/preceding and unmatched builds remain. Historical patches and encrypted backups remain; see the generated-ROM ledger in local/recall-rename-evidence and reproduction command in RESUME.md.

The older Recall/Rename snapshot `robopon64-recall-rename-alpha-220E75A3.zip.gpg.parts.json` retains its original 1,200-file manifest; its ciphertext remains recoverable from Git/GitHub.

The older ship-actions snapshot `robopon64-ship-actions-alpha-A7CF0A90.zip.gpg.parts.json` retains its original 1,254-file manifest; its ciphertext remains recoverable from Git/GitHub.

The preceding training-results snapshot `robopon64-training-results-alpha-76C2393A.zip.gpg.parts.json` retains its original 1,310-file manifest; its ciphertext remains in Git/GitHub.

Four older generated ROM copies (Parts, evolution, Recall and ship-actions;
134,217,728 bytes) were verified against shipped manifests/committed BPS and
independent Flips rebuilds, then removed after the inventory restoration passed.
Original/current/preceding and unmatched prototypes remain; historical patches
and ciphertext remain. Their ledger is in local/inventory-notices-evidence.


The older inventory snapshot `robopon64-inventory-notices-alpha-3F3D7C0F.zip.gpg.parts.json` retains its original 1,347-file manifest, ciphertext remains in Git/GitHub. Latin name testing uses isolated runtime EEPROM copies under local/name-entry-evidence; no new-name persistence round trip is claimed. The normal reference/default remain day 2 File A.

The older Latin snapshot `robopon64-latin-name-entry-alpha-B5F92D35.zip.gpg.parts.json` retains its original 1,432-file manifest, ciphertext remains in Git/GitHub. Current chunks are 96 MiB, still below GitHub 100 MiB. The automated proof streams the verified ordered parts through GPG and verifies the exact ZIP; redundant generated copies are hash-checked before removal.

The older inventory-overlays snapshot `robopon64-inventory-overlays-alpha-B0E1E006.zip.gpg.parts.json` and its original 1,470-file manifest remain in Git/GitHub. Its working ciphertext is omitted after canonical/hash verification; generated restore cleanup follows verified recovery and preserved extras.

The older interface-copies snapshot `robopon64-interface-copies-alpha-09975ECB.zip.gpg.parts.json` and its original 1,520-file manifest remain in Git/GitHub; working ciphertext is omitted after canonical/hash verification. The older inventory-overlays snapshot remains in Git/GitHub; its superseded generated restore is cleaned only after source/canonical/manifest/extras checks and the current clean restore pass.

The older battle-cries snapshot `robopon64-battle-cries-alpha-6AB6A070.zip.gpg.parts.json` and its original 1,559-file manifest remain in Git/GitHub; working ciphertext is omitted after canonical/hash verification. Recovery staging may use /dev/shm to avoid filling workspace disk. Canonical private assets and final current/preceding restores stay under /workspace; verified temporary staging is removed after hash checks.

The older minigame-hud snapshot `robopon64-minigame-hud-alpha-1C2F9715.zip.gpg.parts.json` and its original 1,593-file manifest remain in Git/GitHub; working ciphertext is omitted after canonical/hash verification. Five preserved patch recipes reconstruct seven historical generated copies whose raw working copies were already removed after verified GB Link recovery; repeat the rebuild proof, not removal.

The older GB Link snapshot `robopon64-gb-link-panels-alpha-C0207496.zip.gpg.parts.json` retains its original 1,637-file manifest, ciphertext on canonical GitHub; superseded generated restore cleanup follows new recovery/source/canonical/extras verification. Previously listed seven generated copies are already removed; their preserved patch recipes remain in the latest archive and must still reproduce. Nine previews and nine old research ROMs are losslessly retained as gzip archives with SHA/recovery metadata in /workspace/work/recovery-manifests.

The older GB operations snapshot `robopon64-gb-operations-alpha-D9641364.zip.gpg.parts.json`
retains its 1,677-file manifest and ciphertext on canonical GitHub; superseded
generated restoration cleanup follows new recovery/source/canonical/extras checks.

The repository now uses standard promisor partial-clone storage. Historical source,
patches, refs and metadata stay local. Older ciphertext blobs are fetched on demand
from canonical GitHub; current/preceding parts remain present. The sanitized ledger
in local/collector-interface-evidence records verified remote object availability,
SHA-checked eviction and a real lazy fetch checked against the historical SHA-256.
This frees about 4 GiB of old Git ciphertext cache without rewriting history.

For a fresh space-limited source checkout, start with:

```sh
git clone --filter=blob:none --sparse --branch codex/verified-workspace-recovery \
  https://github.com/austinfallonaf-hash/rom-test NEWDIR
```

Then apply the non-cone patterns above inside NEWDIR before fetching archived
assets. An ordinary full checkout or sparse-checkout disable fetches all historical
ciphertext. Reading a specific historical blob through Git fetches it automatically;
verify its recorded ciphertext/part hashes before restoring.

The workspace's automatic comparison against its original base eagerly fetches
historical backup blobs even when Git attributes disable text diffs. A bounded
historical ciphertext cache therefore uses the standard Git alternate
/dev/shm/robopon-historical-git-cache (about 1.9 GiB); source, refs, metadata,
private assets and current/preceding ciphertext remain persistent. The RAM cache
contains only remotely backed, SHA-verified historical encrypted objects. Its
ledger is local/collector-interface-evidence/collector-git-ram-cache.json.
If tmpfs is reset, recreate the empty alternate directory before Git access:

```sh
mkdir -p /dev/shm/robopon-historical-git-cache/pack
```

Normal promisor retrieval can refill missing objects from canonical GitHub.
On a limited disk, move only SHA-verified historical ciphertext-only promisor
packs into the bounded RAM alternate before builds, preserving source/current/
preceding objects. Allow room for archive/decrypt/restore staging. Do not repeatedly
evict the cache during an active workspace diff; that triggers duplicate downloads.
Inactive incomplete fetch packs contain no committed objects and may be removed
after checking no process holds them. The encrypted recovery ZIP excludes Git
metadata; restored private assets do not depend on this cache.

The older Collector snapshot `robopon64-collector-interface-alpha-39B0D972.zip.gpg.parts.json`
retains its 1,726-file manifest and ciphertext on canonical GitHub; generated
restoration cleanup follows new recovery/source/canonical/extras verification.

The older detail-panel snapshot `robopon64-detail-panels-alpha-308B6A7D.zip.gpg.parts.json`
retains its 1,764-file manifest and ciphertext on canonical GitHub; generated
restore cleanup follows new recovery/source/canonical/extras verification.

The older credits snapshot `robopon64-credits-alpha-B29C7F33.zip.gpg.parts.json`
retains its 1,799-file manifest/ciphertext in canonical GitHub history; generated
restore cleanup follows new source/canonical/extras/recovery verification.

Recommended first command for this configured Cloud checkout on resume:

```sh
python -m tools.restore_git_cache
```

The helper recreates the alternate after a tmpfs reset, uses the private ledgers
included in the encrypted archive to fetch missing historical ciphertext directly
into RAM, and verifies all recorded SHA-256 identities. It keeps HEAD/refs/index,
working files and complete packs intact, and removes only inactive unindexed
fetch temp files after checking Git processes. Missing RAM can otherwise cause
the automatic viewer to refill persistent disk before work starts. Requests are
bounded by available RAM and 2,400 MiB. A plain asset restore/source clone without
this alternate skips the step. This does not change Git history/configuration.

The older ending-rewards snapshot `robopon64-ending-rewards-alpha-F11CB4DD.zip.gpg.parts.json`
retains its 1,838-file manifest/ciphertext in canonical GitHub history; generated
restore cleanup follows new source/canonical/extras/recovery verification.

The older power-caption snapshot `robopon64-power-caption-alpha-09A725AA.zip.gpg.parts.json`
retains its 1,882-file manifest/ciphertext in canonical GitHub history; generated
restore cleanup follows new source/canonical/extras/recovery verification.

The older title-options snapshot `robopon64-title-options-alpha-CD21BFE0.zip.gpg.parts.json`
retains its 1,930-file manifest/ciphertext in canonical GitHub history; generated
restore cleanup follows new source/canonical/extras/recovery verification.

The preceding challenge-banners snapshot `robopon64-challenge-banners-alpha-1711D02B.zip.gpg.parts.json`
retains 1,991 payload files, three local ciphertext parts and verified restoration.

The current resume ledger is local/command-hud-evidence/git-ram-cache.json, with 28
historical ciphertext identities. It references the unchanged collector canonical
ledger. Cache compaction split a 39-ciphertext-only pack into 36 persistent objects
and 3 verified older objects in RAM, freeing 215938862 persistent bytes. Source,
refs/index and current snapshots stayed persistent. Both partitions were checked
independently before the redundant full RAM staging pack was removed. The helper
rechecked all 28 hashes with zero fetches and keeps the existing 2,400MiB bound.
