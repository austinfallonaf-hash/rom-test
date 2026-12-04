# Battle cries alpha

Adds **165 battle cries** in 55 three-variant sets. The cumulative partial draft
now covers **4,049 native records, 1,244 UI entries, 299 choice blocks and twelve
bitmap captions** in four resources. The Latin keyboard/defaults are preserved.
The whole-game UI/image inventory, language editing and gameplay QA remain open.

## Source and wording

The bank occupies ROM 0xC520C..0xC603A, with 165 fixed 22-byte slots. All source
strings are NUL terminated with zero padding. Each translation uses at most ten
visible ASCII cells and fits its original source+NUL allocation. The builder
writes within that allocation; the rest of each 22-byte slot remains original.
Short phrases preserve the combat call's intent. Catchphrases such as pu, meow,
zozo and aru remain distinctive. Mind/Art/Body preserves the three-part martial
arts phrase. Speaker identities and voices need review in their actual scenes;
set numbers below represent storage order, not named character assignments.

| Set | Variant 0: original → English | Variant 1: original → English | Variant 2: original → English |
| --- | --- | --- | --- |
| 0 | いっくぞー！ → Here we go | よしっ！ → Alright! | いまだっ！ → Now! |
| 1 | そこだっ → There! | よぉーーーし！ → All right! | いけぇーーーーーっ！ → Go for it! |
| 2 | いくぞー！ → Let's go | ほらっ！ → Look! | たーーー！ → Hyaaa! |
| 3 | やれー → Do it! | それっ！ → Take it! | たーーー！ → Hyaaa! |
| 4 | いまです！ → Now! | そこです！ → There! | いきますよ！ → Here I go! |
| 5 | いまじゃ！ → Now! | そこじゃ！ → There! | いくぞ！ → Let's go |
| 6 | いくんだから！ → Here I go! | きまってー！ → Please hit | おねがい！ → Please! |
| 7 | いまだろ！ → Now's it! | おらよ！ → Take it! | いくぜ！ → Let's go |
| 8 | いまです！ → Now! | ここです！ → Right here | いきますよ！ → Here I go! |
| 9 | そこだ！ → There! | これで　おわりだ！ → It's over! | ゆだんしたな → Wide open! |
| 10 | ははは → Ha ha! | よいしょっと！ → Heave-ho! | これかな？ → This one? |
| 11 | いまだ！ → Now! | よし！ → Good! | いくぜ！ → Let's go |
| 12 | いくぞっ！ → Let's go | ふんっ！ → Hmph! | これで　おわりだ！ → It's over! |
| 13 | いまよ！ → Now! | えーい！ → Hiya! | ツーンだ！ → Hmph! |
| 14 | いまだプ → Now, pu! | これだプ！ → Take, pu! | いくんだなプー！ → Go, puu! |
| 15 | いまじゃん？ → Now, eh? | エーッ！ → Eh?! | いくぞ　エーッ？ → Go, eh?! |
| 16 | いまだわ！ → Now! | まだまだよ！ → More yet! | いくわよ！ → Here I go! |
| 17 | いくぜっ！ → Let's go | そらっ！ → Take it! | めざわりなんだよ！ → Outta here |
| 18 | いまやっ！ → Now! | かくごしいや！ → Get ready! | にがさへんで！ → No escape! |
| 19 | いまだっ！ → Now! | ほらよっ！ → Take it! | いくぜ！ → Let's go |
| 20 | ・・・・・ → ..... | うーん・・・ → Hmm... | それでは・・・ → Well then. |
| 21 | いくぞ　オイ！ → Go, hey! | いけるか？ → Ready? | いったる！ → Here I go! |
| 22 | ムキムキ → Muscles! | いいぞぉ！ → Niiice! | いきまーす！ → Here I go! |
| 23 | バブバッ！ → Babu-ba! | バブバブッ！ → Babu-babu! | バブバッブ　バブッ！ → Babu-bab! |
| 24 | ドンゴー！ → Don-go! | ドドンゴー！ → Do-don-go! | ドンドン　ドンゴー！ → Don-dongo! |
| 25 | いくわよっ！ → Here I go! | みなっ！ → Look! | だまりなさい！ → Quiet! |
| 26 | いまだっ！ → Now! | いけっ！ → Go! | いくぞっ！ → Let's go |
| 27 | いまだよっ！ → Now! | いきなさい！ → Go on! | しょーがないねぇ！ → Oh, fine! |
| 28 | ロックオン！ → Lock on! | データロード → Load data | パターン　カイセキ → Analyzing! |
| 29 | いまよっ！ → Now! | おねがい！ → Please! | これならどう？ → How is it? |
| 30 | いまだム！ → Now, mu! | やるデャ！ → Do it,dya! | いくでソ！ → Go, so! |
| 31 | いくぞっ！ → Let's go | どーだっ！ → Howzat?! | ぜつえんっ！ → Insulate! |
| 32 | よしっ！ → Alright! | やってやるぜっ！ → I'll do it | いかしたるっ！ → Get going! |
| 33 | いまだニャ！ → Now, meow! | それっ！ → Take it! | いくニャー！ → Go, meow! |
| 34 | いまよ！ → Now! | えーい！ → Hiya! | ツーンだ！ → Hmph! |
| 35 | がははは！ → Gahaha! | とうっ！ → Hya! | いくぞっ！ → Let's go |
| 36 | いまですワ！ → Now, dear! | いきますワよ！ → Here I go! | ほほほほほ！ → Ohohoho! |
| 37 | いくぞ！ → Let's go | がっはっはっは！ → Gahahaha! | わっはっはっは！ → Wahahaha! |
| 38 | しん！ → Mind! | ぎ！ → Art! | たい！ → Body! |
| 39 | いまだ！ → Now! | はっ！ → Ha! | いきますよ！ → Here I go! |
| 40 | いくゾ　ゾゾ！ → Go, zozo! | コ　コレでっ！ → Th-this! | ほひほひ！ → Hoheehee! |
| 41 | むん！ → Hmph! | はっ！ → Ha! | ゆくぞっ！ → Let's go |
| 42 | ういー → Wheee! | ひっく！ → Hic! | そこじゃ！ → There! |
| 43 | いまアルよ！ → Now, aru! | これアル！ → This, aru! | いくアルねー！ → Go, aru! |
| 44 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 45 | いまだわ！ → Now! | そらっ！ → Take it! | いくよー！ → Here I go! |
| 46 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 47 | ドーン！ → Boom! | これだっつーの！ → This one! | いくぞっ　コラ！ → Go, punk! |
| 48 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 49 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 50 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 51 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 52 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 53 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |
| 54 | いまだ！ → Now! | そらっ！ → Take it! | いくぞっ！ → Let's go |

