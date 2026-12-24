# Changelog

All notable changes to Chisel are listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

## 0.6.0 - 2026-12-24

Research mode is a **preview** in this release: writing, sources, citations and checks work, but export does not yet format
citations or include figures, tables and equations.

### Added
- Proposed notes now come with a quote for each fact, checked against the scene, and focus on stable details (ages, looks, numbers, possessions, places). A fact whose quote
  is not in your scene is left out and listed in plain words; when a note's canon is long, the proposer sees its newest lines (and the report says so).
- **Scene summaries for long books (groundwork).** Chisel can now keep a short summary of each scene in a
  `.summaries/` folder, check every fact in it against your text, and give continuity checks and canon
  proposals the story so far; a project without summaries sends exactly what it did before. It also works
  out when a project has grown past what the AI can see, so the app can tell you in plain words. The screens
  for it come next. A fact's quote may now differ from your text in quote marks, dashes, capitals and end
  punctuation, or join two passages with "..." (pieces in order, at most 2000 characters apart); other
  changes are still dropped. An unusable AI reply is retried once. In the desktop app, continuity checks, canon
  proposals, chat and Brainstorm now read the stored summaries when a project has them (shown in "What was sent");
  projects without summaries send exactly what they did.
- Continuity checks now use the facts recorded in your summaries (when the project has summaries): they are listed beside the story so far,
  with the scene each comes from, and the check is told that earlier scenes count as established. A project without summaries is unchanged.
- **A Summary tab for the open scene.** See a scene's summary, whether it is fresh or out of date, and write, edit, lock or remove it. Chisel shows
  the size and the price before it asks the AI, shows you the result before anything is kept, lists what it left out and why, and never saves without your
  click.
- **A Summaries panel for the whole book.** See how many scenes have a summary and which are out of date, write the missing ones one scene at a time (with Stop),
  and review the proposals in one list.
- The Summaries panel now says, once summaries cover your book, what the AI still does not see: it is sent a short story so far (with its size) and what is
  recorded about the characters in a scene, not the full text of earlier chapters. The notice says a summary "helps with" that, not that it fixes it.
- **A short notice when a long project has no summaries.** It says plainly that checks and suggestions see only the scene you are working on and its characters' notes, can be closed for the project, and leads to the Summaries panel.
- Scene summaries are cut after the last whole sentence instead of in the middle of one, and the review says when that happened; part summaries may be up to 150 words.
- **Setting `reasoning` for utility AI calls** (`default`, `low`, `off`; project.toml `[ai]` or your settings). Some cheap models
  think for minutes before a short answer; `off` makes alias suggestions, continuity checks, canon proposals,
  summaries, relationship suggestions, voice checks and style learning much cheaper and faster, with thinner answers.
  Drafting, chat and local models are never affected, and the "What was sent" report says when it was used.

### Fixed
- **A new figure, table or equation gets its number at once.** It showed "?" until you typed something else; removing or moving
  one now renumbers the rest after the save too.
- **Switching between Zotero on the web and on this computer** no longer lists every source as changed, and names such as
  "del Rio Chanona" keep their first part. Zotero settings now says which of the two is read first.
- **Two saves of a table at almost the same moment** can no longer overwrite each other without a conflict message.
- Exporting a research project now says that citations, figures, tables and equations are not formatted yet; before, a figure
  was left out without a word.
- The icon of the open item in the binder is visible again; one-line fields in dialogs have their full height; the citation list,
  links in dialogs and the title of a table or figure card are readable; the assistant's cards no longer mention plot and
  character in a research project.
- Updated DOMPurify and KaTeX (security advisories).
- **Clicking in the manuscript puts the cursor where you click.** The extra space above the title rule and above
  headings (and scene headings in scripts) was margin, which the editor cannot measure, so everything below the
  title drifted and a click on the second row of a wrapped line landed on the line below. Right-click had the
  same offset, which is why it often found nothing. That space is padding now.
- **The desktop window no longer jitters or overshoots when dragged.** Dragging the title bar now
  uses the native Windows move loop instead of repositioning the window on every mouse move (the
  old way also mishandled display scaling, so the window raced ahead of the cursor on scaled
  displays and flickered a ghost title bar). Title-bar buttons stay clickable.
- **No more console windows flashing over the desktop app on Windows.** The installed app checks git
  status in the background, and every check briefly opened a console window on top of the app. git,
  pandoc and the other helper programs now run hidden.
