# Linux Terminal Productivity Shortcuts

## History & Navigation

-   **Search History**: `Ctrl+R` to perform a reverse search of past commands.
-   **Jump to Previous Directory**: `cd -` to toggle between the current and last visited folder.

## Command Execution & Permissions

-   **Rerun as Sudo**: `sudo !!` to repeat the last command with root privileges.
-   **Reuse Last Argument**: `Alt+.` to paste the last argument of the previous command.
-   **Root-Owned File Writing**: `echo "text" | sudo tee -a filename` to append text to files requiring root access.

## Editing & Buffer Management

-   **Jump to Start**: `Ctrl+A`
-   **Jump to End**: `Ctrl+E`
-   **Delete Word Before Cursor**: `Ctrl+W` or `Alt+Backspace`
-   **Cut/Paste Buffer**:
    -   `Ctrl+U`: Cut everything before the cursor.
    -   `Ctrl+Y`: Paste back the last cut content.

## Advanced Automation

-   **Brace Expansion**: Use `{start..end}` to generate sequences (e.g., `touch file{1..10}.txt` creates 10 files).
-   **Manage Processes**:
    -   `Ctrl+Z`: Pause the current program.
    -   `jobs`: List paused programs.
    -   `fg`: Resume a paused program.
-   **Custom Aliases**: Add `alias name='command'` to `~/.bashrc` to create persistent shortcuts. Reload with `source ~/.bashrc`.