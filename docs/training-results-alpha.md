# Training and chore results alpha

This batch adds **34 result messages and labels** for chores, training, practice
battles and the ghost challenge. Coverage reaches **4,049 native records, 956 UI
strings, 299 choice blocks and twelve bitmap captions in four resources**. This
remains a partial English draft; other UI/gameplay branches are unfinished.

## Translation and layout

Results distinguish success/failure, small versus ordinary stress changes, a full
belly versus increased hunger, Bit Chip conversion, Doc's Medal rewards, Pearlton
fuel, item rewards/full inventory, individual stat gains and overall power.
Five duplicate training labels retain Stretch, Jump, Aim, Catch and Cross.
Practice results retain the warning that real enemies are tougher and encourage
more training. The ghost's victory warning, ten-Medal reward and defeat taunt
keep their original pages and parameterized controls.

Names and quantities stay in printf order. Item/activity/stat names reserve a
full sixteen-cell line; bot names reserve eleven. Each decimal quantity reserves
eleven cells, covering the entire signed 32-bit range. Results use up to three
sixteen-cell lines per page. Numeric/stat gains and long names get separate
lines. The compact Hunger/Stress +/- a bit lines preserve the direction and
small magnitude without exceeding the original three-line page. All text fits
its original guarded NUL-terminated allocation; no pointer/layout change or new
ROM storage is needed. HP/EP strings that already read in Latin letters remain.

| Offset | Original | English (`/` line break, `//` page break) |
| --- | --- | --- |
| 0x103c18 | %sに / せいこうした！ | %s / Succeeded! |
| 0x103c38 |  // %sは / ストレスが　チョットたまった |  // %s / Stress / rose a little. |
| 0x103c74 |  // %dビットチップになった！ |  // Became / %d / Bit Chips! |
| 0x103ca4 |  // はかせから　メダルを%dまい / もらった！ |  // Doc gave you / %d / Medals! |
| 0x103cd8 | パールトン | Pearlton |
| 0x103ce4 |  // %sを　てにいれた！ |  // Got: / %s |
| 0x103d04 |  // %dパールトンを　てにいれた！ |  // Got %d / Pearlton! |
| 0x103d30 |  // %sを　てにいれた… / しかし、もう　もてないみたいだ… |  // Found: / %s / Can't hold more. |
| 0x103d74 | %sに / しっぱいした… // %sは / ストレスが　たまった！ | %s / Failed... // %s / Stress rose! |
| 0x103dc8 | %sは / おなかが　いっぱいになった | %s's / belly is full! |
| 0x103e00 |  // ストレスが　へった |  // Stress fell. |
| 0x103e20 |  // ストレスが　チョットへった |  // Stress fell / a little. |
| 0x103e48 |  // ストレスが　チョットたまった |  // Stress rose / a little. |
| 0x103e74 |  // ストレスが　たまった |  // Stress rose. |
| 0x103ea0 | こうげきりょく | Attack |
| 0x103eb0 | ぼうぎょりょく | Defense |
| 0x103ec0 | すばやさ | Speed |
| 0x103ecc |  // %sが　%dあがった！ |  // %s / rose by / %d. |
| 0x103ef8 |  // \O333そうごうりょくが　あがった！ |  // \O333Overall power / increased! |
| 0x103f28 | %sは / ストレスが　へった！ | %s / Stress fell! |
| 0x1045e8 | のばしてポン！ | Stretch |
| 0x1045f8 | ジャンプでポン！ | Jump |
| 0x10460c | ねらってポン！ | Aim |
| 0x10461c | キャッチでポン！ | Catch |
| 0x104630 | わたってポン！ | Cross |
| 0x104650 | %sに / せいこうした！ //  | %s / Succeeded! //  |
| 0x104674 | %sは / おなかが　チョットすいた / ストレスが　チョットへった //  | %s / Hunger + a bit. / Stress - a bit. //  |
| 0x1046d0 | %sが　%dあがった！ | %s / rose by / %d. |
| 0x1046f8 |  // %sを　てにいれた！ |  // Got: / %s |
| 0x104718 | %sに / しっぱいした…… // %sは / おなかが チョットすいた / ストレスが　チョットたまった | %s / Failed... // %s / Hunger + a bit. / Stress + a bit. |
| 0x1047a4 | じっさいの　てきは / もっと　てごわいぞ！ / もっとロボポンを　きたえよう！ | Real foes are / tougher! / Train your bots. |
| 0x1047f0 | もっとロボポンを　きたえて / さいど　チャレンジだ！ | Train your bots, / then try again! |
| 0x104824 | ロボポンを / そまつに　あつかったら / また　あらわれるぞ〜 // \O331おばけロボポンの / たいじに　せいこうした！ // \O026メダルを１０まい　てにいれた！ | Mistreat bots / and I'll return! // \O331Ghost Robopon / defeated! // \O026Got 10 Medals! |
| 0x1048c0 | おまえ　ごときに / たおされる　わけがな〜い！ // \O332おばけロボポンの / たいじに　しっぱいした…… | You can't defeat / me! // \O332Ghost Robopon / wasn't defeated. |

