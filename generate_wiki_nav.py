import json
import os

def generate_wiki_nav():
    sidebar_path = '../docs/.vitepress/sidebar.json'
    wiki_dir = '.'
    
    with open(sidebar_path, 'r') as f:
        sidebar = json.load(f)

    # Generate _Sidebar.md
    sidebar_content = "[**🏠 Home**](https://github.com/minios-linux/minios-live/wiki)\n\n"
    
    # Generate Home.md
    home_content = "# Welcome to the MiniOS wiki! 🌟\n\n"
    home_content += "**MiniOS** is a reliable and user-friendly portable Linux distribution with a graphical interface. Built on Debian, it offers flexibility and portability for system recovery, portable computing, and daily use.\n\n"

    icons = {
        "About MiniOS": "📋",
        "Installation": "🚀",
        "Configuration": "⚙️",
        "Administration": "🛡️",
        "Development": "🛠️"
    }

    for section in sidebar:
        title = section['text']
        icon = icons.get(title, "📂")
        
        # Add to Sidebar
        sidebar_content += f"**{icon} {title}**\n"
        
        # Add to Home
        home_content += f"## {icon} {title}\n"
        
        if 'items' in section:
            for item in section['items']:
                text = item['text']
                # Handle nested items (like USB Creation Tools)
                if 'items' in item:
                    # Link to the parent item if it has a link, otherwise just text
                    if 'link' in item:
                        link = item['link'].split('/')[-1]
                        sidebar_content += f"  - [{text}]({link})\n"
                        home_content += f"  - **[{text}]({link})**\n"
                    else:
                        sidebar_content += f"  - {text}\n"
                        home_content += f"  - **{text}**\n"
                        
                    for subitem in item['items']:
                        subtext = subitem['text']
                        sublink = subitem['link'].split('/')[-1]
                        sidebar_content += f"    - [{subtext}]({sublink})\n"
                        # We don't add subitems to Home.md to keep it clean, or maybe we should?
                        # The previous Home.md didn't have sub-sub items usually, but let's stick to main items.
                        # Actually, for USB tools, the previous Home.md just linked the overview.
                else:
                    link = item['link'].split('/')[-1]
                    sidebar_content += f"  - [{text}]({link})\n"
                    home_content += f"  - **[{text}]({link})**\n"
        
        sidebar_content += "\n"
        home_content += "\n"

    # Add Footer to Home.md
    home_content += "## 🌐 Additional Resources\n"
    home_content += "  - **Official Website**: [minios.dev](https://minios.dev)\n"
    home_content += "  - **Source Code**: [GitHub Repository](https://github.com/minios-linux/minios-live)\n"
    home_content += "  - **Download Latest Release**: [GitHub Releases](https://github.com/minios-linux/minios-live/releases)\n"

    with open(os.path.join(wiki_dir, '_Sidebar.md'), 'w') as f:
        f.write(sidebar_content)
        
    with open(os.path.join(wiki_dir, 'Home.md'), 'w') as f:
        f.write(home_content)
        
    # Also update index.md in wiki to match Home.md
    with open(os.path.join(wiki_dir, 'index.md'), 'w') as f:
        f.write(home_content)

if __name__ == "__main__":
    generate_wiki_nav()
