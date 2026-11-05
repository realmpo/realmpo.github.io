"""
ForestCPU 100A2
"""

import tkinter as tk
import os
import random


target_fps = 60
terminal_typed = [["/", ""]]
terminal_text = None
terminal_dir = "/"
g = None

osID = ""
osName = ""
mode = None

def getPath():
    return os.path.join(os.path.abspath(os.sep), "forest", "osdisk", osID)

def writeDisk(path, content):
    with open(os.path.join(getPath(), path), "w") as d:
        d.write(content)
def readDisk(path):
    with open(os.path.join(getPath(), path), "r") as d:
        r = d.read()
    return r

def createDefaultFolders():
    """
        Creates essential folders for Forest OSes
    """
    os.makedirs(os.path.join(getPath(), "main", "forest_system0"), exist_ok=True)
    os.makedirs(os.path.join(getPath(), "main", "users", "Guest"), exist_ok=True)
    writeDisk("main/forest_system0/config.fcd", f"""forest_config[[
    $ DO NOT EDIT THESE, IT MIGHT BREAK YOUR OS
    cpu:100A2
    startup:graphics
    boot_key:{random.randint(0, 2**31)}
]]""")

    os.makedirs(os.path.join(getPath(), "reserved1"), exist_ok=True)
    os.makedirs(os.path.join(getPath(), "reserved2"), exist_ok=True)

def listenForKey(event):
    global mode
    global terminal_typed
    global terminal_dir
    key = event.keysym
    if len(key) == 1:
        if mode == "terminal":
            terminal_typed[-1][1] = terminal_typed[-1][1] + key
    if key in ("Return", "KP_Enter"):
        if mode == "terminal":
            terminal_typed.append([terminal_dir, ""])
    if key == "BackSpace":
        if mode == "terminal":
            if terminal_typed and len(terminal_typed[-1][1]) > 0:
                terminal_typed[-1][1] = terminal_typed[-1][1][:-1]
    if key == "space":
        terminal_typed[-1][1] = terminal_typed[-1][1] + " "


def tick(root):
    global mode
    global terminal_text
    global terminal_typed
    global target_fps

    if mode == "terminal":
        if not terminal_text:
            f = "/ >"
            terminal_text = tk.Label(root, text=f"ForestBIOS 1.0.0\nForestCPU 100A2\n\n{f}", fg="white", bg="black", justify="left", font=("Lucida Console", 24))
            terminal_text.pack(side="left", anchor="n", padx=20, pady=20)
        else:
            f = ""
            for i in terminal_typed:
                f += f"+{i[0]} > {i[1]}\n"

            terminal_text.configure(text=f"ForestBIOS 1.0.0\nForestCPU 100A2\n\n{f}")

    root.after(round(1000/target_fps), lambda: tick(root))

def executeTerminalCommand(command=str):
    global mode
    global g

    com = command.split(" ")

    if com[0] == "state":
        if com[1] == "graphics":
            mode = "graphics"
    if com[0] == "exit":
        g.destroy()

def showGUITerminal():
    global mode
    global osName
    g = tk.Tk()
    g.title(f"{osName}: Running in {mode}")
    g.attributes("-fullscreen", True)
    g.configure(bg='black')
    mode = "terminal"
    
    g.bind("<KeyRelease>", listenForKey)

    tick(g)
    g.mainloop()

if __name__ == "__main__":
    print(getPath())