import json
import zipfile
import io

# Define extension package metadata
manifest = {
    "name": "cubs-wrigley-neon",
    "displayName": "Cubs Wrigley Neon",
    "description": "High-contrast Chicago Cubs City Connect and Neon styling.",
    "version": "1.2.0",
    "publisher": "local",
    "engines": {"vscode": "^1.60.0"},
    "categories": ["Themes"],
    "contributes": {
        "themes": [
            {
                "label": "Cubs Wrigley Neon",
                "uiTheme": "vs-dark",
                "path": "./themes/cubs-wrigley-neon-color-theme.json"
            }
        ]
    }
}

# Full theme color token matrix matching your exact specifications
theme_data = {
    "name": "Cubs Wrigley Neon",
    "colors": {
        # Core Workbench Canvas
        "editor.background": "#030B18",
        "editor.foreground": "#FFFFFF",
        "activityBar.background": "#071B47",
        "activityBar.foreground": "#FFFFFF",
        "activityBar.inactiveForeground": "#92C1E966",
        "activityBarBadge.background": "#FF3B30",
        "activityBarBadge.foreground": "#FFFFFF",
        "sideBar.background": "#010610",
        "sideBar.foreground": "#FFFFFF",
        "sideBarSectionHeader.background": "#030E1F",
        "sideBarSectionHeader.foreground": "#A6D5FF",

        # System Status Bars (Forced Green Across All Window States)
        "statusBar.background": "#419A69",
        "statusBar.foreground": "#FFFFFF",
        "statusBar.noFolderBackground": "#419A69",
        "statusBar.noFolderForeground": "#FFFFFF",
        "statusBar.debuggingBackground": "#FF3B30",

        # Interface Borders, Tabs & Layout Alignment
        "titleBar.activeBackground": "#071B47",
        "titleBar.activeForeground": "#FFFFFF",
        "titleBar.inactiveBackground": "#030B18",
        "button.background": "#FF3B30",
        "button.foreground": "#FFFFFF",
        "button.hoverBackground": "#D62720",
        "selection.background": "#92C1E955",
        "editorCursor.foreground": "#FF3B30",
        "editorLineNumber.foreground": "#425668",
        "editorLineNumber.activeForeground": "#A6D5FF",
        "sideBar.border": "#071B47",
        "editorGroup.border": "#071B47",
        "tab.activeBackground": "#030B18",
        "tab.activeForeground": "#FFFFFF",
        "tab.inactiveBackground": "#010610",
        "tab.inactiveForeground": "#425668",
        "tab.activeBorder": "#FF3B30",

        # Git Status Lifecycle Customizations
        "gitDecoration.addedResourceForeground": "#46C67F",
        "gitDecoration.modifiedResourceForeground": "#A6D5FF",
        "gitDecoration.deletedResourceForeground": "#FF3B30",
        "gitDecoration.untrackedResourceForeground": "#FFDF1B",

        # Integrated Terminal Infrastructure & Core Colors
        "terminal.background": "#010610",
        "terminal.foreground": "#FFFFFF",
        "terminal.ansiBlack": "#010610",
        "terminal.ansiRed": "#FF3B30",
        "terminal.ansiGreen": "#46C67F",
        "terminal.ansiYellow": "#FFDF1B",
        "terminal.ansiBlue": "#0E3386",
        "terminal.ansiMagenta": "#0A2561",
        "terminal.ansiCyan": "#A6D5FF",
        "terminal.ansiWhite": "#FFFFFF",

        # Integrated Terminal Bright/High-Contrast Matrix
        "terminal.ansiBrightBlack": "#425668",
        "terminal.ansiBrightRed": "#FF3B30",
        "terminal.ansiBrightGreen": "#46C67F",
        "terminal.ansiBrightYellow": "#FFDF1B",
        "terminal.ansiBrightBlue": "#A6D5FF",
        "terminal.ansiBrightMagenta": "#2B6CC4",
        "terminal.ansiBrightCyan": "#92C1E9",
        "terminal.ansiBrightWhite": "#FFFFFF"
    },
    "tokenColors": [
        {
            "scope": ["keyword", "storage.type", "keyword.control"],
            "settings": { "foreground": "#FF3B30", "fontStyle": "bold" }
        },
        {
            "scope": ["entity.name.function", "support.function"],
            "settings": { "foreground": "#46C67F", "fontStyle": "bold" }
        },
        {
            "scope": ["string"],
            "settings": { "foreground": "#A6D5FF" }
        },
        {
            "scope": ["variable", "variable.other.property", "variable.language"],
            "settings": { "foreground": "#FFFFFF", "fontStyle": "bold" }
        },
        {
            "scope": ["constant.numeric", "constant.language", "support.constant"],
            "settings": { "foreground": "#FFDF1B" }
        },
        {
            "scope": ["comment"],
            "settings": { "foreground": "#425668", "fontStyle": "italic" }
        }
    ]
}

# Compile assets completely into a standalone valid .vsix binary package
vsix_buffer = io.BytesIO()
with zipfile.ZipFile(vsix_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
    zip_file.writestr("extension/package.json", json.dumps(manifest, indent=4))
    zip_file.writestr("extension/themes/cubs-wrigley-neon-color-theme.json", json.dumps(theme_data, indent=4))

with open("cubs-wrigley-neon-1.2.0.vsix", "wb") as f:
    f.write(vsix_buffer.getvalue())

print("Successfully generated cubs-wrigley-neon-1.2.0.vsix with full folder state alignments!")
