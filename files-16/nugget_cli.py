#!/usr/bin/env python3
"""
Nugget for Mac - CLI Version
Command-line interface for macOS customization.

Usage:
    python3 nugget_cli.py list                    # List all tweaks
    python3 nugget_cli.py list --category dock    # List dock tweaks
    python3 nugget_cli.py status                  # Show status of all tweaks
    python3 nugget_cli.py enable <tweak_id>       # Enable a tweak
    python3 nugget_cli.py disable <tweak_id>      # Disable a tweak
    python3 nugget_cli.py apply <id1> <id2>...    # Enable multiple tweaks
    python3 nugget_cli.py search <term>           # Search tweaks
"""

import subprocess
import sys
import argparse
from typing import Optional, List
from dataclasses import dataclass
from enum import Enum


# ============================================================================
# TWEAK DEFINITIONS (Same as GUI version)
# ============================================================================

class TweakCategory(Enum):
    DOCK = "Dock & Desktop"
    FINDER = "Finder"
    SCREENSHOTS = "Screenshots"
    ANIMATIONS = "Animations & Effects"
    HIDDEN = "Hidden Features"
    PERFORMANCE = "Performance"
    SECURITY = "Security & Privacy"
    ACCESSIBILITY = "Accessibility"
    SAFARI = "Safari"
    TERMINAL = "Terminal & Shell"
    MISC = "Miscellaneous"


@dataclass
class Tweak:
    id: str
    name: str
    description: str
    category: TweakCategory
    enable_command: str
    disable_command: str
    check_command: Optional[str] = None
    requires_restart: bool = False
    restart_app: Optional[str] = None
    dangerous: bool = False
    requires_sudo: bool = False