- **The launch screen has a title bar.** Before a project was open, the desktop window had nothing to drag
  it by and no minimise / maximise / close buttons, so it could not be moved.
- **Dragging the desktop window with the left mouse button works again (Windows).** The native drag
  failed on every press, so the window only moved with a right-button drag (the old, jittery way). The
  title bar now ignores the right button.

### Added
- **Research mode.** Start a project and choose *Research* for a paper or a proposal: the binder says Sections, Sources,
  Concepts and methods and Parked sections, and POV, place, story time and relationships are hidden. The mode is fixed
  when the project is created. A research project is a manuscript or a proposal; choose a target journal (Environmental
  Modelling & Software is built in, plus a generic manuscript and a generic proposal) and the project starts from that
  profile's outline, with the kind and journal changeable in Project settings.
- **Sources from Zotero.** Connect the local Zotero API, the web API (the key is kept in your system keychain) or a
  Better BibTeX export file, and sync on a click: Chisel shows new, changed and missing sources, you tick the rows to
  apply, and it never writes to Zotero. Each source becomes a note with its citation key, metadata, abstract, Zotero
  notes and highlights in a marked block, and your own notes below it; a source removed from Zotero is kept and marked
  missing, and ticked collections are remembered so the next sync finds new papers.
- **Citations.** Write `[[@key]]`, `[[+@key]]` for "Smith et al. (2024)", or several keys and page locators in one
  citation (`[[see @smith2024, p. 12; @lee2023]]`); plain `[@key]` works too. The editor shows the citation as
  "(Smith et al., 2024)" and shows the key again when the cursor is inside it; a key with no source note is marked.
- **Journal requirements.** The Requirements dialog checks the paper against the chosen journal profile: abstract
  length, keywords and highlights, required sections that are present and not empty, figure and table captions and
  citations, resolved citations, DOIs, and an AI-use declaration when AI words were accepted. The checks are advice and
  never block export.
- **Guidelines.** Keep a journal's or funder's instructions in the project's `guidelines/` folder (Markdown, text, Word,
  or a PDF with the optional `pypdf` extra) and read them in the Guidelines dialog. No AI feature reads them.
- **Sections renumber after a delete.** Deleting a section (or a scene) or a part in any mode now closes the gap, so the
  remaining items keep a contiguous order.
- **Brainstorm about a passage (desktop).** Select some text, right-click and choose *Brainstorm about this…*: the
  passage waits on a chip in the Assistant, you can add a direction ("what is she hiding?") or just press Enter, and
  the AI gives 3-5 ideas about that passage. It still knows the story (project, the note you are in, the story
  bible, your style guide), and its angles fit where you are: a character's past, wants and contradictions in a
  character note, a place's history in a place note, complications in a scene. Your text is never changed.
- **Read aloud (desktop).** The speaker button in the editor toolbar opens a reading strip: play from the cursor
  (or from the start), pause, next and previous passage, stop, a speed, and the time left. The passage being read
  is highlighted in the text. It works on scenes in any kind of project and on notes. A script is read by speaker
  (scene headings as words, action by a narrator, each character's lines in their own voice; parentheticals and
  transitions on request); a story's quoted speech gets its own voice; a research section drops citations and says
  "equation" and "the figure" for math and references. Pick a voice for each role from the voices your system has
  (remembered per project on this computer), hear a sample, and give a name its pronunciation with a `say:` line
  in its note (`say: Kee-eth`). Nothing is spoken until you press play and nothing in your project changes. The
  terminal app does not have it.
- **Natural voices for read aloud (desktop).** Voices and options > Voice engine offers three choices. *System
  voices* are what your computer has. *Natural voices on this computer* are Kokoro (Apache-2.0): 55 voices in
  nine languages, downloaded once from Hugging Face when you click Download (92 MB, checked against its published
  checksum), then free and offline; a good voice is suggested for each character. *Speech server* is any service
  with the OpenAI speech API: a local server is free, a cloud service such as OpenAI shows its price per hour of
  listening and adds what you spend to the AI cost in the status bar. Its key is kept in your system's keychain.
  Shortcut buttons fill in OpenAI (gpt-4o-mini-tts or tts-1; bring an OpenAI key). *OpenRouter* uses the key you
  already have for AI and offers its speech models (ElevenLabs, Google, Microsoft, xAI, Kokoro and more), each
  listed with its approximate cost per hour of listening.
  Clips you have heard are cached, so hearing them again costs nothing. The natural voices need
  `pip install "chisel-writer[speech-local]"` and are not in the installers yet.
