# Neovim Masterclass

A hands-on, interactive course designed to take you from competent Neovim user to Neovim master. Each lesson is a self-contained file you open directly in Neovim, combining structured tutorials with real editing challenges that build muscle memory and deep understanding of Vim's composable editing language.

This is not a reference manual. It is a practice-driven curriculum. You will learn by doing -- editing text, solving problems, and internalizing patterns until they become second nature.

---

## Target Audience

This course is built for the **advanced beginner** -- someone who:

- Already uses Neovim (or Vim) day-to-day but relies on a small set of commands
- Has a background in **Python**, **Data Science**, or **DevOps**
- Wants to stop reaching for the mouse and start thinking in Vim's language
- Has a modern Neovim configuration but only scratches the surface of what it can do

If you can open a file, enter insert mode, save, and quit, you are ready for this course.

---

## Prerequisites

### Neovim Version

- **Neovim 0.11+** is required. Several lessons depend on features and APIs available only in recent releases.

### Plugin Stack

Your Neovim configuration must include the following plugins, installed and working:

| Plugin | Purpose |
|---|---|
| **lazy.nvim** | Plugin manager |
| **nvim-lspconfig** (LSP) | Language Server Protocol integration |
| **telescope.nvim** | Fuzzy finder and picker framework |
| **nvim-treesitter** | Syntax-aware parsing and highlighting |
| **vim-surround** (or nvim-surround) | Surround text manipulation |
| **aerial.nvim** | Code outline and symbol navigation |
| **trouble.nvim** | Diagnostics and quickfix list viewer |
| **hardtime.nvim** | Enforces efficient motion habits |
| **nvim-cmp** | Autocompletion engine |

If any of these are missing, install and configure them before starting. The lessons assume they are available and bound to standard keymaps.

---

## How to Use This Course

1. Open a lesson file directly in Neovim:
   ```
   nvim lessons/01_motions_mastery.md
   ```
2. Read the explanations and examples at your own pace.
3. Complete the inline exercises and challenges without leaving the editor.
4. Repeat difficult sections until the motions feel automatic.
5. Move to the next lesson only when you are comfortable with the current material.

Each lesson is designed to be completed in 30-60 minutes. Rushing defeats the purpose -- the goal is to build habits, not check boxes.

---

## Lesson Index

### Module 1: Core Vim Mastery

The foundation. These lessons cover the grammar of Vim: motions, operators, text objects, and the systems that make Vim's editing model uniquely powerful.

| Lesson | Title | Focus |
|---|---|---|
| 01 | Motions Mastery | Horizontal and vertical motions, word/WORD navigation, line motions, `f`/`t`/`;`/`,`, scrolling, and efficient cursor placement |
| 02 | Operators & Combos | `d`, `c`, `y`, `>`, `<`, `=`, `gq`, `gu`, `gU`, and how operators compose with motions and counts |
| 03 | Text Objects Deep Dive | Inner/around (`i`/`a`) text objects for words, sentences, paragraphs, quotes, brackets, tags, and Treesitter nodes |
| 04 | Visual Mode Mastery | Character, line, and block visual modes; visual selection techniques; reselection with `gv`; practical visual editing patterns |
| 05 | Registers & Clipboard | Named registers, the unnamed register, the black hole register, system clipboard integration, expression register, and register workflows |
| 06 | Marks, Jumps & Navigation | Local marks, global marks, the jump list, the change list, `gd`, `gf`, alternate file, and tag navigation |

### Module 2: Efficiency & Power Features

Intermediate techniques that multiply your editing speed. These lessons focus on automation, multi-file workflows, and advanced editing commands.

| Lesson | Title | Focus |
|---|---|---|
| 07 | Search & Replace | `/`, `?`, `*`, `#`, `:substitute` with flags and ranges, `\v` very-magic mode, regex groups, search-and-replace across files |
| 08 | Macros & Automation | Recording and replaying macros, recursive macros, editing macro registers, practical automation patterns |
| 09 | Buffers, Windows & Tabs | Buffer management, window splits and resizing, tab pages, argument list, and multi-file navigation strategies |
| 10 | Command-Line Mode & Ex Commands | `:normal`, `:global`, `:read`, `:write`, ranges, filters, shell integration, and batch editing with Ex commands |
| 11 | Advanced Editing Patterns | Dot formula, counts vs. motions, undo branches, visual block inserts, substitution tricks, and compound editing techniques |

### Module 3: Plugin Mastery