# Import tweaks from main file or define inline
TWEAKS: List[Tweak] = [
    # DOCK
    Tweak("dock_autohide_delay", "Remove Dock Auto-Hide Delay", "Removes the delay when showing the Dock", TweakCategory.DOCK,
          "defaults write com.apple.dock autohide-delay -float 0", "defaults delete com.apple.dock autohide-delay",
          "defaults read com.apple.dock autohide-delay 2>/dev/null", restart_app="Dock"),
    Tweak("dock_animation_speed", "Speed Up Dock Animation", "Makes the Dock appear/disappear instantly", TweakCategory.DOCK,
          "defaults write com.apple.dock autohide-time-modifier -float 0.15", "defaults delete com.apple.dock autohide-time-modifier",
          "defaults read com.apple.dock autohide-time-modifier 2>/dev/null", restart_app="Dock"),
    Tweak("dock_no_recents", "Hide Recent Apps in Dock", "Removes recent applications from Dock", TweakCategory.DOCK,
          "defaults write com.apple.dock show-recents -bool false", "defaults write com.apple.dock show-recents -bool true",
          "defaults read com.apple.dock show-recents 2>/dev/null", restart_app="Dock"),
    Tweak("dock_scroll_gestures", "Enable Dock Scroll Gestures", "Scroll up on Dock icon to see windows", TweakCategory.DOCK,
          "defaults write com.apple.dock scroll-to-open -bool true", "defaults write com.apple.dock scroll-to-open -bool false",
          "defaults read com.apple.dock scroll-to-open 2>/dev/null", restart_app="Dock"),
    Tweak("dock_single_app_mode", "Single App Mode", "Clicking an app hides all others", TweakCategory.DOCK,
          "defaults write com.apple.dock single-app -bool true", "defaults write com.apple.dock single-app -bool false",
          "defaults read com.apple.dock single-app 2>/dev/null", restart_app="Dock"),
    Tweak("dock_minimize_to_app", "Minimize Windows to App Icon", "Minimizes into app icon", TweakCategory.DOCK,
          "defaults write com.apple.dock minimize-to-application -bool true", "defaults write com.apple.dock minimize-to-application -bool false",
          "defaults read com.apple.dock minimize-to-application 2>/dev/null", restart_app="Dock"),
    
    # FINDER
    Tweak("finder_show_hidden", "Show Hidden Files", "Display hidden files in Finder", TweakCategory.FINDER,
          "defaults write com.apple.finder AppleShowAllFiles -bool true", "defaults write com.apple.finder AppleShowAllFiles -bool false",
          "defaults read com.apple.finder AppleShowAllFiles 2>/dev/null", restart_app="Finder"),
    Tweak("finder_show_extensions", "Always Show File Extensions", "Display all file extensions", TweakCategory.FINDER,
          "defaults write NSGlobalDomain AppleShowAllExtensions -bool true", "defaults write NSGlobalDomain AppleShowAllExtensions -bool false",
          "defaults read NSGlobalDomain AppleShowAllExtensions 2>/dev/null", restart_app="Finder"),
    Tweak("finder_path_bar", "Show Path Bar", "Display full path at bottom", TweakCategory.FINDER,
          "defaults write com.apple.finder ShowPathbar -bool true", "defaults write com.apple.finder ShowPathbar -bool false",
          "defaults read com.apple.finder ShowPathbar 2>/dev/null", restart_app="Finder"),
    Tweak("finder_status_bar", "Show Status Bar", "Display item count and space", TweakCategory.FINDER,
          "defaults write com.apple.finder ShowStatusBar -bool true", "defaults write com.apple.finder ShowStatusBar -bool false",
          "defaults read com.apple.finder ShowStatusBar 2>/dev/null", restart_app="Finder"),
    Tweak("finder_posix_path", "Show POSIX Path in Title", "Full path in window title", TweakCategory.FINDER,
          "defaults write com.apple.finder _FXShowPosixPathInTitle -bool true", "defaults write com.apple.finder _FXShowPosixPathInTitle -bool false",
          "defaults read com.apple.finder _FXShowPosixPathInTitle 2>/dev/null", restart_app="Finder"),
    Tweak("finder_quit_option", "Enable Finder Quit Menu", "Add Quit to Finder menu", TweakCategory.FINDER,
          "defaults write com.apple.finder QuitMenuItem -bool true", "defaults write com.apple.finder QuitMenuItem -bool false",
          "defaults read com.apple.finder QuitMenuItem 2>/dev/null", restart_app="Finder"),
    Tweak("finder_no_ds_store_network", "No .DS_Store on Network", "Prevent .DS_Store on network drives", TweakCategory.FINDER,
          "defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool true", "defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool false",
          "defaults read com.apple.desktopservices DSDontWriteNetworkStores 2>/dev/null"),
    Tweak("finder_library_visible", "Show ~/Library Folder", "Make Library folder visible", TweakCategory.FINDER,
          "chflags nohidden ~/Library", "chflags hidden ~/Library"),
    
    # SCREENSHOTS
    Tweak("screenshot_no_shadow", "Disable Screenshot Shadows", "Remove shadows from screenshots", TweakCategory.SCREENSHOTS,
          "defaults write com.apple.screencapture disable-shadow -bool true", "defaults write com.apple.screencapture disable-shadow -bool false",
          "defaults read com.apple.screencapture disable-shadow 2>/dev/null"),
    Tweak("screenshot_format_png", "Screenshot Format: PNG", "Save as PNG", TweakCategory.SCREENSHOTS,
          "defaults write com.apple.screencapture type -string 'png'", "defaults delete com.apple.screencapture type",
          "defaults read com.apple.screencapture type 2>/dev/null"),
    Tweak("screenshot_format_jpg", "Screenshot Format: JPG", "Save as JPG", TweakCategory.SCREENSHOTS,
          "defaults write com.apple.screencapture type -string 'jpg'", "defaults delete com.apple.screencapture type",
          "defaults read com.apple.screencapture type 2>/dev/null"),
    Tweak("screenshot_no_thumbnail", "Disable Screenshot Thumbnail", "Skip floating preview", TweakCategory.SCREENSHOTS,
          "defaults write com.apple.screencapture show-thumbnail -bool false", "defaults write com.apple.screencapture show-thumbnail -bool true",
          "defaults read com.apple.screencapture show-thumbnail 2>/dev/null"),
    
    # ANIMATIONS
    Tweak("anim_no_bounce", "Disable App Bounce", "Stop Dock bounce animation", TweakCategory.ANIMATIONS,
          "defaults write com.apple.dock no-bouncing -bool true", "defaults write com.apple.dock no-bouncing -bool false",
          "defaults read com.apple.dock no-bouncing 2>/dev/null", restart_app="Dock"),
    Tweak("anim_fast_expose", "Speed Up Mission Control", "Faster Mission Control", TweakCategory.ANIMATIONS,
          "defaults write com.apple.dock expose-animation-duration -float 0.1", "defaults delete com.apple.dock expose-animation-duration",
          "defaults read com.apple.dock expose-animation-duration 2>/dev/null", restart_app="Dock"),
    Tweak("anim_fast_resize", "Fast Window Resize", "Speed up resize animations", TweakCategory.ANIMATIONS,
          "defaults write NSGlobalDomain NSWindowResizeTime -float 0.001", "defaults delete NSGlobalDomain NSWindowResizeTime",
          "defaults read NSGlobalDomain NSWindowResizeTime 2>/dev/null"),
    Tweak("anim_rubber_band", "Disable Rubber Band Scrolling", "Remove bounce effect", TweakCategory.ANIMATIONS,
          "defaults write -g NSScrollViewRubberbanding -bool false", "defaults delete -g NSScrollViewRubberbanding",
          "defaults read -g NSScrollViewRubberbanding 2>/dev/null"),
    
    # HIDDEN FEATURES
    Tweak("hidden_debug_menu_app_store", "App Store Debug Menu", "Enable App Store debug", TweakCategory.HIDDEN,
          "defaults write com.apple.appstore ShowDebugMenu -bool true", "defaults write com.apple.appstore ShowDebugMenu -bool false",
          "defaults read com.apple.appstore ShowDebugMenu 2>/dev/null"),
    Tweak("hidden_debug_menu_disk_utility", "Disk Utility Debug Menu", "Show all partitions", TweakCategory.HIDDEN,
          "defaults write com.apple.DiskUtility DUDebugMenuEnabled -bool true", "defaults write com.apple.DiskUtility DUDebugMenuEnabled -bool false",
          "defaults read com.apple.DiskUtility DUDebugMenuEnabled 2>/dev/null"),
    Tweak("hidden_quicklook_text", "Quick Look Text Selection", "Select text in Quick Look", TweakCategory.HIDDEN,
          "defaults write com.apple.finder QLEnableTextSelection -bool true", "defaults write com.apple.finder QLEnableTextSelection -bool false",
          "defaults read com.apple.finder QLEnableTextSelection 2>/dev/null", restart_app="Finder"),
    
    # PERFORMANCE
    Tweak("perf_disable_window_animations", "Disable Window Animations", "No window animations", TweakCategory.PERFORMANCE,
          "defaults write NSGlobalDomain NSAutomaticWindowAnimationsEnabled -bool false", "defaults write NSGlobalDomain NSAutomaticWindowAnimationsEnabled -bool true",
          "defaults read NSGlobalDomain NSAutomaticWindowAnimationsEnabled 2>/dev/null"),
    Tweak("perf_fast_key_repeat", "Ultra Fast Key Repeat", "Maximum keyboard speed", TweakCategory.PERFORMANCE,
          "defaults write NSGlobalDomain KeyRepeat -int 1 && defaults write NSGlobalDomain InitialKeyRepeat -int 10",
          "defaults delete NSGlobalDomain KeyRepeat && defaults delete NSGlobalDomain InitialKeyRepeat",
          "defaults read NSGlobalDomain KeyRepeat 2>/dev/null"),
    
    # SECURITY
    Tweak("sec_require_password", "Require Password Immediately", "Password after sleep", TweakCategory.SECURITY,
          "defaults write com.apple.screensaver askForPassword -int 1 && defaults write com.apple.screensaver askForPasswordDelay -int 0",
          "defaults write com.apple.screensaver askForPassword -int 0",
          "defaults read com.apple.screensaver askForPassword 2>/dev/null"),
    Tweak("sec_disable_gatekeeper", "Allow Apps from Anywhere", "Disable Gatekeeper (risky!)", TweakCategory.SECURITY,
          "sudo spctl --master-disable", "sudo spctl --master-enable", dangerous=True, requires_sudo=True),
    Tweak("sec_firewall_stealth", "Enable Stealth Mode", "Don't respond to probes", TweakCategory.SECURITY,
          "sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode on",
          "sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode off", requires_sudo=True),
    
    # SAFARI
    Tweak("safari_dev_menu", "Enable Developer Menu", "Show Develop menu", TweakCategory.SAFARI,
          "defaults write com.apple.Safari IncludeDevelopMenu -bool true", "defaults write com.apple.Safari IncludeDevelopMenu -bool false",
          "defaults read com.apple.Safari IncludeDevelopMenu 2>/dev/null"),
    Tweak("safari_full_url", "Show Full URLs", "Complete URL in address bar", TweakCategory.SAFARI,
          "defaults write com.apple.Safari ShowFullURLInSmartSearchField -bool true", "defaults write com.apple.Safari ShowFullURLInSmartSearchField -bool false",
          "defaults read com.apple.Safari ShowFullURLInSmartSearchField 2>/dev/null"),
    
    # MISC
    Tweak("misc_expanded_save", "Expanded Save Dialogs", "Always expand save dialogs", TweakCategory.MISC,
          "defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode -bool true", "defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode -bool false",
          "defaults read NSGlobalDomain NSNavPanelExpandedStateForSaveMode 2>/dev/null"),
    Tweak("misc_disable_smart_quotes", "Disable Smart Quotes", "Use straight quotes", TweakCategory.MISC,
          "defaults write NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled -bool false", "defaults write NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled -bool true",
          "defaults read NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled 2>/dev/null"),
    Tweak("misc_disable_autocorrect", "Disable Auto-Correct", "Turn off spell correction", TweakCategory.MISC,
          "defaults write NSGlobalDomain NSAutomaticSpellingCorrectionEnabled -bool false", "defaults write NSGlobalDomain NSAutomaticSpellingCorrectionEnabled -bool true",
          "defaults read NSGlobalDomain NSAutomaticSpellingCorrectionEnabled 2>/dev/null"),
]