## Parameterized O control

The UI source contains literal backslash-O plus three decimal digits. Original
ROM code classifies O as a parameterized control, maps it to native command
2009, copies exactly three characters into a terminated temporary string and
parses its decimal argument. The native handler consumes the argument and takes
a command path without drawing a glyph. For 333 it queues request 33 with 127;
331/332 queue 31/32, while026 takes the below 300 direct-call path. The queue
consumer calls 800614C4 and clears the queued request. This identifies the
parameter/nonprinting behavior needed for preservation; no audible effect is
claimed from the dummy-audio runtime.

The host-side UI validator now recognizes O plus three decimal digits. It must
retain every argument and order relative to page, color and player-name controls;
it contributes zero visible cells. Unknown/malformed controls, injection, removal,
argument changes, duplicates and moving across page/color anchors are rejected.
Three focused tests cover those failures, a full-width line and multiple controls
on successive pages. The separate native dialogue codec is unchanged. No game
parser, command handler, request consumer, sound table or executable is patched.

| Original ROM span | Evidence |
| --- | --- |
| 0x46170–0x46188 | O classified as parameterized |
| 0x462D4–0x462EC | O maps to 2009 |
| 0x42700–0x427AC | Exactly three decimal argument bytes consumed |
| 0x468F8–0x46998 | Native parameter consumption and request dispatch |
| 0x44948–0x44994 | Queue consumer and reset |

The private o-control-code.json records exact original bytes/hashes and all four
ASCII/native command pairs. Disassembly uses runtime address ROM+0x7FFFF400.
verify_actual.py proves every cited span remains original and the power message
retains its L/O333/C004 prefix. Builder guards verify the full source/target
control streams, including both ghost-victory O controls in page order.

## Native validation and limits

The exact release ROM cold-boots from an isolated reference EEPROM copy.
File A retains day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. The simulator assigns Merlin to both teams and enters a
native practice fight. After defeat, the new message at 0x1047F0 reads Train
your bots, / then try again! on two lines within the original window. A dismisses
it and returns to the ship. The post-practice profile retains the original stats,
Charm and Fire v1. Only this new result slot is observed; the other 33 entries,
including chore/training/ghost results and O controls, remain build/code-validated.
Normal exit leaves reference/default/runtime EEPROM hashes unchanged. No in-game
save or savestate is used; no earlier-ROM state is loaded. Audio is dummy.

coverage.json distinguishes observed new slots from build-only entries. Native
result checks do not establish all minigames, item/quantity extremes, full
inventory, ghost variants, audible effects or hardware behavior. Other doctor/
Collector, committed rename and successful evolution retain their earlier limits.
Saved player name グリアああ and the Merlin nickname remain existing save data.

## Build and preservation

Only the 34 original text allocations differ from ship-actions-alpha. Every
other ROM byte remains identical: all 922 previous UI entries, 4,049 native
records, 299 choices, four graphics programs/owners, 107 layout guards, all 184
Book allocations and final 64 FF bytes. The previous ROM/BPS reproduce exactly
with current tools and the old catalog. All **167 tests** pass in source and
clean restoration. Floating IPS independently reproduces the ROM; read-only
chksum64 agrees with CIC-6102 CRC1/CRC2 **603D64ED 4BB35E71**.

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/training-results-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-layout.json \
  --graphics translation/parts-graphics.json --update-checksum --validate-moves \
  --output local/training-results-alpha.z64 --patch local/training-results-alpha.bps
```

Apply releases/training-results-alpha.bps directly to the exact Japanese original.
ROM size remains 32 MiB. MD5: `76C2393AD4BDC80C716C8BF11E9D49D4`.
SHA-256: `23f728268afd2f6a5a5abf64f3381ad8108a99568a5cab8dfb9528251f23b55b`.

## Recovery and next work

The AES-256 snapshot verifies **1,310 payload files** through a fresh
restore: source/payload hashes, modes, emulator library symlink, native saves/
evidence, all six regenerated exact-ROM profile files and encrypted part/index/
checksum identities. Existing passphrase stays outside Git. Both ordered parts,
the index and all three checksum files are required. Current and preceding
ship-actions snapshots and verified restores are retained.

The older 1,200-file Recall restore/cipher is reverified against its manifest,
source and canonical private assets; 38 generated extras are preserved before
removing its generated tree after this clean restore passes. Sparse omission of
its committed cipher working copies frees 149,635,402 bytes. All history remains
in Git/GitHub. Historical generated ROMs may need regeneration from their shipped
BPS; RESUME.md gives the command. Original/reference assets remain intact.

Two generated, uncommitted test ROM copies (64 MiB total) reproduce byte-for-byte
from the archived catalog prefixes and recorded entry overrides. Their recipe,
target and generated BPS hashes are retained in transient-build-retention.json.
Remove only these verified work-directory copies after the new clean restore
passes; original/current/preceding canonical ROMs remain.

Next: audit remaining ship/service/name-entry UI, including actual starts at
0x104524, 0x104538, 0x104550, 0x10459C. Raw string scans can include binary prefixes;
the harvest question at 0x1041B0 was already translated and stays exact.
