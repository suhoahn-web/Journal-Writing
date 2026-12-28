# Workbench data

Every document is a JSON object at `collection/id`. `at` is the time of writing in milliseconds (`date +%s000`); the newer of the author's mark and Claude's state wins, so always write the real time. Links must begin with `https://`. All text shown to the author is plain Korean in short sentences. Sending `set` replaces the whole document.

## Written by Claude

| Path | Fields |
|---|---|
| `meta/paper` | `title`, `journal`; for a paper already under way `from` (first unfinished step; all earlier ones count as finished) and `fromAt` (time); optional `reader` {`title`, `url`, `note`} when the manuscript is on another page |
| `steps/<step id>` | `state` (`doing`, `done`, `open`, `skip`), `note` (one line), `at`; optional `how` (list), `why`, `say` to replace the page's own text |
| `asks/<id>` | `kind` (`pdf`, `choice`, `text`, `do`), `title`, `why`, `url`, `urlText`, `o` (order), `block`, `closed` (no longer needed); for `choice`: `options` [{`label`, `desc`}] and `rec` (index of the recommended one). For `pdf`, `title` is the paper's full title and `url` its DOI link |
| `files/<id>` | `stage` (1 to 6), optional `step`, `title`, `url` or `path` (a file in the project), `note`, `at` |
| `papers/<id>` | a key paper: `title` (full), `cite` ("저자 (연도), 저널"), `url` |
| `paras/<id>` | see below |
| `replies/<paragraph id>` | `text`, `at`: the answer to the author's correction |

## Written by the page (read, do not overwrite)

| Path | Fields |
|---|---|
| `marks/<step id>` | `done`, `at` |
| `answers/<ask id>` | `done`, `text`, `pick` (option index), `skip` (cannot be obtained), `at`. Without `done` it is a draft. `answers/1-1` holds the research conditions: `field`, `goal`, `data`, `avoid` |
| `notes/<paragraph id>` | `ok` and `rev` (the version confirmed), `note` and `nat` (the correction and its time), `at` |

## Paragraph

```json
{
  "o": 120,
  "sec": "1. 서론", "secEn": "1. Introduction",
  "type": "p", "label": "2문단", "rev": 1,
  "en": ["First sentence with $x_t$.", "Second sentence."],
  "ko": ["첫 문장 $x_t$.", "둘째 문장."],
  "key": {"paper": "k1", "where": "서론 2문단", "h": "핵심 한 줄",
          "s": [{"t": "문장이 하는 일"}, {"t": "문장이 하는 일", "c": true}]},
  "us": {"h": "핵심 한 줄", "s": [{"t": "문장이 하는 일"}, {"t": "문장이 하는 일", "c": true}]},
  "fit": "follow", "why": "키페이퍼와 같은 점이나 바꾼 이유 한 줄"
}
```

- `type`: `title`, `h` (subheading), `p`, `eq` (`tex`, `no`), `tab` (`table`), `fig` (`img`, `alt`). `h` and `eq` need no confirmation.
- `o`: order, in steps of 10 so that a paragraph can be inserted later. `sec` is the same text for every paragraph of a section.
- Ids: letters, digits and hyphens, such as `intro-2`. Never reused or renumbered.
- `c: true` means that the sentence carries a citation. `key.start` is the first sentence number when the match begins in the middle of a paragraph.
- `fit`: `follow` (same role and flow), `adapt` (same role, changed content), `own` (no counterpart).
- Mathematics is LaTeX between `$` signs; a literal dollar sign is `\$` (in JSON `\\$`). Write citations as the reader sees them, not as LaTeX commands.
- `table`: {"head": [{"c": ["Data", "Items"]}], "rows": [{"c": ["M5", "30,490"]}]}. The caption goes in `en` and `ko`.
- `img`: `figs/<name>.png`, published as a file of the same artifact.

Keep each paragraph in its own file `<id>.json`, and send the files in batches of at most 50, one batch at a time. A document that exists needs its current version.