Unlock the full potential of your plugin stack. These lessons go beyond default keybindings and teach you to use each plugin like a power user.

| Lesson | Title | Focus |
|---|---|---|
| 12 | Telescope Power User | Live grep, file search, buffer picking, custom pickers, action mappings, extensions, and integrating Telescope into daily workflow |
| 13 | LSP Workflow Mastery | Go-to-definition, references, rename, code actions, hover, diagnostics, formatting, and building an LSP-driven editing flow |
| 14 | Treesitter & Code Navigation | Incremental selection, Treesitter text objects, Aerial outline navigation, syntax-aware motions, and structural editing |
| 15 | Completion & Snippets | nvim-cmp configuration, source priority, snippet expansion and traversal, custom snippets, and completion workflow optimization |

### Module 4: Real-World Workflows

Putting it all together. These lessons simulate real editing sessions in Python, DevOps, and timed challenges.

| Lesson | Title | Focus |
|---|---|---|
| 16 | Python Development Workflow | Navigating Python codebases, refactoring with LSP, debugging integration, virtual environment awareness, and Pythonic editing patterns |
| 17 | DevOps & Config Files | Editing YAML, JSON, TOML, Dockerfiles, and shell scripts; multi-file search-and-replace; working with structured data |
| 18 | Speed Run & Vim Golf | Timed editing challenges, competitive Vim golf problems, optimization of keystrokes, and measuring your efficiency |

---

## Key Configuration Assumptions

The lessons assume the following keybindings and settings. If your configuration differs, adjust the instructions accordingly.

### Leader Key

```
vim.g.mapleader = " "
```

**Space** is used as the leader key throughout all lessons.

### Escape Mapping

```
vim.keymap.set("i", "kj", "<Esc>")
```

All lessons instruct you to exit insert mode with `kj`. If you use a different mapping (such as `jk` or `jj`), substitute your own.

### Common Keybindings Referenced

| Keybinding | Action |
|---|---|
| `<leader>ff` | Telescope find files |
| `<leader>fg` | Telescope live grep |
| `<leader>fb` | Telescope buffers |
| `<leader>e` | Toggle file explorer |
| `gd` | Go to definition (LSP) |
| `gr` | Go to references (LSP) |
| `K` | Hover documentation (LSP) |
| `<leader>ca` | Code action (LSP) |
| `<leader>rn` | Rename symbol (LSP) |
| `]d` / `[d` | Next / previous diagnostic |
| `<leader>xx` | Toggle Trouble diagnostics |
| `<leader>a` | Toggle Aerial outline |

If your keybindings differ, the underlying commands and concepts still apply -- only the keys change.

---

## Difficulty Ratings

Each lesson and individual exercise is tagged with a difficulty rating:

| Rating | Level | Meaning |
|---|---|---|
| * | Beginner | Fundamental concept; should feel comfortable quickly |
| ** | Intermediate | Requires combining multiple concepts; takes practice |
| *** | Advanced | Demands fluency with prior material; expect to revisit |
| **** | Expert | Complex, multi-step challenges; real-world complexity |
| ***** | Master | Vim golf and optimization problems; minimal keystroke solutions |

Do not skip lower-rated exercises. The star system reflects complexity, not importance. Mastery of one-star fundamentals is what makes five-star challenges possible.

---

## Tips for Getting the Most Out of This Course

1. **Do not copy-paste.** Type every command yourself. Muscle memory only develops through repetition.

2. **Enable hardtime.nvim.** It will force you to break bad habits (like holding `j` to scroll) and adopt efficient motions. The discomfort is temporary; the improvement is permanent.

3. **Repeat lessons.** Coming back to an earlier lesson after completing later ones will reveal nuances you missed the first time.

4. **Use a dedicated practice session.** Do not try to learn new techniques while working on a deadline. Set aside focused practice time, then integrate what you learned into real work.

5. **Read the help.** When a lesson mentions a command, run `:help <command>` in Neovim. The built-in documentation is thorough and authoritative.

6. **Track your progress.** Note which exercises gave you trouble and revisit them after a few days. Spaced repetition accelerates learning.

7. **Customize after understanding.** Resist the urge to remap or configure until you understand the default behavior. Defaults exist for reasons that only become clear with experience.

8. **Think in operations, not keystrokes.** Vim's power comes from composing operators, motions, and text objects. When you catch yourself pressing the same key repeatedly, stop and find the composable alternative.

---

## License

This course material is provided for personal educational use.
