#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 23:30:43 2026

@author: teschke
"""

import tkinter as tk
from tkinter import ttk, filedialog
from leo_vokabeln_pdf2tsv import maincall
import tkinter.font as tkfont

import platform


    
class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("My Application")
        self.root.geometry("600x400")

        # NEW: Store selected filename
        self.filename = None

        if platform.system() == "Windows":
            font_family = "Segoe UI"
        else:
            font_family = "Ubuntu"
        
        for font_name in ("TkDefaultFont", "TkTextFont", "TkMenuFont"):
            tkfont.nametofont(font_name).configure(
                family=font_family,
                size=10
            )
    


        # Main frame
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill="both", expand=True)

        # Text area . You can make the text area 
        # read-only by setting its state to "disabled"
        self.text_area = tk.Text(
            main_frame,
            wrap="word",
            state="disabled",
            font=(font_family, 11),
            height=8
        )
        
        
        
        
        self.text_area.pack(fill="both", expand=True)


        my_text = """Welcome!
Convert a odf-file form LEO’s Chinese-German vocabulary 
trainer to a tab-seperated csv-file (aka tsv-file). '

Please select a pdf-file and then start processing."""
       
        # Because the widget is disabled, temporarily enable it:
        self.text_area.config(state="normal")
        self.text_area.insert("1.0", my_text)
        self.text_area.config(state="disabled")



        # NEW: Frame for file selection and processing buttons
        file_button_frame = ttk.Frame(main_frame)
        file_button_frame.pack(pady=10)

        # Add file button
        file_button = ttk.Button(
            file_button_frame,                 # CHANGED
            text="Add file",
            command=self.select_file
        )
        file_button.pack(side="left", padx=5)  # CHANGED

        # NEW: Process file button
        process_button = ttk.Button(
            file_button_frame,
            text="Process file",
            command=self.process_selected_file
        )
        process_button.pack(side="left", padx=5)

        # Close button
        close_button = ttk.Button(
            file_button_frame,
            text="Close",
            command=self.root.destroy
        )
        close_button.pack(side="left", padx=5)


    def select_file(self):
        filename = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[
                ("PDF files", "*.pdf *.PDF"),
                ("All files", "*.*")
            ]
        )

        # If the user cancels the dialog, do nothing
        if filename:
            # NEW: Store selected filename
            self.filename = filename

            # CHANGED: Display selected filename
       #     self.text_area.insert("end", f"\n\nSelected file:\n{self.filename}")
            self.display_text(f"\n\nSelected file:\n{self.filename}")


    # NEW: Separate function to handle processing-button click
    def process_selected_file(self):
        if self.filename is None:
            #self.text_area.insert("end", "\n\nPlease select a file first." )
            self.display_text("\n\nPlease select a file first." )
            return

        self.process_file(self.filename)

    def process_file(self, filename):
        try:
            # Your actual processing function
            processed_file = maincall(filename) # my_processing_function(filename)
            
            # Display success message including returned filename
            #self.text_area.insert("end", f"\n\nProcessing successful:\n{result}")
            self.display_text(f"\n\nProcessing successful:\n"
                              f"Output file: {processed_file}")
                
                
        except Exception as e:
            #self.text_area.insert("end", f"\n\nERROR during processing:\n{e}")
            self.display_text(f"\n\nERROR during processing:\n{e}")
    
        # Keep the latest feedback visible
        self.text_area.see("end")

    def display_text(self, text):
        self.text_area.config(state="normal")
        self.text_area.insert("end", text)
        self.text_area.see("end")
        self.text_area.config(state="disabled")



    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root)
    app.run()