# ============================================================================
# CLI FUNCTIONS
# ============================================================================

class Colors:
    """ANSI color codes for terminal output."""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    DIM = '\033[2m'


def print_header():
    """Print the Nugget for Mac header."""
    print(f"""
{Colors.MAGENTA}{Colors.BOLD}╔══════════════════════════════════════════════════════════════╗
║   🍎  NUGGET FOR MAC  -  macOS Customization Tool            ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}
""")


def run_command(command: str) -> tuple[bool, str]:
    """Execute a shell command."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        return result.returncode == 0, (result.stdout + result.stderr).strip()
    except Exception as e:
        return False, str(e)


def check_tweak_status(tweak: Tweak) -> bool:
    """Check if a tweak is enabled."""
    if not tweak.check_command:
        return False
    success, output = run_command(tweak.check_command)
    if not success or not output:
        return False
    output = output.lower().strip()
    return output in ['1', 'true', 'yes'] or (output and output not in ['0', 'false', 'no'])


def get_tweak_by_id(tweak_id: str) -> Optional[Tweak]:
    """Find a tweak by its ID."""
    for tweak in TWEAKS:
        if tweak.id == tweak_id:
            return tweak
    return None


def list_tweaks(category: Optional[str] = None):
    """List all available tweaks."""
    print_header()
    
    if category:
        # Filter by category
        cat_name = category.upper()
        filtered = [t for t in TWEAKS if cat_name in t.category.name]
        if not filtered:
            print(f"{Colors.RED}No tweaks found in category: {category}{Colors.RESET}")
            return
        tweaks_to_show = filtered
        print(f"{Colors.CYAN}Tweaks in category: {category}{Colors.RESET}\n")
    else:
        tweaks_to_show = TWEAKS
        print(f"{Colors.CYAN}All available tweaks ({len(TWEAKS)} total){Colors.RESET}\n")
    
    current_category = None
    for tweak in tweaks_to_show:
        if tweak.category != current_category:
            current_category = tweak.category
            print(f"\n{Colors.BOLD}{Colors.BLUE}━━━ {current_category.value} ━━━{Colors.RESET}")
        
        badges = []
        if tweak.dangerous:
            badges.append(f"{Colors.RED}⚠ RISKY{Colors.RESET}")
        if tweak.requires_sudo:
            badges.append(f"{Colors.YELLOW}🔐 SUDO{Colors.RESET}")
        if tweak.restart_app:
            badges.append(f"{Colors.DIM}↻{tweak.restart_app}{Colors.RESET}")
        
        badge_str = " ".join(badges)
        if badge_str:
            badge_str = f" [{badge_str}]"
        
        print(f"  {Colors.GREEN}{tweak.id:30}{Colors.RESET} {tweak.name}{badge_str}")
        print(f"  {Colors.DIM}{' ' * 30} {tweak.description}{Colors.RESET}")


def show_status():
    """Show the status of all tweaks."""
    print_header()
    print(f"{Colors.CYAN}Checking tweak status...{Colors.RESET}\n")
    
    enabled_count = 0
    current_category = None
    
    for tweak in TWEAKS:
        if tweak.category != current_category:
            current_category = tweak.category
            print(f"\n{Colors.BOLD}{Colors.BLUE}━━━ {current_category.value} ━━━{Colors.RESET}")
        
        is_enabled = check_tweak_status(tweak)
        if is_enabled:
            enabled_count += 1
            status = f"{Colors.GREEN}● ENABLED{Colors.RESET}"
        else:
            status = f"{Colors.DIM}○ disabled{Colors.RESET}"
        
        print(f"  {status}  {tweak.name}")
    
    print(f"\n{Colors.CYAN}Summary: {enabled_count}/{len(TWEAKS)} tweaks enabled{Colors.RESET}")


def enable_tweak(tweak_id: str, skip_restart: bool = False):
    """Enable a specific tweak."""
    tweak = get_tweak_by_id(tweak_id)
    if not tweak:
        print(f"{Colors.RED}Error: Tweak '{tweak_id}' not found.{Colors.RESET}")
        print(f"Use 'nugget_cli.py list' to see available tweaks.")
        return False
    
    print(f"{Colors.CYAN}Enabling: {tweak.name}{Colors.RESET}")
    
    if tweak.dangerous:
        print(f"{Colors.YELLOW}⚠ Warning: This tweak may affect system stability.{Colors.RESET}")
        confirm = input("Continue? (y/N): ")
        if confirm.lower() != 'y':
            print("Cancelled.")
            return False
    
    success, output = run_command(tweak.enable_command)
    
    if success:
        print(f"{Colors.GREEN}✓ Enabled: {tweak.name}{Colors.RESET}")
        if tweak.restart_app and not skip_restart:
            print(f"{Colors.DIM}Restarting {tweak.restart_app}...{Colors.RESET}")
            run_command(f"killall {tweak.restart_app}")
        return True
    else:
        print(f"{Colors.RED}✗ Failed: {output}{Colors.RESET}")
        return False


def disable_tweak(tweak_id: str, skip_restart: bool = False):
    """Disable a specific tweak."""
    tweak = get_tweak_by_id(tweak_id)
    if not tweak:
        print(f"{Colors.RED}Error: Tweak '{tweak_id}' not found.{Colors.RESET}")
        return False
    
    print(f"{Colors.CYAN}Disabling: {tweak.name}{Colors.RESET}")
    
    success, output = run_command(tweak.disable_command)
    
    if success:
        print(f"{Colors.GREEN}✓ Disabled: {tweak.name}{Colors.RESET}")
        if tweak.restart_app and not skip_restart:
            print(f"{Colors.DIM}Restarting {tweak.restart_app}...{Colors.RESET}")
            run_command(f"killall {tweak.restart_app}")
        return True
    else:
        print(f"{Colors.RED}✗ Failed: {output}{Colors.RESET}")
        return False


def apply_tweaks(tweak_ids: List[str]):
    """Apply multiple tweaks at once."""
    print_header()
    
    # Validate all tweaks first
    valid_tweaks = []
    for tid in tweak_ids:
        tweak = get_tweak_by_id(tid)
        if tweak:
            valid_tweaks.append(tweak)
        else:
            print(f"{Colors.YELLOW}Warning: '{tid}' not found, skipping.{Colors.RESET}")
    
    if not valid_tweaks:
        print(f"{Colors.RED}No valid tweaks to apply.{Colors.RESET}")
        return
    
    print(f"{Colors.CYAN}Applying {len(valid_tweaks)} tweaks...{Colors.RESET}\n")
    
    apps_to_restart = set()
    success_count = 0
    
    for tweak in valid_tweaks:
        success, _ = run_command(tweak.enable_command)
        if success:
            success_count += 1
            print(f"  {Colors.GREEN}✓{Colors.RESET} {tweak.name}")
            if tweak.restart_app:
                apps_to_restart.add(tweak.restart_app)
        else:
            print(f"  {Colors.RED}✗{Colors.RESET} {tweak.name}")
    
    # Restart affected apps
    for app in apps_to_restart:
        print(f"\n{Colors.DIM}Restarting {app}...{Colors.RESET}")
        run_command(f"killall {app}")
    
    print(f"\n{Colors.CYAN}Applied {success_count}/{len(valid_tweaks)} tweaks successfully.{Colors.RESET}")


def search_tweaks(term: str):
    """Search tweaks by name or description."""
    print_header()
    
    term_lower = term.lower()
    matches = [t for t in TWEAKS if term_lower in t.name.lower() or term_lower in t.description.lower() or term_lower in t.id.lower()]
    
    if not matches:
        print(f"{Colors.YELLOW}No tweaks found matching '{term}'{Colors.RESET}")
        return
    
    print(f"{Colors.CYAN}Found {len(matches)} tweaks matching '{term}':{Colors.RESET}\n")
    
    for tweak in matches:
        is_enabled = check_tweak_status(tweak)
        status = f"{Colors.GREEN}●{Colors.RESET}" if is_enabled else f"{Colors.DIM}○{Colors.RESET}"
        print(f"  {status} {Colors.GREEN}{tweak.id}{Colors.RESET}")
        print(f"    {tweak.name}")
        print(f"    {Colors.DIM}{tweak.description}{Colors.RESET}\n")


def show_tweak_info(tweak_id: str):
    """Show detailed information about a tweak."""
    tweak = get_tweak_by_id(tweak_id)
    if not tweak:
        print(f"{Colors.RED}Error: Tweak '{tweak_id}' not found.{Colors.RESET}")
        return
    
    print_header()
    is_enabled = check_tweak_status(tweak)
    
    print(f"{Colors.BOLD}{tweak.name}{Colors.RESET}")
    print(f"{Colors.DIM}ID: {tweak.id}{Colors.RESET}")
    print(f"Category: {tweak.category.value}")
    print(f"Status: {Colors.GREEN}ENABLED{Colors.RESET}" if is_enabled else f"Status: {Colors.DIM}DISABLED{Colors.RESET}")
    print(f"\n{tweak.description}")
    
    if tweak.dangerous:
        print(f"\n{Colors.RED}⚠ Warning: This tweak may affect system stability.{Colors.RESET}")
    if tweak.requires_sudo:
        print(f"{Colors.YELLOW}🔐 Requires administrator privileges.{Colors.RESET}")
    if tweak.restart_app:
        print(f"{Colors.DIM}↻ Will restart {tweak.restart_app} when applied.{Colors.RESET}")
    
    print(f"\n{Colors.DIM}Enable command:{Colors.RESET}")
    print(f"  {tweak.enable_command}")
    print(f"\n{Colors.DIM}Disable command:{Colors.RESET}")
    print(f"  {tweak.disable_command}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Nugget for Mac - macOS Customization Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s list                      List all tweaks
  %(prog)s list --category dock      List dock tweaks  
  %(prog)s status                    Show status of all tweaks
  %(prog)s enable dock_autohide_delay Enable a tweak
  %(prog)s disable dock_autohide_delay Disable a tweak
  %(prog)s apply id1 id2 id3         Enable multiple tweaks
  %(prog)s search animation          Search for tweaks
  %(prog)s info dock_autohide_delay  Show tweak details
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List available tweaks')
    list_parser.add_argument('--category', '-c', help='Filter by category')
    
    # Status command
    subparsers.add_parser('status', help='Show status of all tweaks')
    
    # Enable command
    enable_parser = subparsers.add_parser('enable', help='Enable a tweak')
    enable_parser.add_argument('tweak_id', help='ID of the tweak to enable')
    enable_parser.add_argument('--no-restart', action='store_true', help='Skip app restart')
    
    # Disable command
    disable_parser = subparsers.add_parser('disable', help='Disable a tweak')
    disable_parser.add_argument('tweak_id', help='ID of the tweak to disable')
    disable_parser.add_argument('--no-restart', action='store_true', help='Skip app restart')
    
    # Apply command
    apply_parser = subparsers.add_parser('apply', help='Apply multiple tweaks')
    apply_parser.add_argument('tweak_ids', nargs='+', help='IDs of tweaks to apply')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search tweaks')
    search_parser.add_argument('term', help='Search term')
    
    # Info command
    info_parser = subparsers.add_parser('info', help='Show tweak details')
    info_parser.add_argument('tweak_id', help='ID of the tweak')
    
    args = parser.parse_args()
    
    if args.command == 'list':
        list_tweaks(args.category)
    elif args.command == 'status':
        show_status()
    elif args.command == 'enable':
        enable_tweak(args.tweak_id, args.no_restart)
    elif args.command == 'disable':
        disable_tweak(args.tweak_id, args.no_restart)
    elif args.command == 'apply':
        apply_tweaks(args.tweak_ids)
    elif args.command == 'search':
        search_tweaks(args.term)
    elif args.command == 'info':
        show_tweak_info(args.tweak_id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
