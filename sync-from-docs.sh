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

# Copy all .md files from docs to wiki (flattening structure)
echo -e "${YELLOW}Copying .md files from docs...${NC}"
find "$DOCS_DIR" -name "*.md" | grep -v "node_modules" | while read file; do
    filename=$(basename "$file")
    
    # Skip index.md as it is now VitePress specific
    if [ "$filename" == "index.md" ]; then
        echo "Skipping index.md (VitePress specific)"
        continue
    fi
    
    # Skip Home.md and _Sidebar.md from docs as they are generated
    if [ "$filename" == "Home.md" ] || [ "$filename" == "_Sidebar.md" ]; then
        echo "Skipping $filename (will be generated)"
        continue
    fi

    echo "Copying $filename"
    cp "$file" "$WIKI_DIR/$filename"
done

# Generate Home.md and _Sidebar.md from sidebar.json
echo -e "${YELLOW}Generating Home.md and _Sidebar.md...${NC}"
python3 generate_wiki_nav.py

# Convert GitHub .md links to wiki format in all .md files
echo -e "${YELLOW}Converting GitHub links to wiki format...${NC}"
for file in "$WIKI_DIR"/*.md; do
    if [ -f "$file" ]; then
        filename=$(basename "$file")
        echo "Processing links in $filename"
        
        # Convert [text](/folder/file.md) to [text](file)
        # This handles the absolute paths used in VitePress
        sed -i 's|(\(/[a-zA-Z0-9_-]\+\)\+/\([^)]*\)\.md)|(\2)|g' "$file"
        
        # Convert [text](file.md) to [text](file) (legacy relative links if any)
        sed -i '/\(\[[^]]*\]\)(https\?:\/\/.*\.md)/!s/\(\[[^]]*\]\)(\([^)]*\)\.md)/\1(\2)/g' "$file"
        
        # Convert [text](file.md#anchor) to [text](file#anchor)
        sed -i '/\(\[[^]]*\]\)(https\?:\/\/.*\.md#.*)/!s/\(\[[^]]*\]\)(\([^)]*\)\.md#\([^)]*\))/\1(\2#\3)/g' "$file"
    fi
done

echo -e "${GREEN}Synchronization completed successfully!${NC}"
echo -e "${YELLOW}Note: Files that exist only in wiki (not in docs) were not affected.${NC}"

# List files that were synchronized
echo -e "${GREEN}Synchronized files:${NC}"
find "$DOCS_DIR" -name "*.md" | while read file; do
    echo "  - $(basename "$file")"
done