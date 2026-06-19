# Cursor for Claude Code users

**In this guide:** **1** — why Cursor alongside Claude Code · **2** — install · **3** — driving the app (panels & commands) · **4** — first session · **5** — skills *(optional)* · **6** — what replaces `CLAUDE.md` · **7** — practical project: **DictationPad**

---

## 1. What Cursor brings to the table

You already get a lot done with **Claude Code**—big tasks, repo-wide refactors, and a tight **terminal** loop. **Cursor** is worth adding when you want the **same project and the same AI habits**, but with your **eyes on the code** while the model works.

**Why bother if Claude Code already edits the repo?**

- **Less context switching.** In Cursor, the file you’re reading, the **diff** Agent proposes, and the **chat** sit in **one window**. You spend less time jumping between a scrollback log and a separate editor.
- **Speed for small moves.** **Tab** completion and **inline** edits (e.g. **Cmd/Ctrl+K**) handle the tiny changes you might not want to spin up a full agent turn for in the terminal.
- **You stay in control visually.** Accept or reject edits **line by line**, skim multi-file changes in the UI, and keep **breakpoints / extensions / Git** in the same place developers already use for day-to-day coding.
- **Same repo, two lanes.** Many people keep **Claude Code** for heavy, autonomous passes and use **Cursor** for **exploration, review, and surgical edits**—not because one is “better,” but because the **IDE-shaped** workflow wins for those moments.

**The pitch in one line:** Claude Code shines when the **terminal** is your cockpit; Cursor shines when **the editor** is—without giving up **Agent**, **rules**, **skills**, or **`@`**-style context.

**Next:** **Chapter 2** installs Cursor; **chapter 3** shows **where things live** in the UI; **chapter 4** is your **first session** (table + steps). The “why” stays in **chapter 1**.

## 2. Install Cursor

Not installed yet? Use Cursor’s own pages so you get the **current** installers and OS steps.

