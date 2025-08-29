#!/bin/bash

# Script to synchronize documentation from docs to wiki
# Copies all .md files from docs and converts GitHub links to wiki format

set -e

# Directories
DOCS_DIR="../docs"
WIKI_DIR="."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}Starting synchronization from docs to wiki...${NC}"

# Check if docs directory exists
if [ ! -d "$DOCS_DIR" ]; then
    echo -e "${RED}Error: docs directory not found at $DOCS_DIR${NC}"
    exit 1
fi

# Copy all .md files from docs to wiki
echo -e "${YELLOW}Copying .md files from docs...${NC}"
for file in "$DOCS_DIR"/*.md; do
    if [ -f "$file" ]; then
        filename=$(basename "$file")
        echo "Copying $filename"
        cp "$file" "$WIKI_DIR/$filename"
    fi
done

# Convert GitHub .md links to wiki format in all .md files
echo -e "${YELLOW}Converting GitHub links to wiki format...${NC}"
for file in "$WIKI_DIR"/*.md; do
    if [ -f "$file" ]; then
        filename=$(basename "$file")
        echo "Processing links in $filename"
        
        # Convert [text](file.md) to [text](file)
        sed -i '/\(\[[^]]*\]\)(https\?:\/\/.*\.md)/!s/\(\[[^]]*\]\)(\([^)]*\)\.md)/\1(\2)/g' "$file"
        
        # Convert [text](file.md#anchor) to [text](file#anchor)
        sed -i '/\(\[[^]]*\]\)(https\?:\/\/.*\.md#.*)/!s/\(\[[^]]*\]\)(\([^)]*\)\.md#\([^)]*\))/\1(\2#\3)/g' "$file"
    fi
done

echo -e "${GREEN}Synchronization completed successfully!${NC}"
echo -e "${YELLOW}Note: Files that exist only in wiki (not in docs) were not affected.${NC}"

# List files that were synchronized
echo -e "${GREEN}Synchronized files:${NC}"
for file in "$DOCS_DIR"/*.md; do
    if [ -f "$file" ]; then
        echo "  - $(basename "$file")"
    fi
done