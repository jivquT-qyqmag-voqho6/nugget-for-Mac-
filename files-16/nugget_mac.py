#!/usr/bin/env python3
"""
Nugget for Mac - macOS Customization Tool
Unlock hidden features and customize your Mac without compromising security.
Inspired by the iOS Nugget tool by LeminLimez.

Author: Claude (Anthropic)
License: MIT
"""

import subprocess
import json
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from dataclasses import dataclass
from typing import Optional, List, Callable
from enum import Enum
import threading
from datetime import datetime

# ============================================================================
# TWEAK DEFINITIONS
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
    """Represents a single macOS tweak/customization."""
    id: str
    name: str
    description: str
    category: TweakCategory
    enable_command: str
    disable_command: str
    check_command: Optional[str] = None
    requires_restart: bool = False
    restart_app: Optional[str] = None  # App to restart (e.g., "Dock", "Finder")
    dangerous: bool = False
    requires_sudo: bool = False
    

# All available tweaks
TWEAKS: List[Tweak] = [
    # ==================== DOCK & DESKTOP ====================
    Tweak(
        id="dock_autohide_delay",
        name="Remove Dock Auto-Hide Delay",
        description="Removes the delay when showing the Dock in auto-hide mode",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock autohide-delay -float 0",
        disable_command="defaults delete com.apple.dock autohide-delay",
        check_command="defaults read com.apple.dock autohide-delay 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_animation_speed",
        name="Speed Up Dock Animation",
        description="Makes the Dock appear/disappear instantly",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock autohide-time-modifier -float 0.15",
        disable_command="defaults delete com.apple.dock autohide-time-modifier",
        check_command="defaults read com.apple.dock autohide-time-modifier 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_no_recents",
        name="Hide Recent Apps in Dock",
        description="Removes the recent applications section from the Dock",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock show-recents -bool false",
        disable_command="defaults write com.apple.dock show-recents -bool true",
        check_command="defaults read com.apple.dock show-recents 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_scroll_gestures",
        name="Enable Dock Scroll Gestures",
        description="Scroll up on a Dock icon to see all windows",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock scroll-to-open -bool true",
        disable_command="defaults write com.apple.dock scroll-to-open -bool false",
        check_command="defaults read com.apple.dock scroll-to-open 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_single_app_mode",
        name="Single App Mode",
        description="Clicking an app hides all other apps",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock single-app -bool true",
        disable_command="defaults write com.apple.dock single-app -bool false",
        check_command="defaults read com.apple.dock single-app 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_highlight_stack",
        name="Highlight Stack Items on Hover",
        description="Highlights items in stacks when hovering",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock mouse-over-hilite-stack -bool true",
        disable_command="defaults write com.apple.dock mouse-over-hilite-stack -bool false",
        check_command="defaults read com.apple.dock mouse-over-hilite-stack 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_minimize_to_app",
        name="Minimize Windows to App Icon",
        description="Minimizes windows into their app icon instead of separate Dock items",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock minimize-to-application -bool true",
        disable_command="defaults write com.apple.dock minimize-to-application -bool false",
        check_command="defaults read com.apple.dock minimize-to-application 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_spring_loading",
        name="Enable Dock Spring Loading",
        description="Drag files over Dock icons to open apps",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock enable-spring-load-actions-on-all-items -bool true",
        disable_command="defaults write com.apple.dock enable-spring-load-actions-on-all-items -bool false",
        check_command="defaults read com.apple.dock enable-spring-load-actions-on-all-items 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="dock_spacer_small",
        name="Add Small Spacer to Dock",
        description="Adds a small blank space to organize Dock icons",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.dock persistent-apps -array-add '{\"tile-type\"=\"small-spacer-tile\";}'",
        disable_command="echo 'Remove spacer manually from Dock'",
        restart_app="Dock"
    ),
    Tweak(
        id="desktop_show_drives",
        name="Show Hard Drives on Desktop",
        description="Display hard drive icons on the desktop",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.finder ShowHardDrivesOnDesktop -bool true",
        disable_command="defaults write com.apple.finder ShowHardDrivesOnDesktop -bool false",
        check_command="defaults read com.apple.finder ShowHardDrivesOnDesktop 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="desktop_show_external",
        name="Show External Drives on Desktop",
        description="Display external drive icons on the desktop",
        category=TweakCategory.DOCK,
        enable_command="defaults write com.apple.finder ShowExternalHardDrivesOnDesktop -bool true",
        disable_command="defaults write com.apple.finder ShowExternalHardDrivesOnDesktop -bool false",
        check_command="defaults read com.apple.finder ShowExternalHardDrivesOnDesktop 2>/dev/null",
        restart_app="Finder"
    ),
    
    # ==================== FINDER ====================
    Tweak(
        id="finder_show_hidden",
        name="Show Hidden Files",
        description="Display hidden files and folders in Finder",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder AppleShowAllFiles -bool true",
        disable_command="defaults write com.apple.finder AppleShowAllFiles -bool false",
        check_command="defaults read com.apple.finder AppleShowAllFiles 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_show_extensions",
        name="Always Show File Extensions",
        description="Display file extensions for all files",
        category=TweakCategory.FINDER,
        enable_command="defaults write NSGlobalDomain AppleShowAllExtensions -bool true",
        disable_command="defaults write NSGlobalDomain AppleShowAllExtensions -bool false",
        check_command="defaults read NSGlobalDomain AppleShowAllExtensions 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_path_bar",
        name="Show Path Bar",
        description="Display the full path at the bottom of Finder windows",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder ShowPathbar -bool true",
        disable_command="defaults write com.apple.finder ShowPathbar -bool false",
        check_command="defaults read com.apple.finder ShowPathbar 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_status_bar",
        name="Show Status Bar",
        description="Display item count and available space in Finder",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder ShowStatusBar -bool true",
        disable_command="defaults write com.apple.finder ShowStatusBar -bool false",
        check_command="defaults read com.apple.finder ShowStatusBar 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_posix_path",
        name="Show POSIX Path in Title",
        description="Display the full POSIX path in Finder window titles",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder _FXShowPosixPathInTitle -bool true",
        disable_command="defaults write com.apple.finder _FXShowPosixPathInTitle -bool false",
        check_command="defaults read com.apple.finder _FXShowPosixPathInTitle 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_default_list",
        name="Default to List View",
        description="Open new Finder windows in list view by default",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder FXPreferredViewStyle -string 'Nlsv'",
        disable_command="defaults write com.apple.finder FXPreferredViewStyle -string 'icnv'",
        check_command="defaults read com.apple.finder FXPreferredViewStyle 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_search_current",
        name="Search Current Folder by Default",
        description="When searching, search the current folder instead of the entire Mac",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder FXDefaultSearchScope -string 'SCcf'",
        disable_command="defaults write com.apple.finder FXDefaultSearchScope -string 'SCev'",
        check_command="defaults read com.apple.finder FXDefaultSearchScope 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_no_ds_store_network",
        name="No .DS_Store on Network Drives",
        description="Prevent .DS_Store files on network volumes",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool true",
        disable_command="defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool false",
        check_command="defaults read com.apple.desktopservices DSDontWriteNetworkStores 2>/dev/null"
    ),
    Tweak(
        id="finder_no_ds_store_usb",
        name="No .DS_Store on USB Drives",
        description="Prevent .DS_Store files on USB volumes",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.desktopservices DSDontWriteUSBStores -bool true",
        disable_command="defaults write com.apple.desktopservices DSDontWriteUSBStores -bool false",
        check_command="defaults read com.apple.desktopservices DSDontWriteUSBStores 2>/dev/null"
    ),
    Tweak(
        id="finder_quit_option",
        name="Enable Finder Quit Menu",
        description="Add a Quit option to Finder's menu",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder QuitMenuItem -bool true",
        disable_command="defaults write com.apple.finder QuitMenuItem -bool false",
        check_command="defaults read com.apple.finder QuitMenuItem 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="finder_no_warning_extension",
        name="Disable Extension Change Warning",
        description="Don't warn when changing file extensions",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.finder FXEnableExtensionChangeWarning -bool false",
        disable_command="defaults write com.apple.finder FXEnableExtensionChangeWarning -bool true",
        check_command="defaults read com.apple.finder FXEnableExtensionChangeWarning 2>/dev/null"
    ),
    Tweak(
        id="finder_airdrop_all",
        name="AirDrop Over Ethernet",
        description="Enable AirDrop over Ethernet and on unsupported Macs",
        category=TweakCategory.FINDER,
        enable_command="defaults write com.apple.NetworkBrowser BrowseAllInterfaces -bool true",
        disable_command="defaults write com.apple.NetworkBrowser BrowseAllInterfaces -bool false",
        check_command="defaults read com.apple.NetworkBrowser BrowseAllInterfaces 2>/dev/null"
    ),
    Tweak(
        id="finder_spring_loading",
        name="Enable Spring Loading Folders",
        description="Drag files over folders to open them automatically",
        category=TweakCategory.FINDER,
        enable_command="defaults write NSGlobalDomain com.apple.springing.enabled -bool true",
        disable_command="defaults write NSGlobalDomain com.apple.springing.enabled -bool false",
        check_command="defaults read NSGlobalDomain com.apple.springing.enabled 2>/dev/null"
    ),
    Tweak(
        id="finder_quick_spring",
        name="Fast Spring Loading",
        description="Reduce the delay for spring loading folders",
        category=TweakCategory.FINDER,
        enable_command="defaults write NSGlobalDomain com.apple.springing.delay -float 0.2",
        disable_command="defaults delete NSGlobalDomain com.apple.springing.delay",
        check_command="defaults read NSGlobalDomain com.apple.springing.delay 2>/dev/null"
    ),
    Tweak(
        id="finder_library_visible",
        name="Show ~/Library Folder",
        description="Make the Library folder visible in your home directory",
        category=TweakCategory.FINDER,
        enable_command="chflags nohidden ~/Library",
        disable_command="chflags hidden ~/Library"
    ),
    
    # ==================== SCREENSHOTS ====================
    Tweak(
        id="screenshot_no_shadow",
        name="Disable Screenshot Shadows",
        description="Remove the drop shadow from window screenshots",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture disable-shadow -bool true",
        disable_command="defaults write com.apple.screencapture disable-shadow -bool false",
        check_command="defaults read com.apple.screencapture disable-shadow 2>/dev/null"
    ),
    Tweak(
        id="screenshot_format_png",
        name="Screenshot Format: PNG",
        description="Save screenshots as PNG files",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture type -string 'png'",
        disable_command="defaults delete com.apple.screencapture type",
        check_command="defaults read com.apple.screencapture type 2>/dev/null"
    ),
    Tweak(
        id="screenshot_format_jpg",
        name="Screenshot Format: JPG",
        description="Save screenshots as JPG files (smaller file size)",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture type -string 'jpg'",
        disable_command="defaults delete com.apple.screencapture type",
        check_command="defaults read com.apple.screencapture type 2>/dev/null"
    ),
    Tweak(
        id="screenshot_location_desktop",
        name="Screenshots to Desktop",
        description="Save screenshots to the Desktop folder",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture location ~/Desktop",
        disable_command="defaults delete com.apple.screencapture location",
        check_command="defaults read com.apple.screencapture location 2>/dev/null"
    ),
    Tweak(
        id="screenshot_location_screenshots",
        name="Screenshots to ~/Screenshots",
        description="Save screenshots to a dedicated Screenshots folder",
        category=TweakCategory.SCREENSHOTS,
        enable_command="mkdir -p ~/Screenshots && defaults write com.apple.screencapture location ~/Screenshots",
        disable_command="defaults delete com.apple.screencapture location",
        check_command="defaults read com.apple.screencapture location 2>/dev/null"
    ),
    Tweak(
        id="screenshot_no_thumbnail",
        name="Disable Screenshot Thumbnail Preview",
        description="Skip the floating thumbnail when taking screenshots",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture show-thumbnail -bool false",
        disable_command="defaults write com.apple.screencapture show-thumbnail -bool true",
        check_command="defaults read com.apple.screencapture show-thumbnail 2>/dev/null"
    ),
    Tweak(
        id="screenshot_include_date",
        name="Include Date in Screenshot Names",
        description="Add date and time to screenshot filenames",
        category=TweakCategory.SCREENSHOTS,
        enable_command="defaults write com.apple.screencapture include-date -bool true",
        disable_command="defaults write com.apple.screencapture include-date -bool false",
        check_command="defaults read com.apple.screencapture include-date 2>/dev/null"
    ),
    
    # ==================== ANIMATIONS & EFFECTS ====================
    Tweak(
        id="anim_no_bounce",
        name="Disable App Bounce Animation",
        description="Stop apps from bouncing in the Dock when launching",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write com.apple.dock no-bouncing -bool true",
        disable_command="defaults write com.apple.dock no-bouncing -bool false",
        check_command="defaults read com.apple.dock no-bouncing 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="anim_fast_expose",
        name="Speed Up Mission Control",
        description="Faster Mission Control animations",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write com.apple.dock expose-animation-duration -float 0.1",
        disable_command="defaults delete com.apple.dock expose-animation-duration",
        check_command="defaults read com.apple.dock expose-animation-duration 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="anim_fast_launchpad",
        name="Speed Up Launchpad",
        description="Faster Launchpad show/hide animations",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write com.apple.dock springboard-show-duration -float 0.1 && defaults write com.apple.dock springboard-hide-duration -float 0.1",
        disable_command="defaults delete com.apple.dock springboard-show-duration && defaults delete com.apple.dock springboard-hide-duration",
        check_command="defaults read com.apple.dock springboard-show-duration 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="anim_no_transparency",
        name="Reduce Transparency",
        description="Disable transparency effects for better performance",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write com.apple.universalaccess reduceTransparency -bool true",
        disable_command="defaults write com.apple.universalaccess reduceTransparency -bool false",
        check_command="defaults read com.apple.universalaccess reduceTransparency 2>/dev/null"
    ),
    Tweak(
        id="anim_fast_resize",
        name="Fast Window Resize",
        description="Speed up window resize animations",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write NSGlobalDomain NSWindowResizeTime -float 0.001",
        disable_command="defaults delete NSGlobalDomain NSWindowResizeTime",
        check_command="defaults read NSGlobalDomain NSWindowResizeTime 2>/dev/null"
    ),
    Tweak(
        id="anim_no_smooth_scroll",
        name="Disable Smooth Scrolling",
        description="Use classic instant scrolling",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write NSGlobalDomain NSScrollAnimationEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSScrollAnimationEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSScrollAnimationEnabled 2>/dev/null"
    ),
    Tweak(
        id="anim_rubber_band",
        name="Disable Rubber Band Scrolling",
        description="Remove the bounce effect when scrolling past content",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write -g NSScrollViewRubberbanding -bool false",
        disable_command="defaults delete -g NSScrollViewRubberbanding",
        check_command="defaults read -g NSScrollViewRubberbanding 2>/dev/null"
    ),
    Tweak(
        id="anim_fast_sheets",
        name="Fast Dialog Sheets",
        description="Speed up sheet dialog animations",
        category=TweakCategory.ANIMATIONS,
        enable_command="defaults write NSGlobalDomain NSWindowResizeTime .01",
        disable_command="defaults delete NSGlobalDomain NSWindowResizeTime",
        check_command="defaults read NSGlobalDomain NSWindowResizeTime 2>/dev/null"
    ),
    
    # ==================== HIDDEN FEATURES ====================
    Tweak(
        id="hidden_app_expose",
        name="App Exposé Gesture",
        description="Swipe down with 3/4 fingers for App Exposé",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.dock showAppExposeGestureEnabled -bool true",
        disable_command="defaults write com.apple.dock showAppExposeGestureEnabled -bool false",
        check_command="defaults read com.apple.dock showAppExposeGestureEnabled 2>/dev/null",
        restart_app="Dock"
    ),
    Tweak(
        id="hidden_debug_menu_app_store",
        name="App Store Debug Menu",
        description="Enable the hidden Debug menu in App Store",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.appstore ShowDebugMenu -bool true",
        disable_command="defaults write com.apple.appstore ShowDebugMenu -bool false",
        check_command="defaults read com.apple.appstore ShowDebugMenu 2>/dev/null"
    ),
    Tweak(
        id="hidden_debug_menu_contacts",
        name="Contacts Debug Menu",
        description="Enable the hidden Debug menu in Contacts",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.addressbook ABShowDebugMenu -bool true",
        disable_command="defaults write com.apple.addressbook ABShowDebugMenu -bool false",
        check_command="defaults read com.apple.addressbook ABShowDebugMenu 2>/dev/null"
    ),
    Tweak(
        id="hidden_debug_menu_disk_utility",
        name="Disk Utility Debug Menu",
        description="Show all partitions and hidden debug options",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.DiskUtility DUDebugMenuEnabled -bool true && defaults write com.apple.DiskUtility advanced-image-options -bool true",
        disable_command="defaults write com.apple.DiskUtility DUDebugMenuEnabled -bool false",
        check_command="defaults read com.apple.DiskUtility DUDebugMenuEnabled 2>/dev/null"
    ),
    Tweak(
        id="hidden_quicklook_text",
        name="Quick Look Text Selection",
        description="Enable text selection in Quick Look preview",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.finder QLEnableTextSelection -bool true",
        disable_command="defaults write com.apple.finder QLEnableTextSelection -bool false",
        check_command="defaults read com.apple.finder QLEnableTextSelection 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="hidden_help_floating",
        name="Non-Floating Help Viewer",
        description="Make Help Viewer windows behave like normal windows",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.helpviewer DevMode -bool true",
        disable_command="defaults write com.apple.helpviewer DevMode -bool false",
        check_command="defaults read com.apple.helpviewer DevMode 2>/dev/null"
    ),
    Tweak(
        id="hidden_crash_report_detail",
        name="Detailed Crash Reports",
        description="Show more detailed crash reports as notifications",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.CrashReporter UseUNC 1",
        disable_command="defaults write com.apple.CrashReporter UseUNC 0",
        check_command="defaults read com.apple.CrashReporter UseUNC 2>/dev/null"
    ),
    Tweak(
        id="hidden_menubar_clock_flash",
        name="Flashing Time Separators",
        description="Make the time separators in menu bar flash",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.menuextra.clock FlashDateSeparators -bool true",
        disable_command="defaults write com.apple.menuextra.clock FlashDateSeparators -bool false",
        check_command="defaults read com.apple.menuextra.clock FlashDateSeparators 2>/dev/null"
    ),
    Tweak(
        id="hidden_screenshots_window_info",
        name="Include Window Info in Screenshots",
        description="Add extra metadata to window screenshots",
        category=TweakCategory.HIDDEN,
        enable_command="defaults write com.apple.screencapture AppleFirstWeekday -bool true",
        disable_command="defaults delete com.apple.screencapture AppleFirstWeekday",
        check_command="defaults read com.apple.screencapture AppleFirstWeekday 2>/dev/null"
    ),
    
    # ==================== PERFORMANCE ====================
    Tweak(
        id="perf_disable_window_animations",
        name="Disable Window Animations",
        description="No animations when opening/closing windows",
        category=TweakCategory.PERFORMANCE,
        enable_command="defaults write NSGlobalDomain NSAutomaticWindowAnimationsEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticWindowAnimationsEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticWindowAnimationsEnabled 2>/dev/null"
    ),
    Tweak(
        id="perf_disable_quick_look_anim",
        name="Disable Quick Look Animations",
        description="Instant Quick Look without animations",
        category=TweakCategory.PERFORMANCE,
        enable_command="defaults write -g QLPanelAnimationDuration -float 0",
        disable_command="defaults delete -g QLPanelAnimationDuration",
        check_command="defaults read -g QLPanelAnimationDuration 2>/dev/null"
    ),
    Tweak(
        id="perf_disable_info_anim",
        name="Disable Info Window Animations",
        description="Instant Get Info windows",
        category=TweakCategory.PERFORMANCE,
        enable_command="defaults write com.apple.finder DisableAllAnimations -bool true",
        disable_command="defaults write com.apple.finder DisableAllAnimations -bool false",
        check_command="defaults read com.apple.finder DisableAllAnimations 2>/dev/null",
        restart_app="Finder"
    ),
    Tweak(
        id="perf_fast_key_repeat",
        name="Ultra Fast Key Repeat",
        description="Maximum keyboard repeat speed",
        category=TweakCategory.PERFORMANCE,
        enable_command="defaults write NSGlobalDomain KeyRepeat -int 1 && defaults write NSGlobalDomain InitialKeyRepeat -int 10",
        disable_command="defaults delete NSGlobalDomain KeyRepeat && defaults delete NSGlobalDomain InitialKeyRepeat",
        check_command="defaults read NSGlobalDomain KeyRepeat 2>/dev/null"
    ),
    Tweak(
        id="perf_disable_resume",
        name="Disable App Resume",
        description="Don't restore app windows on launch",
        category=TweakCategory.PERFORMANCE,
        enable_command="defaults write com.apple.systempreferences NSQuitAlwaysKeepsWindows -bool false",
        disable_command="defaults write com.apple.systempreferences NSQuitAlwaysKeepsWindows -bool true",
        check_command="defaults read com.apple.systempreferences NSQuitAlwaysKeepsWindows 2>/dev/null"
    ),
    Tweak(
        id="perf_disable_sudden_motion",
        name="Disable Sudden Motion Sensor",
        description="Disable SMS for SSDs (not needed for flash storage)",
        category=TweakCategory.PERFORMANCE,
        enable_command="sudo pmset -a sms 0",
        disable_command="sudo pmset -a sms 1",
        requires_sudo=True
    ),
    Tweak(
        id="perf_disable_hibernate",
        name="Disable Hibernation",
        description="Use sleep instead of hibernate (saves disk space)",
        category=TweakCategory.PERFORMANCE,
        enable_command="sudo pmset -a hibernatemode 0",
        disable_command="sudo pmset -a hibernatemode 3",
        requires_sudo=True,
        dangerous=True
    ),
    
    # ==================== SECURITY & PRIVACY ====================
    Tweak(
        id="sec_require_password",
        name="Require Password Immediately",
        description="Require password immediately after sleep",
        category=TweakCategory.SECURITY,
        enable_command="defaults write com.apple.screensaver askForPassword -int 1 && defaults write com.apple.screensaver askForPasswordDelay -int 0",
        disable_command="defaults write com.apple.screensaver askForPassword -int 0",
        check_command="defaults read com.apple.screensaver askForPassword 2>/dev/null"
    ),
    Tweak(
        id="sec_show_wifi_password",
        name="Show Wi-Fi Password in Keychain",
        description="Easier access to saved Wi-Fi passwords",
        category=TweakCategory.SECURITY,
        enable_command="security set-keychain-settings -t 7200",
        disable_command="security set-keychain-settings -t 300",
    ),
    Tweak(
        id="sec_disable_gatekeeper",
        name="Allow Apps from Anywhere",
        description="Disable Gatekeeper restrictions (security risk!)",
        category=TweakCategory.SECURITY,
        enable_command="sudo spctl --master-disable",
        disable_command="sudo spctl --master-enable",
        dangerous=True,
        requires_sudo=True
    ),
    Tweak(
        id="sec_disable_remote_login",
        name="Disable Remote Login",
        description="Turn off SSH access to this Mac",
        category=TweakCategory.SECURITY,
        enable_command="sudo systemsetup -setremotelogin off",
        disable_command="sudo systemsetup -setremotelogin on",
        requires_sudo=True
    ),
    Tweak(
        id="sec_firewall_stealth",
        name="Enable Stealth Mode",
        description="Don't respond to network probes (enhanced security)",
        category=TweakCategory.SECURITY,
        enable_command="sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode on",
        disable_command="sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode off",
        requires_sudo=True
    ),
    
    # ==================== ACCESSIBILITY ====================
    Tweak(
        id="acc_reduce_motion",
        name="Reduce Motion",
        description="Minimize animations system-wide",
        category=TweakCategory.ACCESSIBILITY,
        enable_command="defaults write com.apple.universalaccess reduceMotion -bool true",
        disable_command="defaults write com.apple.universalaccess reduceMotion -bool false",
        check_command="defaults read com.apple.universalaccess reduceMotion 2>/dev/null"
    ),
    Tweak(
        id="acc_increase_contrast",
        name="Increase Contrast",
        description="Make UI elements more visible",
        category=TweakCategory.ACCESSIBILITY,
        enable_command="defaults write com.apple.universalaccess increaseContrast -bool true",
        disable_command="defaults write com.apple.universalaccess increaseContrast -bool false",
        check_command="defaults read com.apple.universalaccess increaseContrast 2>/dev/null"
    ),
    Tweak(
        id="acc_cursor_size",
        name="Larger Cursor",
        description="Increase mouse cursor size",
        category=TweakCategory.ACCESSIBILITY,
        enable_command="defaults write com.apple.universalaccess mouseDriverCursorSize -float 1.5",
        disable_command="defaults write com.apple.universalaccess mouseDriverCursorSize -float 1",
        check_command="defaults read com.apple.universalaccess mouseDriverCursorSize 2>/dev/null"
    ),
    Tweak(
        id="acc_three_finger_drag",
        name="Three Finger Drag",
        description="Enable three-finger window dragging",
        category=TweakCategory.ACCESSIBILITY,
        enable_command="defaults write com.apple.AppleMultitouchTrackpad TrackpadThreeFingerDrag -bool true && defaults write com.apple.driver.AppleBluetoothMultitouch.trackpad TrackpadThreeFingerDrag -bool true",
        disable_command="defaults write com.apple.AppleMultitouchTrackpad TrackpadThreeFingerDrag -bool false && defaults write com.apple.driver.AppleBluetoothMultitouch.trackpad TrackpadThreeFingerDrag -bool false",
        check_command="defaults read com.apple.AppleMultitouchTrackpad TrackpadThreeFingerDrag 2>/dev/null"
    ),
    Tweak(
        id="acc_tap_to_click",
        name="Tap to Click",
        description="Enable tap-to-click on trackpad",
        category=TweakCategory.ACCESSIBILITY,
        enable_command="defaults write com.apple.AppleMultitouchTrackpad Clicking -bool true && defaults write com.apple.driver.AppleBluetoothMultitouch.trackpad Clicking -bool true",
        disable_command="defaults write com.apple.AppleMultitouchTrackpad Clicking -bool false && defaults write com.apple.driver.AppleBluetoothMultitouch.trackpad Clicking -bool false",
        check_command="defaults read com.apple.AppleMultitouchTrackpad Clicking 2>/dev/null"
    ),
    
    # ==================== SAFARI ====================
    Tweak(
        id="safari_dev_menu",
        name="Enable Developer Menu",
        description="Show the Develop menu in Safari",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari IncludeDevelopMenu -bool true && defaults write com.apple.Safari WebKitDeveloperExtrasEnabledPreferenceKey -bool true && defaults write com.apple.Safari com.apple.Safari.ContentPageGroupIdentifier.WebKit2DeveloperExtrasEnabled -bool true",
        disable_command="defaults write com.apple.Safari IncludeDevelopMenu -bool false",
        check_command="defaults read com.apple.Safari IncludeDevelopMenu 2>/dev/null"
    ),
    Tweak(
        id="safari_full_url",
        name="Show Full URLs",
        description="Display the complete URL in Safari's address bar",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari ShowFullURLInSmartSearchField -bool true",
        disable_command="defaults write com.apple.Safari ShowFullURLInSmartSearchField -bool false",
        check_command="defaults read com.apple.Safari ShowFullURLInSmartSearchField 2>/dev/null"
    ),
    Tweak(
        id="safari_status_bar",
        name="Show Status Bar",
        description="Display the status bar showing link URLs",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari ShowOverlayStatusBar -bool true",
        disable_command="defaults write com.apple.Safari ShowOverlayStatusBar -bool false",
        check_command="defaults read com.apple.Safari ShowOverlayStatusBar 2>/dev/null"
    ),
    Tweak(
        id="safari_no_autofill",
        name="Disable AutoFill",
        description="Turn off form auto-fill for security",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari AutoFillFromAddressBook -bool false && defaults write com.apple.Safari AutoFillPasswords -bool false && defaults write com.apple.Safari AutoFillCreditCardData -bool false && defaults write com.apple.Safari AutoFillMiscellaneousForms -bool false",
        disable_command="defaults write com.apple.Safari AutoFillFromAddressBook -bool true && defaults write com.apple.Safari AutoFillPasswords -bool true",
        check_command="defaults read com.apple.Safari AutoFillPasswords 2>/dev/null"
    ),
    Tweak(
        id="safari_no_open_safe",
        name="Disable 'Open Safe Files'",
        description="Don't automatically open downloaded files",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari AutoOpenSafeDownloads -bool false",
        disable_command="defaults write com.apple.Safari AutoOpenSafeDownloads -bool true",
        check_command="defaults read com.apple.Safari AutoOpenSafeDownloads 2>/dev/null"
    ),
    Tweak(
        id="safari_backspace",
        name="Enable Backspace Navigation",
        description="Use backspace key to go back in Safari",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari com.apple.Safari.ContentPageGroupIdentifier.WebKit2BackspaceKeyNavigationEnabled -bool true",
        disable_command="defaults write com.apple.Safari com.apple.Safari.ContentPageGroupIdentifier.WebKit2BackspaceKeyNavigationEnabled -bool false",
        check_command="defaults read com.apple.Safari com.apple.Safari.ContentPageGroupIdentifier.WebKit2BackspaceKeyNavigationEnabled 2>/dev/null"
    ),
    Tweak(
        id="safari_favicon",
        name="Show Favicons in Tabs",
        description="Display website icons in Safari tabs",
        category=TweakCategory.SAFARI,
        enable_command="defaults write com.apple.Safari ShowIconsInTabs -bool true",
        disable_command="defaults write com.apple.Safari ShowIconsInTabs -bool false",
        check_command="defaults read com.apple.Safari ShowIconsInTabs 2>/dev/null"
    ),
    
    # ==================== TERMINAL & SHELL ====================
    Tweak(
        id="terminal_utf8",
        name="UTF-8 in Terminal",
        description="Enable UTF-8 character encoding in Terminal",
        category=TweakCategory.TERMINAL,
        enable_command="defaults write com.apple.terminal StringEncodings -array 4",
        disable_command="defaults delete com.apple.terminal StringEncodings",
        check_command="defaults read com.apple.terminal StringEncodings 2>/dev/null"
    ),
    Tweak(
        id="terminal_secure_keyboard",
        name="Secure Keyboard Entry",
        description="Enable secure keyboard entry in Terminal",
        category=TweakCategory.TERMINAL,
        enable_command="defaults write com.apple.terminal SecureKeyboardEntry -bool true",
        disable_command="defaults write com.apple.terminal SecureKeyboardEntry -bool false",
        check_command="defaults read com.apple.terminal SecureKeyboardEntry 2>/dev/null"
    ),
    Tweak(
        id="shell_autocomplete_case",
        name="Case-Insensitive Tab Completion",
        description="Make tab completion case-insensitive in Terminal",
        category=TweakCategory.TERMINAL,
        enable_command="echo 'set completion-ignore-case On' >> ~/.inputrc",
        disable_command="sed -i '' '/completion-ignore-case/d' ~/.inputrc"
    ),
    
    # ==================== MISCELLANEOUS ====================
    Tweak(
        id="misc_expanded_save",
        name="Expanded Save Dialogs",
        description="Always expand save/print dialogs by default",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode -bool true && defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode2 -bool true && defaults write NSGlobalDomain PMPrintingExpandedStateForPrint -bool true && defaults write NSGlobalDomain PMPrintingExpandedStateForPrint2 -bool true",
        disable_command="defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode -bool false && defaults write NSGlobalDomain NSNavPanelExpandedStateForSaveMode2 -bool false",
        check_command="defaults read NSGlobalDomain NSNavPanelExpandedStateForSaveMode 2>/dev/null"
    ),
    Tweak(
        id="misc_auto_quit_printer",
        name="Auto-Quit Printer App",
        description="Automatically quit the printer app when jobs complete",
        category=TweakCategory.MISC,
        enable_command="defaults write com.apple.print.PrintingPrefs 'Quit When Finished' -bool true",
        disable_command="defaults write com.apple.print.PrintingPrefs 'Quit When Finished' -bool false",
        check_command="defaults read com.apple.print.PrintingPrefs 'Quit When Finished' 2>/dev/null"
    ),
    Tweak(
        id="misc_check_updates_daily",
        name="Daily Software Update Check",
        description="Check for software updates daily",
        category=TweakCategory.MISC,
        enable_command="defaults write com.apple.SoftwareUpdate ScheduleFrequency -int 1",
        disable_command="defaults write com.apple.SoftwareUpdate ScheduleFrequency -int 7",
        check_command="defaults read com.apple.SoftwareUpdate ScheduleFrequency 2>/dev/null"
    ),
    Tweak(
        id="misc_disable_smart_quotes",
        name="Disable Smart Quotes",
        description="Use straight quotes instead of curly quotes",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled 2>/dev/null"
    ),
    Tweak(
        id="misc_disable_smart_dashes",
        name="Disable Smart Dashes",
        description="Use regular dashes instead of em-dashes",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSAutomaticDashSubstitutionEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticDashSubstitutionEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticDashSubstitutionEnabled 2>/dev/null"
    ),
    Tweak(
        id="misc_disable_autocorrect",
        name="Disable Auto-Correct",
        description="Turn off automatic spelling correction",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSAutomaticSpellingCorrectionEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticSpellingCorrectionEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticSpellingCorrectionEnabled 2>/dev/null"
    ),
    Tweak(
        id="misc_disable_auto_period",
        name="Disable Auto Period",
        description="Don't add period with double-space",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSAutomaticPeriodSubstitutionEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticPeriodSubstitutionEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticPeriodSubstitutionEnabled 2>/dev/null"
    ),
    Tweak(
        id="misc_disable_text_suggestions",
        name="Disable Text Suggestions",
        description="Turn off inline text suggestions while typing",
        category=TweakCategory.MISC,
        enable_command="defaults write NSGlobalDomain NSAutomaticTextCompletionEnabled -bool false",
        disable_command="defaults write NSGlobalDomain NSAutomaticTextCompletionEnabled -bool true",
        check_command="defaults read NSGlobalDomain NSAutomaticTextCompletionEnabled 2>/dev/null"
    ),
    Tweak(
        id="misc_crash_reporter_dialog",
        name="Crash Reporter as Dialog",
        description="Show crash reporter as notification instead of dialog",
        category=TweakCategory.MISC,
        enable_command="defaults write com.apple.CrashReporter DialogType -string 'none'",
        disable_command="defaults write com.apple.CrashReporter DialogType -string 'crashreport'",
        check_command="defaults read com.apple.CrashReporter DialogType 2>/dev/null"
    ),
    Tweak(
        id="misc_bluetooth_audio_quality",
        name="Better Bluetooth Audio",
        description="Increase Bluetooth audio quality codec",
        category=TweakCategory.MISC,
        enable_command="defaults write com.apple.BluetoothAudioAgent 'Apple Bitpool Min (editable)' -int 40",
        disable_command="defaults delete com.apple.BluetoothAudioAgent 'Apple Bitpool Min (editable)'",
        check_command="defaults read com.apple.BluetoothAudioAgent 'Apple Bitpool Min (editable)' 2>/dev/null"
    ),
    Tweak(
        id="misc_subpixel_rendering",
        name="Enable Subpixel Font Rendering",
        description="Better text rendering on non-Retina displays",
        category=TweakCategory.MISC,
        enable_command="defaults write -g CGFontRenderingFontSmoothingDisabled -bool false",
        disable_command="defaults write -g CGFontRenderingFontSmoothingDisabled -bool true",
        check_command="defaults read -g CGFontRenderingFontSmoothingDisabled 2>/dev/null"
    ),
]


