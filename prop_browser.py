#!/usr/bin/env python3

import os
import tkinter as tk
from tkinter import ttk, simpledialog
import json
from typing import Dict, List, Any, Callable, Optional

class PropBrowser:
    """A browser for GTA V props to use in the YMAP editor."""

    def __init__(self, parent, on_select_callback: Callable[[str], None]):
        """Initialize the prop browser.

        Args:
            parent: The parent tkinter widget
            on_select_callback: Callback function when a prop is selected
        """
        self.parent = parent
        self.on_select_callback = on_select_callback
        self.prop_data = {}
        self.categories = []
        self.current_category = None
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self._on_search_changed)
        
        # Load prop data
        self._load_prop_data()
        
        # Create the browser window
        self._create_browser()

    def _load_prop_data(self):
        """Load prop data from JSON database or fallback to sample data"""
        try:
            # Try to load from gta_props.json file
            json_path = os.path.join(os.path.dirname(__file__), 'gta_props.json')
            if os.path.exists(json_path):
                with open(json_path, 'r', encoding='utf-8') as f:
                    self.prop_data = json.load(f)
                    self.categories = list(self.prop_data.keys())
                    return
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load prop database from JSON file: {e}")
            print("Falling back to default sample data...")
        
        # Fallback to sample data if JSON loading fails
        self.prop_data = {
            "Buildings": [
                {"name": "prop_building_office_01", "description": "Office Building"},
                {"name": "prop_building_hotel_01", "description": "Hotel Building"},
                {"name": "prop_bldg_01", "description": "Generic Building 1"},
                {"name": "prop_bldg_02", "description": "Generic Building 2"}
            ],
            "Vegetation": [
                {"name": "prop_tree_pine_01", "description": "Pine Tree 1"},
                {"name": "prop_tree_pine_02", "description": "Pine Tree 2"},
                {"name": "prop_tree_oak_01", "description": "Oak Tree"},
                {"name": "prop_bush_01", "description": "Bush 1"}
            ],
            "Street Furniture": [
                {"name": "prop_bench_01", "description": "Bench"},
                {"name": "prop_bin_01", "description": "Trash Bin"},
                {"name": "prop_streetlight_01", "description": "Street Light"},
                {"name": "prop_busstop_01", "description": "Bus Stop"}
            ],
            "Vehicles": [
                {"name": "prop_car_01", "description": "Car 1"},
                {"name": "prop_car_02", "description": "Car 2"},
                {"name": "prop_truck_01", "description": "Truck 1"}
            ],
            "Misc": [
                {"name": "prop_sign_01", "description": "Sign 1"},
                {"name": "prop_barrier_01", "description": "Barrier"},
                {"name": "prop_box_01", "description": "Box"}
            ]
        }
        
        self.categories = list(self.prop_data.keys())

    def _create_browser(self):
        """Create the prop browser interface."""
        # Main frame
        self.frame = ttk.Frame(self.parent)
        self.frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Search bar
        search_frame = ttk.Frame(self.frame)
        search_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(search_frame, text="Search Props:").pack(side=tk.LEFT, padx=(0, 5))
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Category selection
        category_frame = ttk.Frame(self.frame)
        category_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(category_frame, text="Category:").pack(side=tk.LEFT, padx=(0, 5))
        
        self.category_combo = ttk.Combobox(category_frame, values=self.categories, state="readonly")
        self.category_combo.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.category_combo.bind("<<ComboboxSelected>>", self._on_category_selected)
        
        if self.categories:
            self.category_combo.current(0)
            self.current_category = self.categories[0]
        
        # Prop list
        list_frame = ttk.LabelFrame(self.frame, text="Props")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview for props
        self.prop_tree = ttk.Treeview(list_frame, columns=("name", "description"), show="headings")
        self.prop_tree.heading("name", text="Prop Name")
        self.prop_tree.heading("description", text="Description")
        self.prop_tree.column("name", width=200)
        self.prop_tree.column("description", width=200)
        self.prop_tree.pack(fill=tk.BOTH, expand=True)
        
        # Configure scrollbar
        scrollbar.config(command=self.prop_tree.yview)
        self.prop_tree.config(yscrollcommand=scrollbar.set)
        
        # Bind selection event
        self.prop_tree.bind("<<TreeviewSelect>>", self._on_prop_selected)
        
        # Buttons
        button_frame = ttk.Frame(self.frame)
        button_frame.pack(fill=tk.X, padx=5, pady=5)
        
        select_button = ttk.Button(button_frame, text="Select", command=self._on_select_button)
        select_button.pack(side=tk.RIGHT, padx=5)
        
        cancel_button = ttk.Button(button_frame, text="Cancel", command=self._on_cancel_button)
        cancel_button.pack(side=tk.RIGHT, padx=5)
        
        # Populate the list with the first category
        self._populate_prop_list()

    def _populate_prop_list(self, search_term: str = ""):
        """Populate the prop list with items from the current category.

        Args:
            search_term: Optional search term to filter props
        """
        # Clear the current list
        for item in self.prop_tree.get_children():
            self.prop_tree.delete(item)
        
        if not self.current_category:
            return
        
        # Get props for the current category
        props = self.prop_data.get(self.current_category, [])
        
        # Filter by search term if provided
        if search_term:
            search_term = search_term.lower()
            props = [p for p in props if search_term in p["name"].lower() or 
                     search_term in p["description"].lower()]
        
        # Add props to the treeview
        for prop in props:
            self.prop_tree.insert("", tk.END, values=(prop["name"], prop["description"]))

    def _on_category_selected(self, event):
        """Handle category selection event."""
        self.current_category = self.category_combo.get()
        self._populate_prop_list(self.search_var.get())

    def _on_search_changed(self, *args):
        """Handle search text changes."""
        self._populate_prop_list(self.search_var.get())

    def _on_prop_selected(self, event):
        """Handle prop selection in the treeview."""
        # This just highlights the item, actual selection happens with the Select button
        pass

    def _on_select_button(self):
        """Handle the Select button click."""
        selected_items = self.prop_tree.selection()
        if not selected_items:
            return
        
        # Get the prop name from the selected item
        item_values = self.prop_tree.item(selected_items[0], "values")
        if item_values and len(item_values) > 0:
            prop_name = item_values[0]
            self.on_select_callback(prop_name)
            self.parent.destroy()  # Close the browser window

    def _on_cancel_button(self):
        """Handle the Cancel button click."""
        self.parent.destroy()  # Close the browser window


def show_prop_browser(parent, on_select_callback: Callable[[str], None]):
    """Show the prop browser in a new window.

    Args:
        parent: The parent tkinter widget
        on_select_callback: Callback function when a prop is selected
    """
    browser_window = tk.Toplevel(parent)
    browser_window.title("GTA V Prop Browser")
    browser_window.geometry("500x600")
    browser_window.minsize(400, 500)
    browser_window.grab_set()  # Make the window modal
    
    PropBrowser(browser_window, on_select_callback)
    
    # Wait for the window to be closed
    parent.wait_window(browser_window)


if __name__ == "__main__":
    # Test the prop browser
    root = tk.Tk()
    root.title("Prop Browser Test")
    root.geometry("200x100")
    
    def on_prop_selected(prop_name):
        print(f"Selected prop: {prop_name}")
    
    button = ttk.Button(root, text="Open Prop Browser", 
                       command=lambda: show_prop_browser(root, on_prop_selected))
    button.pack(padx=20, pady=20)
    
    root.mainloop()