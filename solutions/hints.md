# Neovim Masterclass - Hints & Solutions

Hints for the most challenging exercises. Try to solve them yourself first!

---

## Lesson 01: Motions Mastery

### Challenge: Speed Navigation (★★★)

**Goal:** Navigate a 200-line file hitting 10 marked targets in under 30 seconds using only motions (no search).

**Step-by-step keystroke sequence:**

1. `gg` -- Jump to the top of the file (line 1).
2. `15j` -- Move down 15 lines to reach the first target area. Use counted motions rather than holding `j`.
3. `f(` -- Jump forward to the first `(` on the line to land on the target character.
4. `}` -- Jump to the next blank line (paragraph boundary), which positions you near the second target.
5. `w` or `W` -- Move forward by word/WORD to fine-tune position within the line.
6. `42G` -- Jump directly to line 42 using an absolute line address. Use this whenever you know the line number.
7. `$` -- Move to the end of the current line if the target is at the end.
8. `%` -- If on a bracket, jump to the matching bracket. Useful when targets are paired delimiters.
9. `]]` -- Jump to the next section/function boundary (next `{` in column 0).
10. `L` -- Jump to the last visible line on the screen, then fine-tune with `k`/`j`.
11. `Ctrl-d` -- Scroll down half a page to bring the next target region into view.
12. `e` -- Move to the end of the current word to land precisely on the target character.
13. `G` -- Jump to the last line of the file for the final target.

**Why these keystrokes work:**

- Counted motions (`15j`, `42G`) cover large distances instantly.
- Character motions (`f`, `t`, `w`, `e`, `$`) do precise within-line positioning.
- Paragraph/section jumps (`}`, `]]`) exploit document structure.
- Screen-relative jumps (`H`, `M`, `L`) reduce mental math.

**Alternative approach:**

Use relative line numbers (`:set relativenumber`) so you can always see the exact count needed for `j`/`k` motions. Combine with `f`/`t` for column precision. For example, if the target is 23 lines below on the letter `d`, type `23jfd` -- two motions, done.

---

## Lesson 02: Operators & Combos

### Challenge: Complex Edit (★★★)

**Goal:** Restructure a block of code using only operator + motion combos (no visual mode, no ex commands).

**Step-by-step keystroke sequence:**

1. `das` -- Delete the entire sentence under the cursor (operator `d` + text object `as`). This removes the first block that needs relocating.
2. `}` -- Move to the end of the current paragraph.
3. `P` -- Paste the deleted sentence above the current line.
4. `>>` -- Indent the pasted line one level to match the new context.
5. `d2j` -- Delete the current line plus the next 2 lines (3 lines total). This removes the second block.
6. `{` -- Move up to the previous paragraph boundary.
7. `p` -- Paste the deleted lines below.
8. `3==` -- Auto-indent the 3 pasted lines to fix alignment.
9. `cw` -- Change the word under cursor to type the new function name.
10. Type the replacement text, then `Esc`.
11. `gUiw` -- Uppercase the entire word (operator `gU` + text object `iw`). Useful if renaming to a constant.
12. `.` -- Repeat the last change. If multiple similar edits are needed, `.` replays the most recent operator combo.

**Why these keystrokes work:**

- `d{motion}` deletes and stores in the default register in one step -- cut-and-paste without visual mode.
- `c{motion}` combines delete + insert, saving a separate `i` keystroke.
- `gU`, `gu`, `g~` are operator commands that transform case without leaving normal mode.
- `.` (dot) repeats the last compound change, so `cw`+replacement+`Esc` becomes repeatable.

**Alternative approach:**

Use `"ad{motion}` and `"ap` to store in named register `a`, preventing the default register from being clobbered by intermediate deletes. This is safer when performing multiple cut-paste operations.

---

## Lesson 03: Text Objects Deep Dive

### Challenge: Complex Nested Editing (★★★)

**Goal:** Edit deeply nested structures (e.g., JSON 4 levels deep, or nested function calls) using only text objects.

**Step-by-step keystroke sequence:**

1. Position cursor anywhere inside the innermost nested structure.
2. `ci"` -- Change inside the innermost quoted string. Type the replacement, then `Esc`.
3. `va{` -- Visually select around the enclosing `{}` block (one level up).
4. `Esc` -- Cancel selection (just verifying scope).
5. `da{` -- Delete the entire `{}` block including braces.
6. `ci(` -- Change inside the parentheses that wrapped around the deleted block.
7. Type the new argument, then `Esc`.
8. `2di[` -- This does NOT work as a count on text objects. Instead:
9. `d2i[` -- Also not standard. The correct approach: `di[` to delete inside the nearest `[]`, then reposition if needed.
10. For truly deep nesting, use repeated `a` text objects: `va(` selects the inner parens, then `a(` again (in visual mode) expands to the next level out.

**The key technique for nested structures:**

```
cursor here:  func(outer(inner("target")))
                                 ^
ci"    -> changes "target"
ci(    -> changes inner("target") contents -> inner level
2f(ci( -> not ideal; instead reposition then ci(
```

**Recommended approach for 4-level nesting:**

