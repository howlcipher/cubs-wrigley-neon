# Cubs Wrigley Neon - VS Code Theme Generator

A Python-based utility to generate a customized, high-contrast **Cubs Wrigley Neon** color theme extension for Visual Studio Code. This theme features modern styling inspired by the Chicago Cubs City Connect color palette and neon night aesthetics at Wrigley Field.

## 🎨 Theme Characteristics
- **Workbench Canvas**: Deep dark blue backgrounds (`#030B18`, `#010610`, `#071B47`) for focused programming.
- **Accents & Highlights**: Vibrant red (`#FF3B30`) button and cursor highlights.
- **Scoreboard Status Bar**: A rich green status bar (`#419A69`) reminiscent of the legendary Wrigley Field scoreboard.
- **Syntax Tokens**: Neon green (`#46C67F`), light blue (`#A6D5FF`), and bright yellow (`#FFDF1B`) for vibrant syntax highlighting.

---

## 🚀 How to Generate the Extension

This repository includes a standalone Python generator script ([generate_theme.py](file:///run/media/system/tallgeese/dev/kde%20theme/generate_theme.py)) that packages the VS Code extension directly. You do **not** need Node.js or `vsce` to package the extension.

### Prerequisites
- Python 3.x

### Execution
Run the script from your terminal:
```bash
python generate_theme.py
```

Upon success, you will see:
```text
Successfully generated cubs-wrigley-neon-1.2.0.vsix with full folder state alignments!
```

This generates a file named `cubs-wrigley-neon-1.2.0.vsix` in the root of the project directory.

---

## 📦 How to Install the Theme

Once the `.vsix` file is generated, you can install it into VS Code using one of the following methods:

### Method 1: Via VS Code UI
1. Open Visual Studio Code.
2. Open the **Extensions** view (`Ctrl+Shift+X` or `Cmd+Shift+X`).
3. Click the **More Actions...** (three dots `...`) button in the top-right corner of the Extensions view.
4. Select **Install from VSIX...** from the dropdown menu.
5. Choose the generated `cubs-wrigley-neon-1.2.0.vsix` file and click **Install**.

### Method 2: Via Command Line
Alternatively, run the following command in your terminal:
```bash
code --install-extension cubs-wrigley-neon-1.2.0.vsix
```

---

## 📂 Project Structure
- [generate_theme.py](file:///run/media/system/tallgeese/dev/kde%20theme/generate_theme.py): Python generator script containing the manifest and color token definitions.
- `README.md`: This documentation.
- `.gitignore`: Configured to exclude generated packages and temporary files.