# ============================================================================
# GUI APPLICATION
# ============================================================================

class NuggetMacApp:
    """Main application class for Nugget for Mac."""
    
    # Color scheme
    COLORS = {
        'bg_dark': '#1a1a2e',
        'bg_medium': '#16213e',
        'bg_light': '#0f3460',
        'accent': '#e94560',
        'accent_hover': '#ff6b6b',
        'text': '#eaeaea',
        'text_dim': '#a0a0a0',
        'success': '#4ecca3',
        'warning': '#ffc107',
        'danger': '#ff4757',
        'card': '#1f2940',
    }
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🍎 Nugget for Mac")
        self.root.geometry("1100x750")
        self.root.minsize(900, 600)
        
        # Configure root
        self.root.configure(bg=self.COLORS['bg_dark'])
        
        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self._configure_styles()
        
        # Track applied tweaks
        self.tweak_vars: dict[str, tk.BooleanVar] = {}
        self.tweak_widgets: dict[str, tk.Frame] = {}
        
        # Build UI
        self._create_ui()
        
        # Initial status check
        self.root.after(100, self._check_all_tweaks)
    
    def _configure_styles(self):
        """Configure ttk styles for the application."""
        # Notebook (tabs)
        self.style.configure('TNotebook', 
                           background=self.COLORS['bg_dark'],
                           borderwidth=0)
        self.style.configure('TNotebook.Tab',
                           background=self.COLORS['bg_medium'],
                           foreground=self.COLORS['text'],
                           padding=[20, 10],
                           font=('SF Pro Display', 11))
        self.style.map('TNotebook.Tab',
                      background=[('selected', self.COLORS['accent'])],
                      foreground=[('selected', '#ffffff')])
        
        # Frame
        self.style.configure('TFrame', background=self.COLORS['bg_dark'])
        self.style.configure('Card.TFrame', background=self.COLORS['card'])
        
        # Labels
        self.style.configure('TLabel', 
                           background=self.COLORS['bg_dark'],
                           foreground=self.COLORS['text'],
                           font=('SF Pro Display', 11))
        self.style.configure('Header.TLabel',
                           font=('SF Pro Display', 24, 'bold'),
                           foreground=self.COLORS['accent'])
        self.style.configure('Subheader.TLabel',
                           font=('SF Pro Display', 14),
                           foreground=self.COLORS['text_dim'])
        self.style.configure('TweakName.TLabel',
                           font=('SF Pro Display', 12, 'bold'),
                           foreground=self.COLORS['text'])
        self.style.configure('TweakDesc.TLabel',
                           font=('SF Pro Display', 10),
                           foreground=self.COLORS['text_dim'])
        
        # Buttons
        self.style.configure('TButton',
                           background=self.COLORS['accent'],
                           foreground='#ffffff',
                           font=('SF Pro Display', 11, 'bold'),
                           padding=[15, 8])
        self.style.map('TButton',
                      background=[('active', self.COLORS['accent_hover'])])
        
        # Checkbutton
        self.style.configure('TCheckbutton',
                           background=self.COLORS['card'],
                           foreground=self.COLORS['text'],
                           font=('SF Pro Display', 11))
        
        # Scrollbar
        self.style.configure('Vertical.TScrollbar',
                           background=self.COLORS['bg_medium'],
                           troughcolor=self.COLORS['bg_dark'],
                           borderwidth=0)
    
    def _create_ui(self):
        """Create the main user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, style='TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = ttk.Frame(main_frame, style='TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, 
                               text="🍎 Nugget for Mac",
                               style='Header.TLabel')
        title_label.pack(side=tk.LEFT)
        
        subtitle_label = ttk.Label(header_frame,
                                  text="Unlock hidden macOS features — no jailbreak required",
                                  style='Subheader.TLabel')
        subtitle_label.pack(side=tk.LEFT, padx=(20, 0), pady=(8, 0))
        
        # Action buttons on the right
        btn_frame = ttk.Frame(header_frame, style='TFrame')
        btn_frame.pack(side=tk.RIGHT)
        
        self.apply_btn = tk.Button(btn_frame,
                                   text="✓ Apply Selected",
                                   command=self._apply_selected,
                                   bg=self.COLORS['success'],
                                   fg='#ffffff',
                                   font=('SF Pro Display', 11, 'bold'),
                                   relief=tk.FLAT,
                                   padx=15,
                                   pady=8,
                                   cursor='hand2')
        self.apply_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.revert_btn = tk.Button(btn_frame,
                                    text="↺ Revert Selected",
                                    command=self._revert_selected,
                                    bg=self.COLORS['warning'],
                                    fg='#1a1a2e',
                                    font=('SF Pro Display', 11, 'bold'),
                                    relief=tk.FLAT,
                                    padx=15,
                                    pady=8,
                                    cursor='hand2')
        self.revert_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        refresh_btn = tk.Button(btn_frame,
                               text="🔄 Refresh",
                               command=self._check_all_tweaks,
                               bg=self.COLORS['bg_light'],
                               fg=self.COLORS['text'],
                               font=('SF Pro Display', 11),
                               relief=tk.FLAT,
                               padx=15,
                               pady=8,
                               cursor='hand2')
        refresh_btn.pack(side=tk.LEFT)
        
        # Notebook (tabs)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs for each category
        self.category_frames: dict[TweakCategory, ttk.Frame] = {}
        
        for category in TweakCategory:
            # Create tab frame
            tab_frame = ttk.Frame(self.notebook, style='TFrame')
            self.notebook.add(tab_frame, text=f" {category.value} ")
            
            # Create scrollable canvas
            canvas = tk.Canvas(tab_frame, 
                             bg=self.COLORS['bg_dark'],
                             highlightthickness=0)
            scrollbar = ttk.Scrollbar(tab_frame, 
                                     orient=tk.VERTICAL, 
                                     command=canvas.yview)
            
            scrollable_frame = ttk.Frame(canvas, style='TFrame')
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e, c=canvas: c.configure(scrollregion=c.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            # Mouse wheel scrolling
            def _on_mousewheel(event, c=canvas):
                c.yview_scroll(int(-1 * (event.delta / 120)), "units")
            
            canvas.bind_all("<MouseWheel>", _on_mousewheel)
            
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            self.category_frames[category] = scrollable_frame
        
        # Populate tweaks
        self._populate_tweaks()
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready. Check the tweaks you want to apply.")
        status_bar = ttk.Label(main_frame, 
                              textvariable=self.status_var,
                              style='TLabel')
        status_bar.pack(fill=tk.X, pady=(10, 0))
        
        # Log panel (collapsible)
        log_frame = ttk.Frame(main_frame, style='TFrame')
        log_frame.pack(fill=tk.X, pady=(10, 0))
        
        log_btn = tk.Button(log_frame,
                           text="📋 Show Log",
                           command=self._toggle_log,
                           bg=self.COLORS['bg_medium'],
                           fg=self.COLORS['text'],
                           font=('SF Pro Display', 10),
                           relief=tk.FLAT,
                           padx=10,
                           pady=5,
                           cursor='hand2')
        log_btn.pack(anchor=tk.W)
        
        self.log_text = scrolledtext.ScrolledText(log_frame,
                                                  height=8,
                                                  bg=self.COLORS['bg_medium'],
                                                  fg=self.COLORS['text'],
                                                  font=('SF Mono', 10),
                                                  relief=tk.FLAT)
        self.log_text.pack(fill=tk.X, pady=(5, 0))
        self.log_text.pack_forget()  # Start hidden
        self.log_visible = False
    
    def _populate_tweaks(self):
        """Populate the UI with tweak cards."""
        for tweak in TWEAKS:
            parent = self.category_frames[tweak.category]
            
            # Card frame
            card = tk.Frame(parent, 
                          bg=self.COLORS['card'],
                          padx=15,
                          pady=12)
            card.pack(fill=tk.X, padx=10, pady=5)
            
            # Checkbox variable
            var = tk.BooleanVar(value=False)
            self.tweak_vars[tweak.id] = var
            
            # Left side: checkbox and info
            left_frame = tk.Frame(card, bg=self.COLORS['card'])
            left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            # Checkbox
            cb = tk.Checkbutton(left_frame,
                               variable=var,
                               bg=self.COLORS['card'],
                               activebackground=self.COLORS['card'],
                               selectcolor=self.COLORS['bg_dark'],
                               cursor='hand2')
            cb.pack(side=tk.LEFT, padx=(0, 10))
            
            # Info
            info_frame = tk.Frame(left_frame, bg=self.COLORS['card'])
            info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            # Name with badges
            name_frame = tk.Frame(info_frame, bg=self.COLORS['card'])
            name_frame.pack(anchor=tk.W)
            
            name_label = tk.Label(name_frame,
                                 text=tweak.name,
                                 bg=self.COLORS['card'],
                                 fg=self.COLORS['text'],
                                 font=('SF Pro Display', 12, 'bold'))
            name_label.pack(side=tk.LEFT)
            
            if tweak.dangerous:
                danger_badge = tk.Label(name_frame,
                                       text=" ⚠ RISKY ",
                                       bg=self.COLORS['danger'],
                                       fg='#ffffff',
                                       font=('SF Pro Display', 9, 'bold'))
                danger_badge.pack(side=tk.LEFT, padx=(8, 0))
            
            if tweak.requires_sudo:
                sudo_badge = tk.Label(name_frame,
                                     text=" 🔐 SUDO ",
                                     bg=self.COLORS['warning'],
                                     fg='#1a1a2e',
                                     font=('SF Pro Display', 9, 'bold'))
                sudo_badge.pack(side=tk.LEFT, padx=(8, 0))
            
            if tweak.restart_app:
                restart_badge = tk.Label(name_frame,
                                        text=f" ↻ Restarts {tweak.restart_app} ",
                                        bg=self.COLORS['bg_light'],
                                        fg=self.COLORS['text'],
                                        font=('SF Pro Display', 9))
                restart_badge.pack(side=tk.LEFT, padx=(8, 0))
            
            # Description
            desc_label = tk.Label(info_frame,
                                 text=tweak.description,
                                 bg=self.COLORS['card'],
                                 fg=self.COLORS['text_dim'],
                                 font=('SF Pro Display', 10),
                                 anchor=tk.W)
            desc_label.pack(anchor=tk.W, pady=(3, 0))
            
            # Right side: status indicator
            self.status_label = tk.Label(card,
                                        text="○",
                                        bg=self.COLORS['card'],
                                        fg=self.COLORS['text_dim'],
                                        font=('SF Pro Display', 16))
            self.status_label.pack(side=tk.RIGHT, padx=(10, 0))
            
            # Store reference
            self.tweak_widgets[tweak.id] = {
                'card': card,
                'status': self.status_label,
                'checkbox': cb,
                'var': var
            }
    
    def _toggle_log(self):
        """Toggle log panel visibility."""
        if self.log_visible:
            self.log_text.pack_forget()
            self.log_visible = False
        else:
            self.log_text.pack(fill=tk.X, pady=(5, 0))
            self.log_visible = True
    
    def _log(self, message: str, level: str = "info"):
        """Add a message to the log."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        prefix = {"info": "ℹ️", "success": "✅", "error": "❌", "warning": "⚠️"}.get(level, "")
        self.log_text.insert(tk.END, f"[{timestamp}] {prefix} {message}\n")
        self.log_text.see(tk.END)
    
    def _run_command(self, command: str) -> tuple[bool, str]:
        """Execute a shell command and return success status and output."""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            output = result.stdout + result.stderr
            success = result.returncode == 0
            return success, output.strip()
        except subprocess.TimeoutExpired:
            return False, "Command timed out"
        except Exception as e:
            return False, str(e)
    
    def _check_tweak_status(self, tweak: Tweak) -> bool:
        """Check if a tweak is currently enabled."""
        if not tweak.check_command:
            return False
        
        success, output = self._run_command(tweak.check_command)
        
        if not success or not output:
            return False
        
        # Check for common "enabled" values
        output = output.lower().strip()
        return output in ['1', 'true', 'yes'] or (output and output not in ['0', 'false', 'no'])
    
    def _check_all_tweaks(self):
        """Check the status of all tweaks."""
        self.status_var.set("Checking tweak status...")
        self._log("Checking all tweak statuses...")
        
        def check():
            for tweak in TWEAKS:
                is_enabled = self._check_tweak_status(tweak)
                
                # Update UI (must be done on main thread)
                self.root.after(0, lambda t=tweak, e=is_enabled: self._update_tweak_ui(t, e))
            
            self.root.after(0, lambda: self.status_var.set("Ready. Check the tweaks you want to apply."))
            self.root.after(0, lambda: self._log("Status check complete", "success"))
        
        threading.Thread(target=check, daemon=True).start()
    
    def _update_tweak_ui(self, tweak: Tweak, is_enabled: bool):
        """Update the UI for a single tweak."""
        widgets = self.tweak_widgets.get(tweak.id)
        if widgets:
            status_label = widgets['status']
            if is_enabled:
                status_label.configure(text="●", fg=self.COLORS['success'])
            else:
                status_label.configure(text="○", fg=self.COLORS['text_dim'])
    
    def _restart_app(self, app_name: str):
        """Restart a system application."""
        self._log(f"Restarting {app_name}...")
        self._run_command(f"killall {app_name}")
    
    def _apply_selected(self):
        """Apply all selected tweaks."""
        selected = [tweak for tweak in TWEAKS if self.tweak_vars[tweak.id].get()]
        
        if not selected:
            messagebox.showinfo("No Selection", "Please select at least one tweak to apply.")
            return
        
        # Check for dangerous tweaks
        dangerous = [t for t in selected if t.dangerous]
        if dangerous:
            names = ", ".join(t.name for t in dangerous)
            if not messagebox.askyesno("Warning", 
                f"The following tweaks may affect system stability:\n\n{names}\n\nProceed anyway?"):
                return
        
        # Check for sudo tweaks
        sudo_tweaks = [t for t in selected if t.requires_sudo]
        if sudo_tweaks:
            names = ", ".join(t.name for t in sudo_tweaks)
            messagebox.showinfo("Admin Required", 
                f"The following tweaks require administrator privileges:\n\n{names}\n\n"
                "You may be prompted for your password.")
        
        self.status_var.set(f"Applying {len(selected)} tweaks...")
        
        def apply():
            apps_to_restart = set()
            success_count = 0
            
            for tweak in selected:
                self._log(f"Applying: {tweak.name}")
                success, output = self._run_command(tweak.enable_command)
                
                if success:
                    success_count += 1
                    self._log(f"Applied: {tweak.name}", "success")
                    if tweak.restart_app:
                        apps_to_restart.add(tweak.restart_app)
                else:
                    self._log(f"Failed: {tweak.name} - {output}", "error")
            
            # Restart affected apps
            for app in apps_to_restart:
                self._restart_app(app)
            
            self.root.after(0, lambda: self.status_var.set(f"Applied {success_count}/{len(selected)} tweaks"))
            self.root.after(0, self._check_all_tweaks)
        
        threading.Thread(target=apply, daemon=True).start()
    
    def _revert_selected(self):
        """Revert all selected tweaks."""
        selected = [tweak for tweak in TWEAKS if self.tweak_vars[tweak.id].get()]
        
        if not selected:
            messagebox.showinfo("No Selection", "Please select at least one tweak to revert.")
            return
        
        if not messagebox.askyesno("Confirm Revert", 
            f"This will revert {len(selected)} tweak(s) to default settings. Continue?"):
            return
        
        self.status_var.set(f"Reverting {len(selected)} tweaks...")
        
        def revert():
            apps_to_restart = set()
            success_count = 0
            
            for tweak in selected:
                self._log(f"Reverting: {tweak.name}")
                success, output = self._run_command(tweak.disable_command)
                
                if success:
                    success_count += 1
                    self._log(f"Reverted: {tweak.name}", "success")
                    if tweak.restart_app:
                        apps_to_restart.add(tweak.restart_app)
                else:
                    self._log(f"Failed to revert: {tweak.name} - {output}", "error")
            
            # Restart affected apps
            for app in apps_to_restart:
                self._restart_app(app)
            
            self.root.after(0, lambda: self.status_var.set(f"Reverted {success_count}/{len(selected)} tweaks"))
            self.root.after(0, self._check_all_tweaks)
        
        threading.Thread(target=revert, daemon=True).start()


def main():
    """Entry point for the application."""
    # Check if running on macOS
    if sys.platform != 'darwin':
        print("⚠️  Nugget for Mac is designed for macOS.")
        print("    Some features may not work on other operating systems.")
        print()
    
    root = tk.Tk()
    
    # Set app icon (if available)
    try:
        # You can add a custom icon here
        pass
    except Exception:
        pass
    
    app = NuggetMacApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
