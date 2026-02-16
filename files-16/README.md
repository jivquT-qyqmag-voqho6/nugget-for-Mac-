# 🍎 Nugget for Mac

**Unlock hidden macOS features — no jailbreak required.**

Inspired by the iOS Nugget tool by LeminLimez, Nugget for Mac is a powerful customization tool that lets you enable hidden features, tweak system settings, and personalize your Mac without compromising security.

![Nugget for Mac](https://img.shields.io/badge/Platform-macOS-blue?style=for-the-badge&logo=apple)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

---

## ✨ Features

### 🚀 75+ Customization Tweaks

**Dock & Desktop**
- Remove Dock auto-hide delay
- Speed up Dock animations
- Hide recent apps in Dock
- Single app mode
- Add spacers to organize Dock
- Show drives on desktop

**Finder**
- Show hidden files
- Always show file extensions
- Path bar and status bar
- POSIX path in title
- Search current folder by default
- Disable .DS_Store on network/USB
- Enable Finder quit option
- AirDrop over Ethernet

**Screenshots**
- Disable shadows
- Change format (PNG/JPG)
- Custom save location
- Disable thumbnail preview

**Animations & Performance**
- Disable window animations
- Speed up Mission Control
- Speed up Launchpad
- Fast window resize
- Disable rubber band scrolling
- Ultra fast key repeat
- Reduce transparency

**Hidden Features**
- App Store debug menu
- Contacts debug menu
- Disk Utility debug menu
- Quick Look text selection
- Non-floating Help Viewer
- Detailed crash reports

**Security & Privacy**
- Require password immediately
- Firewall stealth mode
- Disable remote login
- (Optional) Allow apps from anywhere

**Safari**
- Developer menu
- Show full URLs
- Disable AutoFill
- Backspace navigation
- Favicons in tabs

**And much more!**

---

## 🛠️ Installation

### Requirements
- macOS 10.14 (Mojave) or later
- Python 3.8+
- Tkinter (included with Python)

### Quick Start

1. **Download the script:**
   ```bash
   curl -O https://raw.githubusercontent.com/your-repo/nugget-mac/main/nugget_mac.py
   ```

2. **Run it:**
   ```bash
   python3 nugget_mac.py
   ```

### From Source

```bash
# Clone the repository
git clone https://github.com/your-repo/nugget-mac.git
cd nugget-mac

# Run the application
python3 nugget_mac.py
```

---

## 📖 Usage

1. **Launch Nugget for Mac**
2. **Browse categories** using the tabs (Dock, Finder, Screenshots, etc.)
3. **Check the tweaks** you want to apply
4. **Click "Apply Selected"** to enable the checked tweaks
5. **Click "Revert Selected"** to undo changes

### Status Indicators
- ○ Grey circle = Tweak is not active
- ● Green circle = Tweak is currently active

### Badges
- ⚠️ RISKY = May affect system stability
- 🔐 SUDO = Requires administrator password
- ↻ Restarts X = Will restart the specified app

---

## ⚠️ Safety Information

- **Always backup your data** before making system changes
- Tweaks marked "RISKY" may affect system stability
- Some tweaks require administrator privileges
- Changes can be reverted using the "Revert Selected" button
- If something goes wrong, most tweaks can be reset by:
  ```bash
  defaults delete com.apple.dock
  defaults delete com.apple.finder
  killall Dock Finder
  ```

---

## 🔧 Technical Details

Nugget for Mac works by using macOS's `defaults` command to modify user preference files (plist files). These are the same settings you could change manually, but organized in an easy-to-use interface.

### How It Works
1. Reads current settings using `defaults read`
2. Modifies settings using `defaults write`
3. Restarts affected apps (Dock, Finder) when needed
4. No system integrity protection bypass required
5. No root access required for most tweaks

### Preference Domains Used
- `com.apple.dock` - Dock settings
- `com.apple.finder` - Finder settings
- `NSGlobalDomain` - System-wide settings
- `com.apple.Safari` - Safari browser settings
- `com.apple.screencapture` - Screenshot settings
- And many more...

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Add new tweaks** - Found a hidden macOS setting? Add it!
2. **Report bugs** - Create an issue on GitHub
3. **Improve UI** - Suggestions for better UX welcome
4. **Documentation** - Help improve these docs

### Adding a New Tweak

```python
Tweak(
    id="unique_id",
    name="Display Name",
    description="What this tweak does",
    category=TweakCategory.FINDER,  # Choose category
    enable_command="defaults write com.apple.example setting -bool true",
    disable_command="defaults write com.apple.example setting -bool false",
    check_command="defaults read com.apple.example setting 2>/dev/null",
    restart_app="Finder",  # Optional: app to restart
    dangerous=False,  # Set True if risky
    requires_sudo=False  # Set True if needs admin
)
```

---

## 📜 License

MIT License - Feel free to use, modify, and distribute.

---

## 🙏 Credits

- Inspired by [Nugget iOS](https://github.com/leminlimez/Nugget) by LeminLimez
- Built with Python and Tkinter
- macOS defaults commands documentation from Apple

---

## 📞 Support

- **Issues:** [GitHub Issues](https://github.com/your-repo/nugget-mac/issues)
- **Discussions:** [GitHub Discussions](https://github.com/your-repo/nugget-mac/discussions)

---

**Made with ❤️ for the Mac community**

*Nugget for Mac is not affiliated with Apple Inc. macOS is a trademark of Apple Inc.*