- **A right-click menu in the editor (desktop).** A misspelled word still shows its suggestions. On a character
  or place you have a note for, "Go to note" opens that note's page; on a `[[link]]` with no note yet, or on any
  word, "Create note…" opens the new-note dialog (character, place, object or faction). A selection adds Send to
  notebook and Add to dictionary. Cut, Copy, Paste and Select all are there too, and the cursor moves to where
  you right-clicked.
- **Script mode** for screenplays, TV, stage and audio scripts. Start a project and choose *Script*: it is a
  story (characters, places, links, relationships, story time, snapshots and comments all work) whose scenes
  are written in Fountain, the plain-text screenplay format. The desktop editor draws scene headings, character
  cues, dialogue, parentheticals and transitions at the standard positions in a monospaced column, the status
  bar shows an estimated page count, a character cue counts as a mention of that character, and spell check
  skips headings, cues and notes. *Export* writes a Fountain file or a screenplay PDF (Courier 12, standard
  margins, title page, numbered pages); *Import a Fountain file* (project menu; terminal palette) adds a
  `.fountain` script's parts and scenes after the ones you have. Scenes stay Markdown files; a Fountain note is
  written `<!-- like this -->` because `[[double brackets]]` are links here. In the desktop editor, Tab and
  Shift-Tab turn the current line into the next or previous element (action, scene heading, character,
  parenthetical, transition), and a list offers your characters for capital letters at the start of a block
  and your places after `INT.` / `EXT.`. In a script project the assistant writes Fountain: draft at the cursor,
  expand a placeholder and rewrite a selection produce scene headings, action and dialogue in screenplay
  form, a draft starts on a new line of its own, and the chat proposes script text you can paste in. A new
  **Voices** check (assistant quick action; "Check dialogue voices" in the terminal app) compares what each
  character says in the open scene with what the same character says in the rest of the script, nearest scenes
  first, and flags lines that do not sound like them: a quote of the line, what differs, and a rewrite in their
  voice. A character with fewer than five lines elsewhere is not judged, and the check says so. Findings are
  suggestions (dismiss one and it is not reported again); the script is never changed.
