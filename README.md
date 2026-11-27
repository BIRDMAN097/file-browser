# File Browser

A filesystem inspector in Python — built to decode what the filesystem *actually* knows about a file.

Not just `ls`. It shows the **metadata underneath** — inode, device ID, permissions, hardlink count, real disk usage, and the type of every entry.

## Commands

| Command | What it does |
|---|---|
| `ls` | list files in the current directory |
| `cd <path>` | change directory (`~` works) |
| `pwd` | print working directory |
| `inspect [path]` | full stat dump — every field the inode has |
| `exit` | quit |

## What `inspect` shows

Every field the filesystem keeps, decoded:

- **type** — regular file, directory, symlink, character device, block device, named pipe, socket
- **mode** — the `-rw-r--r--` permission string
- **size** — apparent size, and real disk usage (`st_blocks * 512`)
- **inode / device** — the file's permanent identity
- **links** — how many names point to this inode (hardlink count)
- **uid / gid** — owner and group
- **atime / mtime / ctime** — access, modify, and inode-change times

## Run

```bash
python3 filebrowser.py