1. `ci"` -- Edit innermost string.
2. `Esc`, then `ci(` -- Edit the contents of the immediate parentheses.
3. `Esc`, then `F(` to move to the outer `(`, then `lci(` -- Edit the next level.
4. Repeat outward as needed.

**Alternative approach:**

In visual mode, `v` then repeatedly press `a(` to grow the selection outward level by level. Once the desired scope is highlighted, apply the operator (`d`, `c`, `y`). This "growing selection" technique is the most reliable way to handle unknown nesting depth.

---

## Lesson 04: Visual Mode Mastery

### Challenge: Multi-Cursor Column Edit (★★★)

**Goal:** Use visual block mode to edit a table or aligned data across many lines simultaneously.

**Step-by-step keystroke sequence:**

1. `Ctrl-v` -- Enter visual block mode.
2. `30j` -- Extend the block selection down 30 lines (or however many rows the table has).
3. `e` -- Extend selection to the end of the current word on each line.
4. `c` -- Change the selected block. All selected text on every line is deleted and you enter insert mode.
5. Type the replacement text. It appears on the first line only -- this is normal.
6. `Esc` -- Exit insert mode. The replacement text is now applied to ALL 30 lines.

**For inserting a new column:**

1. `Ctrl-v` -- Enter visual block mode.
2. `30j` -- Select down all rows.
3. `I` (capital i) -- Enter insert mode at the left edge of the block on every line.
4. Type the new column content (e.g., `| value |`).
5. `Esc` -- The insertion appears on all selected lines.

**For appending to line ends of varying length:**

1. `Ctrl-v` -- Visual block mode.
2. `30j` -- Select all rows.
3. `$` -- Extend selection to end of each line (block now has ragged right edge).
4. `A` (capital a) -- Append after the end of each line.
5. Type the suffix text.
6. `Esc` -- Applied to all lines.

**Why `$` matters:** Without `$`, block mode uses a fixed column width. With `$`, it adapts to each line's actual length, letting you append to lines of different lengths.

**Alternative approach:**

For complex per-line transformations, consider a substitution (`:.,+30s/pattern/replace/`) or a macro (Lesson 08) instead of visual block. Block mode excels at columnar/tabular edits but struggles when each line needs different changes.

---

## Lesson 05: Registers & Clipboard

### Challenge: Multi-Register Juggling (★★★)

**Goal:** Rearrange 5+ blocks of text using named registers without any content loss.

**Step-by-step keystroke sequence:**

1. Navigate to block A.
2. `"ayip` -- Yank inside paragraph into register `a`.
3. Navigate to block B.
4. `"byip` -- Yank inside paragraph into register `b`.
5. Navigate to block C.
6. `"cyip` -- Yank inside paragraph into register `c`.
7. Navigate to block D.
8. `"dyip` -- Yank inside paragraph into register `d`.
9. Navigate to block E.
10. `"eyip` -- Yank inside paragraph into register `e`.
11. Now rearrange. Go to the target location for block C:
12. `"cp` -- Paste register `c` below.
13. Go to the next target location:
14. `"ap` -- Paste register `a` below.
15. Continue with `"ep`, `"bp`, `"dp` in the desired order.

**Key insight about registers:**

- Named registers `a-z` persist until overwritten. You can yank into all 26.
- Uppercase `"Ayip` APPENDS to register `a` instead of replacing -- useful for collecting scattered lines.
- `"0` always holds the last yank (not delete). Use `"0p` to paste what you yanked even after deleting something.
- `""` is the default register (last delete or yank).
- `"+` and `"*` are the system clipboard registers.

**Verification:**

`:registers` or `:reg` -- Displays the contents of all registers so you can confirm what is stored where before pasting.

**Alternative approach:**

Use the append trick: `"Ayy` on multiple non-contiguous lines to accumulate them all into register `a`, then paste once with `"ap`. This avoids needing multiple named registers when you are collecting lines to one destination.

---

## Lesson 06: Marks, Jumps & Navigation

### Challenge: Precision Bookmarking Workflow (★★★)

**Goal:** Set up a mark-based workflow to jump between 4+ locations across multiple files while editing.

**Step-by-step keystroke sequence:**

1. Open the main file. Navigate to the function signature you keep returning to.
2. `mA` -- Set global mark `A` (uppercase = global, works across files).
3. Open the test file (`:e tests/test_main.py`). Navigate to the test function.
4. `mB` -- Set global mark `B`.
5. Open the config file. Navigate to the relevant setting.
6. `mC` -- Set global mark `C`.
7. Open the data file. Navigate to the sample data.
8. `mD` -- Set global mark `D`.
9. Now work: edit in the current file, then:
10. `` `A `` -- Jump to the exact cursor position of mark `A` (main file, function signature).
11. Make your edit. Then `` `B `` to jump to the test.
12. `` Ctrl-o `` -- Jump back to the previous location (the jump list).
13. `` Ctrl-i `` -- Jump forward again.
14. `` `C `` -- Jump to the config. Edit. `` `A `` -- Back to main.

**Lowercase vs uppercase marks:**

- `ma` through `mz` -- Local to the current buffer. Use for jumping within a file.
- `mA` through `mZ` -- Global. The mark remembers the file, line, and column.
- `` `a `` -- Jump to exact position (line + column).
- `'a` -- Jump to the beginning of the marked line.