- **Character relationships.** A character note can declare its relationships in a `## Relationships`
  section (`- [[Rook Tanaka]] — father; estranged`); the app reads it wherever the note is shown. The
  note panel (desktop) lists what the note declares, what the other notes say about it ("from their
  note"), and links that have no note yet. The assistant can propose relationships from the note's own
  point of view: you tick the ones to keep, and only the ticked rows are written into the note's
  section — the prose is never touched, and the other notes are never changed (their side is shown by
  reading them). Terminal app: the same flow from the command palette ("Entity · Suggest relationships").
- **Local AI models (Ollama and OpenAI-compatible servers).** Pick any model installed on your own
  computer for the fast, strong or writing roles: the model pickers in Settings can list what is
  installed (the desktop app has an "Installed (local)" source, the terminal app toggles with
  `ctrl+l`), and the address of the server is configurable (default: Ollama at
  `http://127.0.0.1:11434/v1`). Local models cost nothing and nothing is sent anywhere; picture
  generation still uses OpenRouter.

## 0.5.0 - 2026-10-03

Version 0.4.0 was tagged but never published, so 0.5.0 is the first release with these changes: it includes
everything listed under 0.4.0 below, and it is the first release to carry the new command names.

### Changed
- **Renamed internals and commands to match the app's name.** The commands are now `chisel` (terminal) and
  `chisel-gui` (desktop); the Python package is `chisel` (installed as `chisel-writer`); the repository is
  `anonymousacademe/Chisel`. The old command names (`lorewrite`, `lorewrite-gui`) are gone and have no aliases.
- The per-user folders are now named `chisel` (for example `%LOCALAPPDATA%\chisel`), the keyring entry is
  `chisel`, and a project's hidden cache folder is `.chisel/` instead of `.lorewrite/`.
- Environment variables are `CHISEL_STATE_DIR`, `CHISEL_DATA_DIR` (the old `LOREWRITE_STATE_DIR` and
  `LOREWRITE_DATA_DIR` still work, as deprecated aliases) and, for builds and tests, `CHISEL_SELFTEST_RENDER`,
  `CHISEL_TARGET_ARCH`, `CHISEL_REGEN_FIXTURE`.
- The terminal program in the installers is `chisel-tui` (`chisel-tui.exe`), because `chisel.exe` and `Chisel.exe`
  cannot share a folder on Windows or macOS. The Start-menu entry is still "Chisel (terminal)". The macOS bundle
  identifier is now `io.github.anonymousacademe.chisel`; the Windows installer keeps its identity and upgrades
  in place.

### Migration notes
- On first start the app copies your old `lorewrite` settings and sound-pack folders to the new `chisel` ones
  (never overwriting, never deleting the old ones), copies the OpenRouter key from the old keyring entry to the
  new one, and renames each project's `.lorewrite/` to `.chisel/` when you open it, adding `.chisel/` to a
  `.gitignore` that listed `.lorewrite/`. See "Upgrading from LoreWriter" in the README.
- After upgrading from source: `pip install -e .` again and `pip uninstall lorewriter`.

## 0.4.0 - 2026-10-03 (not published; included in 0.5.0)

### Added
- **A new logo and icons.** Chisel has its own mark, an open book that is half stone with a chisel working
  on it. It is the window icon, the installer and app icons on every system, the favicon, and the logo in the
  app and on the README. The artwork is in `docs/brand/`.
- **Menu-aware AI.** The assistant, Brainstorm and *Describe this scene* now know which character, place,
  object or note you have open. A removable **About:** chip in the assistant header shows it whenever it is
  used; remove the chip and that chat is not about the open item.
- **What was sent.** Under assistant replies, in the review dialogs and after a draft, a *What was sent* line
  shows every part of an AI request with its estimated size, and by name anything that did not fit and was
  left out or shortened. The terminal app adds a one-line summary to each AI notification.
- **Pictures for any item.** An inspiration picture can be linked to a scene, a character, a place, an object
  or a notebook note, and follows it when it is renamed or moved.
- **Picture upload.** Add your own JPG, PNG or WebP (up to 10 MB). Uploaded pictures are never sent to an AI.
- **Optional story time.** Give a scene a `when:` (a year, optionally month and day) and a character a
  `born:`; the app then shows ages in the notes. Leave it blank and everything uses reading order, and says
  so. The book is never reordered by story time.
- **Optional `context_window` setting** (tokens) for models whose size the app cannot look up.
- Note frontmatter keys other than name, type and aliases (for example Obsidian `tags:`) are kept as written.
- This changelog.

### Changed
- **The app is now called Chisel** in everything you read: window, installers, menus, README and guide.
  The commands (`lorewrite`, `lorewrite-gui`), the Python package, your settings folder and the
  `LOREWRITE_*` environment variables keep their names, so nothing you set up needs changing.
- Release files are named `Chisel-<version>-...` (installer, portable zip, DMG, AppImage).
- **Parked scenes** is the desktop name for what was Unplaced Scenes; the group is hidden while it is empty.
  The folder (`manuscript/_unplaced/`) and the terminal app are unchanged.
- For a book with 40 or more characters and places, continuity checks, story-bible updates and the alias
  finder send only the notes of the entities the scene is about; smaller projects send exactly what they did.
- A request too large for the model's context window is refused with a clear message before anything is
  sent, instead of failing at the provider.

### Fixed
- **Windows window icon crash.** Running `lorewrite-gui` from source on Windows no longer fails to start the
  window: Windows now gets an `.ico` icon, which is what its window toolkit accepts.
- Scene and part titles that contain quotes, colons or other TOML-special characters no longer break
  `project.toml`.
- A rename that is interrupted is rolled back, and leftover `.mv*` files from an earlier interruption are
  recovered when the project opens.
- Character and place names with accents, non-Latin letters or curly quotes now get proper file names and are
  matched in your prose.
- A new alias can no longer take over a name or alias that already belongs to another note.
- Very long titles, names and notes are capped instead of producing unusable files.

### Security and privacy
- **Files that are not valid UTF-8 are never overwritten.** Chisel opens them so you can read them, but it
  will not save over them.
- With AI features, only what the *What was sent* line shows leaves your machine; pictures are never sent;
  the *About:* note is sent only while the chip is on.
