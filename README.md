# 🎨 Cubs Wrigley Neon Themes

A suite of high-contrast, vibrant themes styled after the Chicago Cubs City Connect color palette and the neon night aesthetics at Wrigley Field. Available for **VS Code**, **KDE Plasma**, and **Firefox**.

## 🎨 Theme Characteristics
- **Workbench/Background Canvas**: Deep dark blue backgrounds (`#030B18`, `#010610`, `#071B47`) for focused and comfortable viewing.
- **Accents & Highlights**: Vibrant neon red (`#FF3B30`) cursor, tab borders, and active highlights.
- **Status/Success Highlights**: A rich green (`#419A69` / `#46C67F`) reminiscent of the legendary Wrigley Field scoreboard and green fields.
- **Secondary Details**: Light blue (`#A6D5FF`), warm yellow (`#FFDF1B`), and subtle slate blue (`#425668`) for a balanced, high-contrast, yet eye-pleasing syntax and interface color composition.

---

## 📂 Project Structure
This repository organizes themes by application environment:
* 🌐 **Firefox Theme**: Located in the [firefox](file:///run/media/system/tallgeese/dev/themes/firefox) folder.
  * [manifest.json](file:///run/media/system/tallgeese/dev/themes/firefox/manifest.json) - Extension theme manifest defining the frame, toolbar, and tab colors.
  * [manifest.zip](file:///run/media/system/tallgeese/dev/themes/firefox/manifest.zip) - Packaged extension for easy installation.
* 💻 **KDE Plasma Color Scheme**: Located in the [kde colors](file:///run/media/system/tallgeese/dev/themes/kde%20colors) folder.
  * [CubsWrigleyNeon.colors](file:///run/media/system/tallgeese/dev/themes/kde%20colors/CubsWrigleyNeon.colors) - KDE Plasma color scheme definition matching the color palette.
* 📝 **VS Code Theme**: Located in the [vs code](file:///run/media/system/tallgeese/dev/themes/vs%20code) folder.
  * [generate_theme.py](file:///run/media/system/tallgeese/dev/themes/vs%20code/generate_theme.py) - Python script that generates the standalone `.vsix` extension package.

---

## 🚀 Installation & Usage

### 1. Visual Studio Code Theme
The VS Code theme includes a standalone generator script that builds the extension package (`.vsix`) directly without requiring Node.js or `vsce`.

#### Generate the Extension:
Run the generator script from the repository root:
```bash
python "vs code/generate_theme.py"
```
Or from the `vs code/` directory:
```bash
cd "vs code"
python generate_theme.py
```
This generates `cubs-wrigley-neon-1.2.0.vsix` in the directory where you ran the script.

#### Install:
* **Via Command Line**:
  ```bash
  code --install-extension "vs code/cubs-wrigley-neon-1.2.0.vsix"
  ```
* **Via VS Code UI**:
  1. Open Visual Studio Code.
  2. Open the **Extensions** view (`Ctrl+Shift+X` or `Cmd+Shift+X`).
  3. Click the **More Actions...** (three dots `...`) button in the top-right corner of the Extensions view.
  4. Select **Install from VSIX...** from the dropdown menu.
  5. Select the generated `cubs-wrigley-neon-1.2.0.vsix` file and click **Install**.

---

### 2. KDE Plasma Color Scheme
The KDE scheme aligns your system borders, buttons, and applications with the Cubs Wrigley Neon palette.

#### Install:
* **Via Settings GUI**:
  1. Open **System Settings** in KDE.
  2. Navigate to **Appearance** > **Colors**.
  3. Click **Install from File...** at the bottom.
  4. Choose [CubsWrigleyNeon.colors](file:///run/media/system/tallgeese/dev/themes/kde%20colors/CubsWrigleyNeon.colors) and apply it.
* **Via Command Line**:
  Copy the scheme file into your user's color schemes directory:
  ```bash
  mkdir -p ~/.local/share/color-schemes/
  cp "kde colors/CubsWrigleyNeon.colors" ~/.local/share/color-schemes/
  ```
  Then, apply it from System Settings.

---

### 3. Firefox Theme
A sleek browser skin that styles the active tab line in vibrant red and sets frame/toolbar backgrounds to deep Wrigley blue.

#### Install for testing/temporary use:
1. Open Firefox and navigate to `about:debugging`.
2. Click **This Firefox** on the left menu.
3. Click **Load Temporary Add-on...**.
4. Select [manifest.json](file:///run/media/system/tallgeese/dev/themes/firefox/manifest.json) or [manifest.zip](file:///run/media/system/tallgeese/dev/themes/firefox/manifest.zip) in the [firefox](file:///run/media/system/tallgeese/dev/themes/firefox) folder.

*Note: For permanent installation, you can zip the `manifest.json` contents and install it via Firefox Add-on developer options or submit it to the Firefox Add-ons portal.*
