# kpp-ide

A browser for [kpp](https://github.com/kovarex/kpp) code, written in kpp. It shows a program the way one looks for things in it:
packages, the classes in them, the data and methods of a class, and a method's code opened where it is listed.

`kpp-ide [FOLDER]` opens the program in the folder; without one, the program the current folder is in, or the one opened last. A folder
dropped on the window is opened instead.

- **A package** lists the packages in it and its types, each with two numbers: how many lines it has, and how
  many things are directly inside it (packages and types in a package; data, methods and types in a class). A `README.md` in a
  package's folder gives its description.
- **A class** reads as a header does: its data with types, defaults and comments, then its methods, each with the public,
  protected and private ones apart, and the static ones after the others. A click on a method opens its code in place, another closes it. Space does the same for the
  selected entry. Shift+Space shows the code of the whole class, and the overview again.
- **On top** is the way to what is shown: packages, classes, inner classes and the method being read, each a link. The file is
  there too when it has more than the class it is named after.
- **On the left** is the list one level up: of the package around a package or a class, or of the class around an inner class.
- **Every entry is one line**; what does not fit is cut.

| | |
|---|---|
| click a name | open a package or class, go to the type of data, or to the declaration of a name in code or of a type in a list; a file's name opens the file at that entry |
| click beside the names, Ctrl+click | show the code of the entry in its place, or close it |
| right click | the uses of a name or of an entry |
| typing | search the names of the whole program: `tlm` finds `TransportLineManager`, `Inserter::hand` its members, `Belt/Trans` or `Line.kpp` files |
| Backspace, Alt+Left, the mouse's back button | back; Alt+Right goes forward |
| up, down, page up, page down, Enter | choose a row, act on it; right and left open and close a method |
| Ctrl+E | open the line in the editor |
| Shift+F12 | the uses of the selected entry |
| Ctrl+wheel, Ctrl+plus, Ctrl+minus | the text's size |
| Shift+wheel | move long code sideways |
| Space | the code of the selected entry in its place, or close it; of the whole class when nothing is selected |
| Shift+Space | the code of the whole class or file, or its overview again |
| Tab | the next view: default, or optimiser, where data shows its size in memory, as in `TransportLine[128]` |
| Ctrl+B, F9, F5 | the list beside the page, the options, read changed files (it also does when its window is chosen) |

The mouse resting on something shows what is inside it: of a package or a class the list of what it has, of a method its code.

It reads the files itself, so a program is there at once. For what only the compiler knows (which of several functions of a name is
called, where something is used, how large something is in memory) it asks `kpp`, which starts to read the program when kpp-ide
opens.

## Options

F9 shows the options: the tooltip (what it shows, after how long, how many lines), the text's size and the theme. They are in
`~/.config/kpp-ide/options.ini` (Windows: `%APPDATA%\kpp-ide\options.ini`), written when one is changed. Nothing of one computer
is in that file, so it can be shared between computers, for example as a link to a file in a folder they share or in a repository
of settings; kpp-ide reads it again when its window is chosen. The window's size and the last folder are elsewhere, in
`~/.local/state/kpp-ide` (`%LOCALAPPDATA%\kpp-ide`).

Two options are only in the file: `editor` is the address that opens a line, VS Code's by default, and `font` a `.ttf` file whose
characters are all as wide. The theme `auto` is the one [omarchy](https://omarchy.org) has now and follows it (dark where there is
no omarchy); the others are `dark`, `light`, the name of an omarchy theme, or a `colors.toml` file.

## Building

On Linux `./run.sh [FOLDER]` builds it and starts it, `./run.sh --pull [FOLDER]` with the newest code from GitHub. Arch Linux and
omarchy need these packages, and `kpp` on the PATH:

    sudo pacman -S --needed git clang lld llvm libx11 libxrandr libxinerama libxcursor libxi mesa

`kpp release` builds `build/release/kpp-ide`, and `kpp --test kpp-ide-tests` runs the tests. `tools/compare_outline.py` compares the
program's reading of a project's files with the compiler's. On Linux the build needs the X11 and OpenGL development packages
(`.github/workflows/build.yml` names Ubuntu's).
