#!/usr/bin/env python3
"""
Setup script to create version-specific commits and tags.

Run this AFTER initializing the git repo and making the initial commit.
It creates branches/tags for each test version.

Usage:
    python scripts/setup_versions.py
"""

import subprocess
import sys
from pathlib import Path

# Version configurations
VERSIONS = [
    ("1.6.0", "v1.6.0", "Old baseline version for major upgrade testing"),
    ("1.7.0", "v1.7.0", "Minor version baseline"),
    ("1.7.4", "v1.7.4", "Current stable simulation"),
    ("1.7.5", "v1.7.5", "Patch upgrade test"),
    ("1.8.0", "v1.8.0", "Minor upgrade test"),
    ("2.0.0", "v2.0.0", "Major upgrade test"),
]


def run(cmd, check=True):
    """Run a shell command."""
    print(f"  $ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and result.returncode != 0:
        print(f"ERROR: {result.stderr}")
        sys.exit(1)
    return result


def update_version(version: str):
    """Update __version__.py and setup.py with new version."""
    # Update __version__.py
    version_file = Path("whisperjav/__version__.py")
    version_file.write_text(f'"""Version information for WhisperJAV test stub."""\n\n__version__ = "{version}"\n')
    print(f"  Updated {version_file} to {version}")


def main():
    print("WhisperJAV Test Stub - Version Setup Script")
    print("=" * 50)
    print()

    # Check we're in the right directory
    if not Path("whisperjav/__version__.py").exists():
        print("ERROR: Run this script from the repository root")
        sys.exit(1)

    # Check git is initialized
    result = run("git status", check=False)
    if result.returncode != 0:
        print("ERROR: Git repository not initialized")
        print("Run: git init && git add . && git commit -m 'Initial commit'")
        sys.exit(1)

    print("Creating version tags...")
    print()

    for version, tag, description in VERSIONS:
        print(f"Creating {tag} ({description})...")

        # Update version
        update_version(version)

        # Commit
        run(f'git add whisperjav/__version__.py')
        run(f'git commit -m "Release {tag}: {description}"')

        # Create tag
        run(f'git tag -a {tag} -m "{description}"')

        print(f"  Created tag: {tag}")
        print()

    # Return to latest version
    latest_version = VERSIONS[-2][0]  # 1.8.0 as "latest stable"
    update_version(latest_version)
    run('git add whisperjav/__version__.py')
    run('git commit -m "Set version to latest stable"')

    print()
    print("=" * 50)
    print("Setup complete!")
    print()
    print("Tags created:")
    for _, tag, desc in VERSIONS:
        print(f"  {tag}: {desc}")
    print()
    print("Next steps:")
    print("  1. Create GitHub repository: gh repo create meizhong986/whisperjav-test --public")
    print("  2. Add remote: git remote add origin https://github.com/meizhong986/whisperjav-test.git")
    print("  3. Push all: git push -u origin main && git push --tags")
    print("  4. Create GitHub releases for each tag")
    print()


if __name__ == "__main__":
    main()