## Reader and layout preservation

The original caller at 0xB5718..0xB5774 builds group*66+variant*22, then adds
RAM 800E4FAC. Its independently checked overlay delta 0x8001FDA0 maps that pointer
to ROM 0xC520C. The caller formats the selected NUL-terminated string through the
unchanged %s at 0xC79DC into fp+0x40. The next local buffer begins at fp+0x70;
the ten-glyph limit and original byte budget fit that existing space. It draws
at actor x+16, y 110. The original bank accommodates up to ten Japanese glyphs;
English uses at most ten cells, without changing coordinates or render calls.
The adjacent map is preserved; its precise role and named speaker mapping are
not claimed. No code, array strides, control flow or ROM storage are changed.

The portable actual-ROM proof checks guarded source reader bytes, exact MIPS
arithmetic words and every one of 55*3 address selections. It bounds the ROM diff
to 165 source text allocations and header CRC. All earlier 1,079 UI strings,
4,049 native drafts, 299 choices, 128 layout words, four bitmap replacements,
Latin defaults/keyboard, 184 Book allocations and final 64 FF bytes remain exact.
The previous interface-copies catalogs reproduce their original ROM and BPS.
Floating IPS independently applies this BPS to the original and produces the
same current target. Read-only chksum64 agrees with the repaired CIC-6102 CRC.
No implementation change or new tests were needed for these data-only entries;
all 175 existing tests pass in source and after clean restoration.

## Native observations and limits

The exact ROM 6AB6A0705B6F4C478716ECE66616016E cold-boots from an isolated
reference EEPROM copy. File A retains day 2, 500G, player name グリアああ and Merlin
with HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. These saved
Japanese names remain unchanged data. Native navigation reaches 2F/Btl Sim;
accepting the prompt opens Select. A assigns Merlin to the player slot; C-right
switches focus to COM, where A assigns the opponent. Start reaches the team-card
startup screen. The next capture is back at the facility with Train your bots,
then try again! No arena/action frames or new cry text were observed. All 165
new cries remain build/layout-validated; no speaker mapping or branch coverage
is claimed. The earlier empty-team Start attempt stayed at selection; B returned
to the facility before the valid two-team attempt.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, item/name change or real GB transfer is used.
An earlier same-ROM Rice-plugin cold boot only reached an attract demo and quit
normally; final evidence uses the project's Glide64mk2 configuration. Full-game
QA, newly entered Latin-name persistence and hardware checks remain outstanding.


See local/battle-cries-evidence/coverage.json for new text coverage. Cold boot
and unchanged byte/layout checks do not establish all cry branches or speaker
identity. Earlier inventory/GB/selection contexts remain build-only except as
specified in their release notes. Latin-name persistence, full playthrough and
hardware-specific features are outstanding.

## Reproduce and recover

Apply releases/battle-cries-alpha.bps to the exact original Japanese ROM; do not
stack patches. RESUME.md supplies the complete build command with the new menu,
existing interface-copies layout, native/choice catalogs, graphics and keyboard.
Target 32 MiB; MD5 6AB6A0705B6F4C478716ECE66616016E; SHA-256 245ffec1d4c90f62ce12887f009a42de0a2cc0eb49c680379166f3c14a32e347.
CIC-6102 CRC1/CRC2 C04924C8 D4A73357.

Encrypted backup uses AES-256 and ordered 96 MiB parts. Recorded part, whole-cipher,
plaintext ZIP and sidecar hashes are verified. The proof streams parts into GPG
and restores **1,559 payload files** into a new directory, verifying source
revision, file hashes/modes, library symlink, all six regenerated emulator-profile
files, original/current ROMs and native EEPROM evidence. It repeats the full test
suite, workspace rebuild and portable ROM proof in that clean restoration.
Passphrase/credentials/Git metadata are excluded. Current battle-cries and
preceding interface-copies ciphertext/restores are retained. Before removing the
superseded inventory-overlays restore, its source/canonical/manifest and generated
extras are verified and preserved. Historical patches/ciphertext remain in Git.

Further discovery should trace the GB/Transfer Pak errors, minigame prompts,
collector/shop notices and credits in the unverified kana queue. Title captions,
simulator total-power headings and opening book cover need storage/image work.
The audit queue is not an untranslated-string count or completion percentage.
