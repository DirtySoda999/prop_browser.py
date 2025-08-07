# Prop Browser

## What It Is
A graphical user interface (GUI) tool for browsing and selecting GTA V props using a searchable list. Built with tkinter for easy prop management in map editing workflows.

## What It Can Do
* Display categorized lists of GTA V props
* Search and filter props by name or category
* Load prop data from JSON files or use built in samples
* Provide a user friendly selection interface
* Return selected prop information for use in other tools
* Support callback functions for integration with other applications
* Handle missing data files gracefully with fallback samples

## How To Use

### Basic Usage
```bash
python prop_browser.py
```

### Requirements
* Python 3.6+
* tkinter (usually included with Python)
* Optional: gta_props.json file for full prop database

### What You'll See
* A window with a searchable list of props
* Categories like Buildings, Vegetation, Street Furniture
* Search box to filter props by name
* Select button to choose props
* Status information about loaded data

### Using with Prop Database
* Place `gta_props.json` in the same folder
* The browser will automatically load all available props
* Without the file, it uses built in sample props

### Integration Example
```python
from prop_browser import PropBrowser

def on_prop_selected(prop_name):
    print(f"Selected: {prop_name}")

browser = PropBrowser(callback=on_prop_selected)
browser.show()
```

### Features
* Real time search filtering
* Organized by prop categories
* Easy selection and confirmation
* Lightweight and fast
* No external dependencies beyond tkinter

### Data Format
Expects JSON files with this structure:
```json
{
  "Buildings": [
    {"name": "prop_building_01", "description": "Office building"}
  ],
  "Vegetation": [...]
}
```

### Tips
* Use with generate_prop_database tool to create complete prop lists
* Perfect for YMAP editing workflows
* Can be integrated into larger map editing applications
* Search supports partial name matching
* Categories help organize large prop collections

### Troubleshooting
* If GUI doesn't appear, check tkinter installation
* Missing props? Ensure gta_props.json is in the correct location
* Search not working? Try clearing the search box and typing again
* Window too small? Resize using corner handles