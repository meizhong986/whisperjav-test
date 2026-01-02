#!/bin/bash
# Create GitHub releases for all test versions
# Run AFTER pushing tags to GitHub

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Creating GitHub releases..."
echo ""

# Create releases (oldest to newest)
gh release create v1.6.0 \
    --title "v1.6.0 - Old Baseline" \
    --notes-file "$SCRIPT_DIR/release_notes/v1.6.0.md"
echo "Created v1.6.0"

gh release create v1.7.0 \
    --title "v1.7.0 - Minor Version Baseline" \
    --notes-file "$SCRIPT_DIR/release_notes/v1.7.0.md"
echo "Created v1.7.0"

gh release create v1.7.4 \
    --title "v1.7.4 - Current Stable Simulation" \
    --notes-file "$SCRIPT_DIR/release_notes/v1.7.4.md"
echo "Created v1.7.4"

gh release create v1.7.5 \
    --title "v1.7.5 - Patch Release" \
    --notes-file "$SCRIPT_DIR/release_notes/v1.7.5.md"
echo "Created v1.7.5"

gh release create v1.8.0 \
    --title "v1.8.0 - Minor Update" \
    --notes-file "$SCRIPT_DIR/release_notes/v1.8.0.md"
echo "Created v1.8.0"

gh release create v2.0.0 \
    --title "v2.0.0 - Major Release" \
    --notes-file "$SCRIPT_DIR/release_notes/v2.0.0.md"
echo "Created v2.0.0"

echo ""
echo "All releases created!"
echo ""
echo "To create the security release, run:"
echo "  gh release create v1.7.5-security --title 'v1.7.5-security - CRITICAL SECURITY UPDATE' --notes-file scripts/release_notes/v1.7.5-security.md"