**Complement with the jump list:**

- `:jumps` -- View the jump list.
- `Ctrl-o` / `Ctrl-i` -- Navigate backward/forward through jumps.
- Every `` ` `` mark jump, `/search`, `G`, and similar motions add to the jump list automatically.

**Alternative approach:**

Use Harpoon (a Neovim plugin) for a more dynamic mark-like workflow, or use the changelist (`g;` and `g,`) to jump to recent edit locations without setting marks manually. The changelist is particularly useful because it automatically tracks where you made changes.

---

## Lesson 07: Search & Replace

### Challenge: Complex Multi-Pattern Refactor (★★★)

**Goal:** Perform a codebase-wide refactor using advanced substitution patterns (capture groups, conditional replacement, lookahead).

**Step-by-step keystroke sequence:**

1. **Rename with capture groups:**
   ```
   :%s/get_\(\w\+\)_data/fetch_\1_info/g
   ```
   - `\(\w\+\)` captures one or more word characters into `\1`.
   - Transforms `get_user_data` to `fetch_user_info`, `get_order_data` to `fetch_order_info`, etc.

2. **Swap two function arguments:**
   ```
   :%s/func(\(\w\+\), \(\w\+\))/func(\2, \1)/g
   ```
   - `\1` and `\2` capture each argument. The replacement reverses them.

3. **Conditional replacement with \= (expression register):**
   ```
   :%s/status: \(\d\+\)/\=submatch(1) > 400 ? 'status: error' : 'status: ok'/g
   ```
   - `\=` introduces a Vimscript expression in the replacement.
   - `submatch(1)` retrieves the first capture group within the expression.

4. **Add a line above every match (using `\r`):**
   ```
   :%s/def \(\w\+\)(/@decorator\rdef \1(/g
   ```
   - `\r` inserts a newline in the replacement. This adds `@decorator` on a line above each function definition.

5. **Multi-file substitution:**
   ```
   :args **/*.py
   :argdo %s/old_name/new_name/ge | update
   ```
   - `:args **/*.py` loads all Python files into the argument list.
   - `:argdo` runs the substitution on every file. The `e` flag suppresses errors when a file has no matches. `| update` saves each file.

**Why `\v` (very magic) helps:**

```
:%s/\vget_(\w+)_data/fetch_\1_info/g
```
With `\v`, you do not need to escape `(`, `)`, `+`, etc. This is much more readable for complex patterns.

**Alternative approach:**

For renaming symbols in code, the LSP rename (Lesson 13) is more semantically accurate. Use `:s` for patterns that are not language symbols (e.g., comments, strings, config values) or when LSP is unavailable.

---

## Lesson 08: Macros & Automation

### Challenge: Recursive Macro with Conditional Logic (★★★)

**Goal:** Record a macro that processes every line in a file, applying different edits based on line content, and stops automatically at end-of-file.

**Step-by-step keystroke sequence:**

1. `gg` -- Go to line 1.
2. `qaqqqa` -- Clear register `a` first (`qaq`), then start recording into `a` (`qa`).
3. `0` -- Move to the beginning of the line.
4. `/^\s*#\|^\s*$` then `Enter` -- Search for the next comment or blank line (to skip; or use for conditional logic).
5. Instead, for conditional editing, use a simpler approach:
   ```
   0f:dt;A,Esc
   ```
   - `0` -- Start of line.
   - `f:` -- Find the colon (only proceeds if colon exists; macro stops if `f` fails).
   - `dt;` -- Delete from colon to semicolon.
   - `A,` -- Append a comma at end of line.
   - `Esc` -- Return to normal mode.
6. `j` -- Move to the next line.
7. `@a` -- Call macro `a` recursively (it has not finished recording yet, but this creates a self-calling loop).
8. `q` -- Stop recording.
9. `@a` -- Execute the macro. It will process each line and recurse to the next, automatically stopping when a motion fails (e.g., `j` at end of file or `f:` on a line without `:`).

**Why recursive macros stop:**

Any motion failure inside a macro aborts the entire macro. Since `@a` is the last step, the recursion naturally terminates when `j` fails at the last line or `f:` fails on a line without a colon.

**Making it more robust with `:normal`:**

```
:g/pattern/normal @a
```
This runs macro `a` only on lines matching `pattern`, skipping non-matching lines rather than aborting.

**Alternative approach:**

For truly conditional logic, use `:g` and `:v`:
```
:g/^ERROR/s/$/  -- NEEDS REVIEW/
:v/^ERROR/s/$/  -- OK/
```
`:g` operates on matching lines; `:v` operates on non-matching lines. This is often cleaner than encoding conditionals into a macro.

---

## Lesson 09: Buffers, Windows & Tabs

### Challenge: Complex Layout Management (★★★)

**Goal:** Build a custom IDE-like layout with specific files in specific positions and resize windows precisely.

**Step-by-step keystroke sequence:**

1. `:e main.py` -- Open the primary file.
2. `:vsplit tests/test_main.py` -- Vertical split with test file on the left.
3. `Ctrl-w l` -- Move cursor to the right window (main.py).
4. `:split config.yaml` -- Horizontal split; config opens above main.py.
5. `Ctrl-w j` -- Move to the lower-right window (main.py).
6. `:split output.log` -- Another horizontal split above main.py.
7. Now you have 4 windows: test (left), config (upper-right), log (middle-right), main (lower-right).

**Resize precisely:**

8. `Ctrl-w l` -- Focus the right column.
9. `:vertical resize 80` -- Set the right column to exactly 80 columns.
10. `Ctrl-w k` -- Move to config window.
11. `:resize 10` -- Set config window to 10 lines tall.
12. `Ctrl-w =` -- Alternatively, equalize all window sizes.

**Quick window rearrangement:**

- `Ctrl-w r` -- Rotate windows downward/rightward within the current row/column.
- `Ctrl-w R` -- Rotate in the opposite direction.
- `Ctrl-w x` -- Exchange current window with the next one.
- `Ctrl-w H` -- Move the current window to the far left (full height vertical split).
- `Ctrl-w K` -- Move the current window to the top (full width horizontal split).

**Tab workflow for contexts:**

13. `:tabnew` -- Create a new tab for a different task context.
14. `:tabmove 0` -- Move the current tab to position 0 (first).
15. `gt` / `gT` -- Switch between tabs (next/previous).
16. `:tabdo %s/old/new/ge` -- Run a substitution across all tabs.

**Alternative approach:**

Define a layout function in your `init.lua`:
```lua
vim.api.nvim_create_user_command('DevLayout', function()
  vim.cmd('edit main.py')
  vim.cmd('vsplit tests/test_main.py')
  vim.cmd('wincmd l')
  vim.cmd('split config.yaml')
  vim.cmd('wincmd j')
  vim.cmd('vertical resize 80')
end, {})
```
Then `:DevLayout` rebuilds your workspace in one command.

---

## Lesson 10: Command-Line Mode

### Challenge: Scripted Batch Processing (★★★)

**Goal:** Write a command-line sequence that processes multiple files with different transformations, using ranges, global commands, and chaining.

**Step-by-step keystroke sequence:**

1. **Range-based editing with offsets:**
   ```
   :/^class/,/^class/+5 s/self\./this./g
   ```
   - From the first `class` line to 5 lines after the next `class` line, replace `self.` with `this.`.

2. **Global command with inverse match and delete:**
   ```
   :g!/TODO\|FIXME\|HACK/d
   ```
   - Delete every line that does NOT contain `TODO`, `FIXME`, or `HACK`. This extracts only the comment tags.

3. **Chain multiple commands with `|`:**
   ```
   :%s/\s\+$//e | %s/\t/    /ge | retab
   ```
   - Strip trailing whitespace, replace tabs with 4 spaces, then retab. All in one command line.

4. **Use `:g` to run normal mode commands on matching lines:**
   ```
   :g/^import/normal A  # type: ignore
   ```
   - On every line starting with `import`, append `  # type: ignore`.

5. **Read command output into buffer:**
   ```
   :r !date +\%Y-\%m-\%d
   ```
   - Insert today's date below the cursor.

6. **Filter lines through external command:**
   ```
   :%!sort -u
   ```
   - Sort the entire file and remove duplicates using the system `sort` command.

7. **Batch file processing:**
   ```
   :args **/*.md
   :argdo g/^$/d | update
   ```
   - Remove all blank lines from every markdown file and save.

**Power of `:g` combined with `:m` (move):**
```
:g/^#/m$
```
Move all heading lines to the end of the file. `:g` iterates top to bottom, and `:m$` moves each matching line to the last line.

**Alternative approach:**

Write a Lua function for complex batch operations:
```
:lua for _, f in ipairs(vim.fn.glob('**/*.py', false, true)) do vim.cmd('edit ' .. f) vim.cmd('%s/old/new/ge') vim.cmd('update') end
```

---

## Lesson 11: Advanced Editing Patterns

### Challenge: Complex Refactoring Without Plugins (★★★)

**Goal:** Perform a multi-step refactoring (extract function, rename, update call sites) using only built-in Vim features.

**Step-by-step keystroke sequence:**

**Step 1: Extract a block into a new function.**

1. Navigate to the block of code to extract.
2. `V` then select the lines (e.g., `5j` to select 6 lines).
3. `d` -- Delete (cut) the selected lines.
4. Navigate to where the new function should be defined (e.g., end of file: `G`).
5. `O` -- Open a line above and type the function signature:
   ```
   def extracted_function(arg1, arg2):
   ```
6. `Esc`, then `p` -- Paste the cut block below the signature.
7. `V5j>` -- Select the pasted lines and indent them one level.
8. `o` -- Open a line below, type `return result`, `Esc`.

**Step 2: Replace the original block with a function call.**

9. Navigate back to where the block was removed (use `Ctrl-o` or `` `" ``).
10. `O` -- Open a line and type the function call:
    ```
    result = extracted_function(arg1, arg2)
    ```
11. `Esc`.

**Step 3: Find and update other call sites with the same pattern.**

12. Yank the original code pattern to search for it:
    ```
    /\voriginal_pattern
    ```
13. Use `cgn` workflow:
    - `/pattern` -- Search for occurrences.
    - `cgn` -- Change the next search match. Type the replacement. `Esc`.
    - `n` -- Go to next match. Review it.
    - `.` -- If it should be replaced, press `.` to repeat the change.
    - `n` -- Skip to next if no change needed.

**Why `cgn` is powerful:**

`cgn` combines change (`c`) with "search match" motion (`gn`). After the first change, `.` repeats it on the next `n` match. This gives you interactive, repeatable search-and-replace with full control -- replace with `.`, skip with `n`.

**Alternative approach:**

Use the quickfix list for project-wide refactoring:
```
:vimgrep /pattern/ **/*.py
:copen
:cdo s/pattern/replacement/ge | update
```
`:cdo` runs the substitution on every file in the quickfix list.

---

## Lesson 12: Telescope Power User

### Challenge: Custom Finder Pipeline (★★★)

**Goal:** Build a custom Telescope picker that chains multiple filters, uses a custom previewer, and integrates with your project structure.

**Step-by-step approach:**

1. **Create a custom picker in your Neovim config:**

```lua
-- In ~/.config/nvim/lua/custom/telescope.lua
local pickers = require('telescope.pickers')
local finders = require('telescope.finders')
local conf = require('telescope.config').values
local actions = require('telescope.actions')
local action_state = require('telescope.actions.state')

local function project_todos(opts)
  opts = opts or {}
  pickers.new(opts, {
    prompt_title = 'Project TODOs',
    finder = finders.new_oneshot_job(
      { 'rg', '--line-number', '--no-heading', 'TODO|FIXME|HACK', '--glob', '!node_modules' },
      opts
    ),
    sorter = conf.generic_sorter(opts),
    previewer = conf.grep_previewer(opts),
    attach_mappings = function(prompt_bufnr, map)
      -- Custom action: mark TODO as done
      map('i', '<C-d>', function()
        local entry = action_state.get_selected_entry()
        actions.close(prompt_bufnr)
        -- Navigate to the line and comment it out
        vim.cmd('edit +' .. entry.lnum .. ' ' .. entry.filename)
        vim.cmd('normal! I-- DONE: ')
      end)
      return true
    end,
  }):find()
end
```

2. **Bind it to a key:**
```lua
vim.keymap.set('n', '<leader>ft', project_todos, { desc = 'Find TODOs' })
```

3. **Chain with live grep for dynamic filtering:**
```lua
-- Use Telescope's built-in live_grep with additional args
require('telescope.builtin').live_grep({
  additional_args = function()
    return { '--glob', '*.py', '--glob', '!*test*' }
  end,
  prompt_title = 'Grep Python (no tests)',
})
```

4. **Multi-step picker (file type then content):**
```lua
-- First pick a file type, then grep within that type
local function scoped_grep()
  vim.ui.select({ 'py', 'lua', 'js', 'yaml' }, { prompt = 'File type:' }, function(ft)
    if ft then
      require('telescope.builtin').live_grep({
        type_filter = ft,
        prompt_title = 'Grep in *.' .. ft,
      })
    end
  end)
end
```

**Key Telescope actions to know:**

- `Ctrl-x` -- Open in horizontal split.
- `Ctrl-v` -- Open in vertical split.
- `Ctrl-t` -- Open in new tab.
- `Ctrl-q` -- Send all results to quickfix list.
- `Tab` -- Toggle selection; `Ctrl-q` sends only selected items.

**Alternative approach:**

Use `fzf-lua` as a drop-in replacement if Telescope feels slow on large codebases. The API is similar but uses fzf's C implementation for filtering, which is significantly faster for projects with 100k+ files.

---

## Lesson 13: LSP Workflow

### Challenge: Full Refactoring Cycle with LSP (★★★)

**Goal:** Perform a complete refactoring using LSP features: diagnose, rename, extract, fix, all without leaving Neovim.

**Step-by-step keystroke sequence:**

1. **Diagnose the issue:**
   - `]d` -- Jump to the next diagnostic (error/warning).
   - `Ctrl-w d` or `vim.diagnostic.open_float()` -- View the full diagnostic message in a floating window.
   - `[d` -- Jump to the previous diagnostic if you overshoot.

2. **Go to definition to understand the code:**
   - `gd` -- Go to definition of the symbol under cursor.
   - `gD` -- Go to declaration.
   - `gr` -- Find all references to the symbol.
   - `gi` -- Go to implementation (useful for interfaces).

3. **Rename the symbol across the project:**
   - Position cursor on the symbol to rename.
   - `<leader>rn` (or your configured keybinding for `vim.lsp.buf.rename()`).
   - Type the new name in the prompt, press `Enter`.
   - The LSP renames every occurrence across all files in the project, including imports.

4. **Apply a code action (auto-fix):**
   - `<leader>ca` (or your binding for `vim.lsp.buf.code_action()`).
   - Select from the list: "Add missing import", "Extract to function", "Remove unused variable", etc.
   - The LSP applies the transformation.

5. **Review changes before saving:**
   - `:bufdo diffthis` -- Not practical. Instead:
   - `:wa` -- Save all modified buffers.
   - In a terminal split: `git diff` to review what the LSP changed.
   - Or use `:Gitsigns diffthis` if gitsigns is installed.

6. **Format the file:**
   - `<leader>f` (or your binding for `vim.lsp.buf.format()`).
   - Alternatively, enable format-on-save in your config:
     ```lua
     vim.api.nvim_create_autocmd('BufWritePre', {
       callback = function() vim.lsp.buf.format() end,
     })
     ```

**Key LSP keybindings to have configured:**

| Action              | Recommended Binding | Lua Function                   |
|---------------------|--------------------|---------------------------------|
| Go to definition    | `gd`               | `vim.lsp.buf.definition()`     |
| Find references     | `gr`               | `vim.lsp.buf.references()`     |
| Rename              | `<leader>rn`       | `vim.lsp.buf.rename()`         |
| Code action         | `<leader>ca`       | `vim.lsp.buf.code_action()`    |
| Hover documentation | `K`                | `vim.lsp.buf.hover()`          |
| Signature help      | `Ctrl-k`           | `vim.lsp.buf.signature_help()` |
| Format              | `<leader>f`        | `vim.lsp.buf.format()`         |

**Alternative approach:**

For large-scale renames where LSP rename is too conservative (e.g., renaming across multiple unrelated projects), fall back to the search-and-replace approach from Lesson 07 (`:argdo %s/old/new/ge | update`).

---

## Lesson 14: Treesitter & Navigation

### Challenge: AST-Aware Editing (★★★)

**Goal:** Use Treesitter-powered motions and selections to navigate and edit code by its syntactic structure rather than text patterns.

**Step-by-step keystroke sequence:**

1. **Incremental selection (expanding by syntax node):**
   - `gnn` -- Start Treesitter selection at the current node (e.g., a variable name).
   - `gnm` (or your configured "increment" key) -- Expand to the parent node (e.g., the full expression).
   - Repeat to expand further: statement, block, function body, function definition.
   - Decrement key to shrink the selection back down.

   Typical config:
   ```lua
   require('nvim-treesitter.configs').setup({
     incremental_selection = {
       enable = true,
       keymaps = {
         init_selection = 'gnn',
         node_incremental = 'grn',
         scope_incremental = 'grc',
         node_decremental = 'grm',
       },
     },
   })
   ```

2. **Treesitter text objects (move by function, class, etc.):**
   - `]m` -- Jump to the next function/method start.
   - `]M` -- Jump to the next function/method end.
   - `]]` -- Jump to the next class start.
   - `][` -- Jump to the next class end.
   - `[m`, `[M`, `[[`, `[]` -- The backward equivalents.

3. **Use Treesitter text objects with operators:**
   - `daf` -- Delete around the current function (requires nvim-treesitter-textobjects).
   - `cif` -- Change inside the current function body.
   - `yac` -- Yank around the current class.
   - `vic` -- Visually select inside the current class.

4. **Swap nodes:**
   - `<leader>s` (configured for swap_next) -- Swap the current parameter/argument with the next one.
   - `<leader>S` (configured for swap_previous) -- Swap with the previous one.

   Example: `func(a, b, c)` with cursor on `a`, pressing `<leader>s` yields `func(b, a, c)`.

**Why Treesitter-aware editing matters:**

Text objects like `i"` or `i(` are delimiter-based -- they break on nested or unusual formatting. Treesitter-based text objects understand the actual parse tree, so `daf` correctly deletes an entire function even if it contains strings with unmatched parentheses, multi-line arguments, or decorators.

**Alternative approach:**

If Treesitter textobjects are not configured, use the `:InspectTree` command (built into Neovim 0.9+) to view the syntax tree, then manually navigate using `/` search to find node boundaries. Less efficient but works without extra plugins.

---

## Lesson 15: Completion & Snippets

### Challenge: Custom Snippet with Dynamic Transforms (★★★)

**Goal:** Create a LuaSnip snippet that adapts its output based on context (filename, cursor position, user input) and includes multiple choice nodes and dynamic nodes.

**Step-by-step approach:**

1. **Define the snippet in your LuaSnip config:**

```lua
local ls = require('luasnip')
local s = ls.snippet
local t = ls.text_node
local i = ls.insert_node
local f = ls.function_node
local c = ls.choice_node
local d = ls.dynamic_node
local sn = ls.snippet_node

ls.add_snippets('python', {
  s('cls', {
    -- Choice: regular class or dataclass
    c(1, {
      t('class '),
      t('@dataclass\nclass '),
    }),
    -- Class name (user types it)
    i(2, 'ClassName'),
    -- Dynamic: base class from function node
    f(function(args)
      -- If class name ends with 'Error', auto-inherit Exception
      if args[1][1]:match('Error$') then
        return '(Exception)'
      else
        return ''
      end
    end, { 2 }),
    t({ ':', '    ' }),
    -- Docstring using the class name
    t('"""'),
    f(function(args)
      return args[1][1] .. ' class.'
    end, { 2 }),
    t({ '"""', '    ' }),
    -- Choice: common patterns for the body
    c(3, {
      sn(nil, {
        t('def __init__(self, '),
        i(1, 'args'),
        t({ '):', '        ' }),
        i(2, 'pass'),
      }),
      sn(nil, {
        i(1, 'pass'),
      }),
    }),
    t({ '', '    ' }),
    i(0),  -- Final cursor position
  }),
})
```

2. **Using the snippet:**
   - Type `cls` and trigger completion (e.g., `Ctrl-space` or `Tab`).
   - `Ctrl-l` / `Ctrl-h` -- Cycle through choice node options (regular class vs dataclass).
   - Type the class name (e.g., `ValueError`). The base class `(Exception)` appears automatically.
   - `Tab` -- Jump to the next insert node.
   - `Ctrl-l` to choose between `__init__` body or `pass`.
   - `Tab` to reach the final cursor position.

3. **Key LuaSnip node types:**

| Node            | Purpose                                     |
|-----------------|---------------------------------------------|
| `t(text)`       | Static text                                 |
| `i(n, default)` | Insert node (user types here)               |
| `f(fn, args)`   | Function node (computed from other nodes)   |
| `c(n, choices)`  | Choice node (cycle with Ctrl-l/Ctrl-h)     |
| `d(n, fn, args)` | Dynamic node (generates snippet nodes)     |
| `sn(n, nodes)`  | Snippet node (nested snippet inside choice) |

**Alternative approach:**

Use `vim.snippet` (built-in since Neovim 0.10) for simpler VSCode-style snippets stored in JSON, reserving LuaSnip for complex dynamic snippets. The built-in snippet engine handles basic tabstops and placeholders without any plugin.

---

## Lesson 16: Python Dev Workflow

### Challenge: Full Debug and Test Cycle (★★★)

**Goal:** Run tests, interpret failures, navigate to failing code, fix, re-run -- all without leaving Neovim.

**Step-by-step keystroke sequence:**

1. **Run the test suite from within Neovim:**
   ```
   :!pytest tests/ -x --tb=short 2>&1 | head -50
   ```
   Or, with neotest (recommended):
   - `<leader>tn` -- Run the nearest test.
   - `<leader>tf` -- Run the current test file.
   - `<leader>ts` -- Run the entire test suite.

2. **Interpret the failure:**
   - `<leader>to` -- Open neotest output in a floating window.
   - Read the traceback. Note the file and line number.

3. **Navigate to the failing code:**
   - `gd` on the function name in the traceback, or:
   - `gF` -- Go to the file and line under cursor (Neovim parses `filename:line` patterns).
   - Alternatively, `:e +42 src/module.py` to open at line 42.

4. **Understand the context:**
   - `K` -- Hover to see the type/documentation of the relevant symbol.
   - `gr` -- Find all references to see how this function is called elsewhere.
   - `[d` / `]d` -- Check if there are LSP diagnostics nearby.

5. **Fix the code:**
   - Make the edit. Use `ciw`, `cc`, or whichever operator-motion is appropriate.
   - `<leader>ca` -- Check if LSP offers a code action (auto-import, type fix, etc.).

6. **Re-run just the failing test:**
   - `<leader>tn` -- Run nearest test again (cursor is already in the right file from step 3).
   - Or: `:!pytest tests/test_module.py::test_specific_case -x`

7. **Debug with DAP if needed:**
   - Set a breakpoint: `<leader>db` (calls `require('dap').toggle_breakpoint()`).
   - Start debugging: `<leader>dc` (calls `require('dap').continue()`).
   - Step through: `<leader>ds` (step over), `<leader>di` (step into), `<leader>do` (step out).
   - Inspect variables: `<leader>dh` (hover variable under cursor in DAP).
   - `:DapTerminate` -- Stop the debug session.

8. **Iterate until green:**
   - Repeat steps 5-6 until the test passes.
   - `<leader>ts` -- Run full suite to check for regressions.

**Virtual environment awareness:**

Make sure your Neovim LSP (pyright or pylsp) is pointed at the correct Python interpreter:
```lua
-- In LSP config:
settings = {
  python = {
    pythonPath = vim.fn.exepath('python'),  -- Uses the active venv
  },
}
```
Or set `:!which python` to confirm the right environment is active.

**Alternative approach:**

Use `:terminal` to open a persistent terminal split at the bottom of your editor. Run `pytest --watch` (via pytest-watch plugin) in that terminal for automatic re-runs on file save. This gives instant feedback without manually triggering test runs.

---

## Lesson 17: DevOps Config Files

### Challenge: Multi-Format Config Refactoring (★★★)

**Goal:** Consistently rename a service across YAML, JSON, TOML, Dockerfile, and shell scripts using Vim features (not external tools).

**Step-by-step keystroke sequence:**

1. **Load all config files into the argument list:**
   ```
   :args docker-compose.yml Dockerfile **/*.yaml **/*.json **/*.toml **/*.sh
   ```

2. **Preview what will change (dry run):**
   ```
   :argdo %s/old-service/new-service/gnc
   ```
   - `n` flag: report count without replacing.
   - `c` flag: confirm each replacement.
   - Review the output to verify scope.

3. **Perform the rename across all files:**
   ```
   :argdo %s/old-service/new-service/ge | update
   ```
   - `g` flag: all occurrences per line.
   - `e` flag: no error if a file has no matches.
   - `| update`: save each file after substitution.

4. **Handle format-specific variations:**

   YAML often uses `old-service` as a key. Also rename references:
   ```
   :argdo %s/old[-_]service/new-service/ge | update
   ```
   This catches both `old-service` and `old_service`.

5. **Fix environment variable references (UPPER_CASE):**
   ```
   :argdo %s/OLD_SERVICE/NEW_SERVICE/ge | update
   ```

6. **Fix Docker image tags:**
   ```
   :argdo %s/old-service:\(\S\+\)/new-service:\1/ge | update
   ```
   Preserves the tag after the colon (e.g., `:latest`, `:v2.1`).

7. **Validate YAML/JSON syntax after changes:**
   ```
   :!python -m json.tool config.json > /dev/null
   :!yamllint docker-compose.yml
   ```

8. **Review all changes:**
   ```
   :!git diff --stat
   ```
   Then `:!git diff` for the full diff.

**Useful filetype-specific settings:**

```lua
-- In your init.lua, ensure proper filetype detection:
vim.filetype.add({
  filename = {
    ['Dockerfile'] = 'dockerfile',
    ['.env'] = 'sh',
    ['docker-compose.yml'] = 'yaml',
  },
})
```

**Alternative approach:**

For extremely complex multi-format refactors, use `:cdo` with the quickfix list:
```
:vimgrep /old-service/ **/*
:copen
```
Review each match in the quickfix list. Remove lines you do NOT want to change with `dd` in the quickfix buffer. Then:
```
:cdo s/old-service/new-service/g | update
```
This gives fine-grained control over which matches get replaced.

---

## Lesson 18: Speed Run & Vim Golf

### Challenge: The Ultimate Vim Golf (★★★)

**Goal:** Complete complex text transformations in the minimum possible number of keystrokes.

**Problem 1: Convert CSV to SQL INSERT statements.**

Input:
```
name,age,city
Alice,30,NYC
Bob,25,LA
```

Target output:
```
INSERT INTO users VALUES ('Alice', 30, 'NYC');
INSERT INTO users VALUES ('Bob', 25, 'LA');
```

**Solution (starting on line 2, after the header):**

Keystrokes: `jqqI INSERT INTO users VALUES ('Escf,s', Escf,s, 'Esc A');Escjq@q`

Breakdown:
1. `j` -- Move to line 2 (skip header).
2. `qq` -- Start recording macro into register `q`.
3. `I` -- Insert at beginning of line. Type ` INSERT INTO users VALUES ('`.
4. `Esc` -- Return to normal mode.
5. `f,` -- Find the first comma.
6. `s', ` -- Substitute the comma with `', ` (closing quote, comma, space).
7. `Esc` -- Normal mode.
8. `f,` -- Find the second comma.
9. `s, '` -- Substitute with `, '` (comma, space, opening quote).
10. `Esc` -- Normal mode.
11. `A');` -- Append at end of line: `');`.
12. `Esc` -- Normal mode.
13. `j` -- Move to next line.
14. `q` -- Stop recording.
15. `@q` -- Replay macro on the next line. Use `10@q` for many lines.

Keystroke count: Approximately 45 keystrokes for the macro, then 2 per additional line.

**Problem 2: Reverse the order of function arguments.**

Input: `function(first, second, third)`
Target: `function(third, second, first)`

**Minimal solution:**

Keystrokes: `f(ldt,f,pf ldt)F,p` (approximately 16 keystrokes)

Breakdown:
1. `f(l` -- Jump to `(`, move right to `f`.
2. `dt,` -- Delete `first` (up to comma).
3. `f,` -- Jump to comma after `second`.
4. `p` -- Paste `first` after the comma.
5. `f ` -- Jump to space before `third`.
6. `ldt)` -- Move right, delete `third` up to `)`.
7. `F,` -- Jump back to the first comma.
8. `p` -- Paste `third` after it.

This approach swaps first and third in the fewest moves. For a general solution, a substitution with capture groups is cleaner:
```
:s/(\(\w\+\), \(\w\+\), \(\w\+\))/(\3, \2, \1)/
```

**Problem 3: Add line numbers to every line.**

Input (5 lines of text, cursor at line 1):

**Minimal solution:**

```
:%s/^/\=line('.').' '/
```

This single command prepends the line number and a space to every line. The `\=line('.')` evaluates the current line number for each substitution.

Keystroke count: 22 keystrokes (including `Enter`).

**General Vim Golf principles:**

1. **Think in operators + text objects** -- `ciw` beats `bvec`, `dap` beats `V}d`.
2. **Use `.` relentlessly** -- Structure your first edit so `.` repeats it correctly.
3. **Prefer `:s` for pattern-based changes** -- One command beats N manual edits.
4. **Use `Ctrl-a` / `Ctrl-x`** -- Increment/decrement numbers without retyping.
5. **Use `gv`** -- Reselect the last visual selection.
6. **Use `gi`** -- Resume insert mode at the last insert position.
7. **Count your keystrokes** -- Every character counts. `3x` beats `xxx`. `dd` beats `Vd`.
8. **Know your registers** -- `"_d` deletes to the black hole register (avoids clobbering unnamed register). `"0p` always pastes the last yank.
