#!/usr/bin/env python3
import pyfiglet
import os
import time
import stat
import datetime

def banner(text, delay=0.1):
    for line in text.splitlines():
        print(line)
        time.sleep(delay)

a = pyfiglet.figlet_format("WELCOME TO FILE BROWSER",font="standard")
banner(a)

def type_name(mode):
    if stat.S_ISREG(mode):
       return "REGULAR FILE"
    elif stat.S_ISDIR(mode):
         return "DIRECTORY"
    elif stat.S_ISLNK(mode):
         return "SYMLINK"
    elif stat.S_ISCHR(mode):
         return "CHARACTER DEVICE"
    elif stat.S_ISFIFO(mode):
         return "NAMED PIPE (FIFO)"
    elif stat.S_ISBLK(mode):
         return "BLOCK DEVICE"
    elif stat.S_ISSOCK(mode):
         return "SOCKET"
    else:
          return "UNKNOWN"
def fmt_time(t):
    return datetime.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M:%S")

def human_size(n):
    n = float(n)
    for unit in ("B","K","M","G","T"):
        if n < 1024:
            return f"{n:.1f}{unit}"
        n /= 1024
    return f"{n:.1f}P"

def inspect(p):
    try:
         st = os.lstat(p)
    except FileNotFoundError:
             print(f"{p}: NOT FOUND\n")
    except PermissionError:
             print(f"{p}: PERMISSION DENIED\n")
    mode_str = stat.filemode(st.st_mode)
    print(f"\nFILE : {p}")
    print(f"  TYPE:      {type_name(st.st_mode)}")
    print(f"  MODE:      {mode_str}")
    print(f"  SIZE:      {human_size(st.st_size)}")
    print(f"  DISK:      {human_size(st.st_blocks *512)}\n")
    print(f"  INODE:     {st.st_ino}")
    print(f"  DEVICE:    {st.st_dev}")
    print(f"  LINKS:     {st.st_nlink}")
    print(f"  UID:       {st.st_uid}")
    print(f"  GID:       {st.st_gid}\n")
    print(f"  ACCESS:    {fmt_time(st.st_atime)}")
    print(f"  MODIFY:    {fmt_time(st.st_mtime)}")
    print(f"  CHANGE:    {fmt_time(st.st_ctime)} <- inode change, not creation on linux")
 
while True:
      b = input("ENTER A COMMAND : ").strip()

      if b == "ls":
             print(os.listdir())
      elif b == "cd":
           try:
                c = input("ENTER A DIRECTORY  : ").strip()
                os.chdir(c)
           except FileNotFoundError:
                    print("NO SUCH DIRECTORY\n")
           except NotADirectoryError:
                    print("NOT A DIRECTORY\n")
           except PermissionError:
                    print("PERMISSION DENIED\n")
      elif b == "exit":
               print("GOODBYE\n")
               break
      elif b == "pwd":
               print(os.getcwd())
      elif b.startswith("inspect"):
          part = b.split(maxsplit=1)
          path = part[1] if len(part) > 1 else "."
          inspect(path)
      else:
            print("\n ENTER A VALID COMMAND\n")
            continue