1. **Download** for your platform: **[cursor.com/downloads](https://cursor.com/downloads)**  
2. **Install** — run the **Windows** `.exe`, open the **macOS** `.dmg`, or follow **Linux** (**apt** / **dnf** / AppImage) on the **[Quickstart](https://cursor.com/docs/get-started/quickstart)** (see *Install Cursor and sign in*).  
3. **Open Cursor** and **sign in** when prompted so **Agent** and related AI features work.

Already installed? Continue with **chapter 3** (layout), then **chapter 4** (first session).

## 3. Driving the Cursor app (panels & commands)

Cursor is built like **VS Code**: a **left activity bar**, a **main editor**, optional **side panels**, and a **bottom panel**. Labels and shortcuts can change slightly by version—use **menus** and the **Command Palette** when in doubt.

**Where things live**

| Area | What it’s for |
|------|----------------|
| **Activity bar** (far left icons) | **Explorer** (files), **Search**, **Source Control** (Git), **Extensions**, and **Agent** (or the Cursor AI entry your build shows)—click to open each. |
| **Editor** (center) | Open files, tabs, splits. **Diffs** from Agent usually appear here or in a diff view. |
| **Side panel** | Often hosts **Agent** chat when you open it from the activity bar—alongside or instead of a narrow secondary sidebar. |
| **Bottom panel** | **Terminal**, **Problems**, **Output**—your **shell** in the same window (closest feel to Claude Code’s terminal). |
| **Command Palette** | Run any command by name—**the escape hatch** if you forget a shortcut. |

### Figures

Markdown can show images with `![description](URL-or-path)`. Below: a **local schematic** (always loads from this repo) and a **screenshot** from Cursor’s docs (needs internet).

![Schematic: activity bar, side panel, editor, bottom panel](assets/ide-layout-schematic.svg)

*Schematic only—not a real product screenshot. Cursor adds **Agent** on the activity bar; exact icons and theme vary.*

![Cursor — Team Rules in Settings (example from official documentation)](https://cursor.com/docs-static/images/context/rules/team-rules-1.png)

*Source: [Cursor docs — Rules](https://cursor.com/docs/rules) (Team plans). Your **Settings → Rules** screen may differ slightly by version.*

**Your own screenshots:** add files under `documents/assets/` and reference them the same way, e.g. `![My Agent panel](assets/my-agent-panel.png)`.

**Simple commands (learn these first)**

| Do this… | How |
|----------|-----|
| Open a project | **File → Open Folder…** |
| Run any command | **Command Palette** — **Ctrl+Shift+P** (Windows/Linux) / **⌘⇧P** (macOS); type what you need (e.g. “Open Folder”, “Terminal”). |
| Open **Agent** | Click the **Agent** icon on the activity bar (or use the shortcut shown in **View** / **Cursor** menus—often **Ctrl+I** / **⌘I**). |
| Open terminal | **View → Terminal** or search **Terminal: Create New** in the Command Palette. |
| Open file quickly | **Quick Open** — **Ctrl+P** / **⌘P**, type part of the filename. |
| Cursor-only settings | **Cursor Settings** — **Ctrl+Shift+J** / **⌘⇧J**, or Command Palette → “Cursor Settings”. |

**Expert-style commands (when you’re comfortable)**

| Do this… | How |
|----------|-----|
| Customize shortcuts | Command Palette → **Preferences: Open Keyboard Shortcuts** — search `Cursor`, `Agent`, `Terminal`. |
| Rules, skills, team content | **Cursor Settings** → **Rules** (and related sections); ties to **chapters 5–6**. |
| Split / compare editors | Command Palette → **View: Split Editor** or drag a tab; useful when reviewing Agent changes. |
| Attach context in Agent | In Agent input, type **`@`** to add **files**, **folders**, or symbols (see **chapter 6**). |
| Zen / full screen | Command Palette → **View: Toggle Zen Mode** or **Full Screen** if you need focus. |

**Next:** **Chapter 4** uses this layout for a short **first session** (open folder, Agent, prompt, terminal).

## 4. Your first session in Cursor

Use this after **chapters 2–3** (install + where things live). Same **repo** you use with Claude Code is fine.

| | **Claude Code** | **Cursor** |
|---|-----------------|------------|
| **Where** | Terminal (+ optional editor) | One app: **editor + Agent** |
| **Default flow** | You type; agent drives the repo | **Open a folder** → **Agent** and/or **Tab** while you edit |
| **Changes** | Log + diffs in the terminal | **Diffs** in the editor |

**Do this once:**

1. **File → Open Folder** — pick your project.
2. Open **Agent** (side panel; often **Ctrl+I** / **⌘I**—confirm in the menu).
3. Run a small prompt, e.g. *“Explain how this folder is organized.”*
4. Optional: **View → Terminal** (or the shortcut shown next to that menu item—often **Ctrl+`**) so your shell lives in the same window as the editor.

You’re “started” when you’ve seen **Agent** touch files and a **diff** on screen. Deeper setup (`CLAUDE.md`-style, skills) is **chapters 5–6**.

## 5. Skills in Cursor *(optional)*

Read this **after chapter 4**. You don’t need skills to be productive—only when you want **reusable workflows** as files (similar in spirit to checked-in procedures or slash-style flows, but discovered by Cursor’s Agent).

### Skill vs rule

| | **Skill** | **Rule** |
|---|-----------|----------|
| **Use for** | A **procedure** (deploy, release checklist, “how we run X”) | **Standards** for the repo (style, globs, always-on policies) |
| **Lives in** | `.cursor/skills/<name>/SKILL.md` (or `.agents/skills/…`) | `.cursor/rules/*.md` or `.mdc` |
| **Docs** | [Agent Skills](https://cursor.com/docs/skills) | [Rules](https://cursor.com/docs/rules) · **chapter 6** |

- **`/`** in **Agent chat** → find **skills** (not the same as rules).  
- **`/create-rule`** or **Settings → Rules → + Add Rule** → **rules**, not a skill folder.

### Layout and minimal `SKILL.md`

- Path: **`.cursor/skills/my-skill/SKILL.md`** — folder **`my-skill`** must equal **`name`** in frontmatter.  
- Optional: **`disable-model-invocation: true`** → skill only when you pick it via **`/`**, not auto.  
- Optional: **`scripts/`** next to `SKILL.md`; reference paths **relative to the skill root**.  
- Long reference text → **`references/`** inside the skill (see [docs](https://cursor.com/docs/skills)).

```markdown
---
name: my-skill
description: Use when deploying or the user says "release".
---

1. Run tests…
2. …
```

### Create · verify · migrate

- **By hand:** create the folder + file; reload if needed.  
- **With Agent:** *“Add a skill under `.cursor/skills/…` that …”* — then compare to the official format.  
- **Migrate:** **`/migrate-to-skills`** can convert some rules/commands (limited—see Skills docs).  
- **Verify:** **Cursor Settings** (**⌘⇧J** / **Ctrl+Shift+J**) → **Rules** → section where skills are listed (labels vary by version). If missing, check **`name`**, path, and YAML.

**Full reference:** [cursor.com/docs/skills](https://cursor.com/docs/skills)

## 6. What replaces `CLAUDE.md`? (`@` files and “read-only” folders)

In **Claude Code**, **`CLAUDE.md`** is often where you put **project instructions**, **`@`** links to other files or skills, and policies like **“`src/` is read-only.”**

**There is no single Cursor file that is a 1:1 equivalent**—not the same name, format, or “everything in one place.” The **same goals** are spread across **`AGENTS.md`**, **`.cursor/rules/`**, **`@` in chat**, and **skills**. The **closest** single-file analogue for *plain* “how we work in this repo” text is **`AGENTS.md`** at the project root; anything that needs **globs**, **always-on**, or **manual @ rules** belongs in **project rules** (and per-message context still uses **`@`** in Agent chat).

**Where the “project brain” lives:**

| What you want | What to use in Cursor |
|---------------|------------------------|
| **Repo-wide instructions** for Agent (plain English, always relevant) | **`AGENTS.md`** in the project root. You can add **nested** `AGENTS.md` files in subfolders; more specific folders **override** broader ones. No YAML—just markdown. |
| **Tighter control** (only for some paths, always-on vs “when it fits”, etc.) | **Project rules** in **`.cursor/rules/`** (`.md` or `.mdc` with frontmatter like `description`, `globs`, `alwaysApply`). Details: [Rules](https://cursor.com/docs/rules). |

Use **`AGENTS.md`** for simple, readable guidance. Use **rules** when you need **globs**, **always apply**, or rules you only want when **@mentioned** in chat.

### Example: `AGENTS.md` at the repo root

```markdown
# Project instructions

- Stack: TypeScript, React, Vite.
- Run tests with `npm test` before saying a task is done.
- Prefer small PR-sized changes; don’t refactor unrelated files.

## API changes

- Public API lives under `packages/api`; bump version when you change contracts.
```

That is the kind of prose you might have parked in **`CLAUDE.md`**; in Cursor it lives here (or in a rule if you need stricter triggering).

### Example: a scoped project rule (`.cursor/rules/api.mdc`)

When you need **metadata** (when the rule applies, always vs smart), use **`.mdc`** with frontmatter:

```markdown
---
description: When editing REST handlers or OpenAPI specs in this repo
globs: "**/api/**/*.ts"
alwaysApply: false
---

- Validate requests with the zod schemas in this folder.
- Follow error shape in @packages/api/src/errors.ts
```

The **`@packages/api/src/errors.ts`** line pulls that file into the rule’s context—similar to wiring a file into **`CLAUDE.md`**.

**Using `@` (like wiring files into `CLAUDE.md`):**

| Where | What to do |
|-------|------------|
| **Agent chat** | Type **`@`** and pick **files**, **folders**, or symbols so this message carries that context—similar to pointing Claude Code at a path for one turn. *Example prompt:* “Using @src/auth/login.ts, add logging and keep behavior the same.” |
| **Rules** | In the rule text, **`@path/to/file.ts`** includes that file when the rule applies (see the **`api.mdc`** example above). |
| **Skills** | In **`SKILL.md`**, **`@relative/path`** from the skill folder attaches templates or examples when the skill runs. |

You can also **@mention a rule by name** in chat to turn on a **manual** rule when you need it (see the Rules docs).

### Example: “read-only” `src/` via a rule

Cursor has **no** **`readonly: src/`** toggle. Use an **always-apply** rule (save as e.g. `.cursor/rules/readonly-src.mdc`):

```markdown
---
description: Protect src/ from accidental agent edits unless the user overrides
alwaysApply: true
---

Treat **everything under `src/`** as **read-only**.

- Do **not** create, edit, move, or delete files under `src/` unless the user **explicitly** asks to change **`src/`** in this conversation.
- You may still **read** `src/` to understand the app.
```

Then:

1. **`.cursorignore`** (optional)—e.g. a line `src/generated`—only affects **indexing / search emphasis**, **not** a hard write lock. Agent could still edit a path it already knows. Prefer the **rule** for behavior.
2. Before you accept work, **read the diff**—same habit as after a Claude Code run.

**In short:** No one file equals **`CLAUDE.md`**. **`AGENTS.md`** is the nearest **single place** for general instructions; **`.cursor/rules/`** carries structured policies and **`@` file includes**; **chat `@`** carries one-off context; **“read-only” areas** need a **written rule** plus your review, not a separate filesystem mode.

## 7. Practical project: DictationPad

This chapter is a **guided build** you can do entirely in **Cursor Agent**, using the same habits from **chapters 4–6**. It does **not** repeat every requirement in full—the **product specification** for this example is defined in:

**[DictationPad.specs](DictationPad.specs)** (same folder as this guide: `documents/DictationPad.specs`; spec version **1.2** as of this writing).

Treat that file as **authoritative**: port **8008**, **H2**, **`IsAdministrator`**, **Whisper** (offline), **Admin** tab, **Swagger**, etc. If your code diverges, **update the spec** or label your repo as a **variant**.

### 7.1 Use a new Cursor window and a new project folder

Do **not** implement DictationPad inside the folder that only holds this tutorial (e.g. `UsingCursor/` with these markdown files). You want a **clean repo** for Java/Spring, `target/`, `data/`, Whisper binaries, and secrets.

1. **Start fresh:** open a **new Cursor window** (**File → New Window**), or close the tutorial folder so you are not editing two products in one workspace by mistake.  
2. **Create a new directory** for the app only—e.g. `DictationPad/` on disk (any parent path you like).  
3. **File → Open Folder…** and select **only** that folder. This is your **DictationPad project** from here on.  
4. **Bring the spec in:** copy **`DictationPad.specs`** into the new project (e.g. `docs/DictationPad.specs`) so you can **`@`** it in Agent, *or* keep one Cursor chat that **@**‑mentions the spec from its old path while you still have both folders—simplest is to **copy the file** into the new repo.

Then use **Agent** (**chapter 3–4**) and paste or attach the spec when you ask for scaffolding.

### 7.2 What you are building (from the spec)

- **Browser UI** at **`http://localhost:8008`** — Markdown/plain **`.md` / `.txt`** editor + **dictation** (mic → **local Whisper**, no cloud STT).  
- **Spring Boot 3** + **H2** + **Spring Security** + **`IsAdministrator`**; **Admin** tab for **users** + **application settings**; **springdoc-openapi** / **Swagger UI** for API try‑outs.  
- **Whisper** via **`whisper.cpp`** subprocess or **`faster-whisper`** sidecar—see **§6 and §10** in the spec.

### 7.3 Suggested build order (with example Agent prompts)

Work in **thin slices**; run **`mvn spring-boot:run`** (or Gradle) after each major step and fix compile errors before asking for the next feature.

| Step | Goal | Example prompt (adapt; attach **`@docs/DictationPad.specs`** or your copy) |
|------|------|-----------------------------------------------------------------------------|
| **A** | Empty **Spring Boot 3** app, **`server.port=8008`**, **`springdoc-openapi`** Swagger UI, health endpoint | *“Create a minimal Spring Boot 3 Maven project. Port 8008. Add springdoc-openapi so Swagger UI works. Match constraints in @docs/DictationPad.specs §9–10.”* |
| **B** | **H2** + **JPA** `User` entity with **userId**, **password hash**, **`isAdministrator`** | *“Add H2 file datasource under ./data, JPA User entity per spec §7. Don’t store plain passwords.”* |
| **C** | **Security**: form login (or session + REST), seed **one admin**, **403** on admin APIs for non‑admins | *“Spring Security: login, session, UserDetails from H2. Seed admin user (document defaults in README). Enforce IsAdministrator on admin endpoints.”* |
| **D** | **Documents API**: list/create/read/save **`.md`** / **`.txt`** under a configurable data directory | *“REST API for documents as in spec §5 and §8; paths from application settings.”* |
| **E** | **STT endpoint** + **`SttService`**: call **whisper.cpp** or **faster-whisper** with uploaded audio; English only | *“Implement POST /api/stt (or WebSocket) per spec §6: offline Whisper, temp WAV, return transcript text.”* |
| **F** | **Static or SPA frontend**: login, editor + preview, dictation **start/stop**, **Admin** tab only if **`isAdministrator`** | *“Minimal frontend: fetch API with credentials; Admin tab for users + settings per spec §8.”* |
| **G** | **README**: install **JDK**, **Whisper model** path, how to open **http://localhost:8008** and **Swagger** | *“README: prerequisites, run commands, default admin warning, mic/HTTPS note from spec §4.”* |

Use **`@`** on the spec and on key files (`application.yml`, `SecurityConfig`, `SttService`) so Agent edits stay aligned with your tree.

### 7.4 How this ties back to Claude Code

- In **Claude Code** you might drive the same steps from the **terminal**; here you **review diffs in Cursor** and keep **Swagger** open for quick API checks.  
- You can still use **Claude Code on the same `DictationPad` git repo** for big refactors—**chapter 1**’s “two lanes” idea.

### 7.5 If you get stuck

- Re-read **`DictationPad.specs` §11** (open decisions: audio transport, model size, CSRF + Swagger).  
- Narrow Agent’s task: *“Only add X; do not change Y.”*  
- Confirm **port 8008** is free and the browser points at **`http://localhost:8008`**, not another profile.

**You’re done** when the spec’s **goals** in **§2** are demonstrable on your laptop: login, edit/save Markdown, dictate via **local Whisper**, **Admin** tab for an administrator, **Swagger** for developers.