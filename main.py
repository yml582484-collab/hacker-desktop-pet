"""
HackPet - 超级极客黑客风像素桌宠 (透明背景版)
A cyberpunk pixel-art desktop pet with hacker aesthetics - transparent background
"""
import tkinter as tk
from tkinter import Menu, font as tkfont
import random
import math
import time
import os
import socket
import ctypes
import ctypes.wintypes
from tkinterdnd2 import TkinterDnD, DND_FILES
from send2trash import send2trash
import psutil


# ─── 像素角色数据 ───────────────────────────────────────────────
# 0=透明, 1=主色, 2=高亮, 3=暗色, 4=眼睛, 5=发光红

CHAR_IDLE_1 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

CHAR_IDLE_2 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

CHAR_BLINK = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,4,4,4,4,4,4,4,4,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

CHAR_TYPE_1 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,1,1,1,1,0,0,1,1,0,0,1,1,1,1,1,0],
    [0,1,1,1,1,0,0,1,1,0,0,1,1,1,1,1,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

CHAR_TYPE_2 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,1,1,1,1,0,0,1,1,0,0,1,1,1,1,1,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

CHAR_WALK_1 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,0,0,1,1,0,0,0,1,1,1,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,1,1,1,0,0],
    [0,0,0,0,1,1,0,0,0,0,0,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,0,0,0,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
]

CHAR_WALK_2 = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,4,4,1,1,1,1,1,1,4,4,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,1,1,0,0,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0],
]

# 被戳惊吓帧 - 眼睛变大
CHAR_POKED = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]

# ─── Claude 螃蟹像素帧 (Clawd) ──────────────────────────────────
# 6=陶土橘身体, 7=浅橘描边, 9=纯黑眼睛
# 横宽17x高11，严格左右对称
# 描边外侧有黑色轮廓(用0=透明=黑)，内部7是浅橘描边，6是主体填充
CLAUDE_IDLE = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,4,6,6,6,6,6,4,6,6,0,0],
    [6,6,6,6,4,6,6,6,6,6,4,6,6,6,6],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,8,8,8,8,8,8,8,8,8,0,0,0],
]

CLAUDE_BLINK = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,8,8,8,8,8,8,8,8,8,0,0,0],
]

CLAUDE_WAVE = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,6,6],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,4,6,6,6,6,6,4,6,6,0,0],
    [6,6,6,6,4,6,6,6,6,6,4,6,6,0,0],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,6,6,6,6,6,6,6,6,6,6,6,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,6,0,6,0,0,0,6,0,6,0,0,0],
    [0,0,0,8,8,8,8,8,8,8,8,8,0,0,0],
]

# 打架时 HackPet 出拳帧
CHAR_FIGHT = [
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,5,5,1,1,1,1,1,1,5,5,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
    [1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1],
    [0,1,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,1,1,1,0,0,0,0,0,0,1,1,1,1,0,0],
    [0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
]


# ─── 颜色方案 ───────────────────────────────────────────────────
BG_TRANS = '#000000'  # 透明色
COLORS = {
    0: None,                    # 透明
    1: '#0aff0a',              # 主色 - 霓虹绿
    2: '#00ff41',              # 高亮绿
    3: '#003300',              # 暗绿
    4: '#010101',              # 眼睛 - 近黑
    5: '#ff0040',              # 发光 - 赛红
    6: '#DE886D',              # Claude 螃蟹橘
    7: '#e8a070',              # Claude 浅橘描边
    8: '#000000',              # 地面阴影
    9: '#000000',              # Claude 纯黑眼睛
}

# 黑客语录
HACKER_QUOTES = [
    "I'm in. (⌐■_■)",
    "Access granted. [√]",
    "Bypassing firewall... {|||}",
    "sudo rm -rf /system32 >_<",
    "0x7FFF 看起来不太对... °_°",
    "ping 127.0.0.1 -t ──→",
    "while(true) { hack(); } ╮(╯▽╰)╭",
    "git push --force (╯°□°)╯︵ ┻━┻",
    "Segmentation fault (×_×;)",
    "404: Brain not found ¯\\_(ツ)_/¯",
    "ssh root@universe ─=≡Σ((( つ◕౪◕)つ",
    ":wq! 保存并退出人生 ╮(─▽─)╭",
    "npm install 世界和平 (◕‿◕)",
    "rm -rf ./烦恼 (ノ>ω<)ノ",
    "cat /dev/urandom > 人生 ┐(─__─)┌",
    "export MOOD=hacker (⌐■_■)",
    "chmod 777 /世界 ╰(°▽°)╯",
    "echo 'Hello, Matrix!' (≧▽≦)",
    "pip install 超能力 (✧ω✧)",
    "kill -9 疲劳 (╬ Ò﹏Ó)",
    "正在入侵你的屏幕... ◉_◉",
    "系统已被我控制 >:D",
    "别关我! 我在干活! (ง •̀_•́)ง",
    "01001000 01100001 (⊙_⊙)",
    "检测到未加密流量... ◉‿◉",
    "正在部署rootkit... ( ͡° ͜ʖ ͡°)",
    "已获取管理员权限 (⌐■_■)",
    "今天也要元气满满地写Bug! (ง •̀_•́)ง",
    "代码写得好，下班回得早 ╮(╯▽╰)╭",
    "这个Bug不是我的，是特性 ┐(─▽─)┌",
    "你看到的不是Bug，是彩蛋 (◕‿◕)",
    "我虽然是个桌宠，但我有梦想 (✧ω✧)",
    "让我帮你看看代码有没有问题... ◉_◉",
    "这个需求我做不了，但我可以假装做 ╮(─▽─)╭",
    "404: 灵感未找到 ¯\\_(ツ)_/¯",
    "CPU: 100% 思考中... (⊙_⊙)",
    "内存不足，需要咖啡补充 (×_×;)",
    "你是最棒的开发者! (≧▽≦)",
]

# 被戳时的反应
POKE_REACTIONS = [
    ">> 检测到交互事件",
    ">> touch event received",
    ">> signal: SIGTOUCH",
    ">> 交互协议已响应",
    ">> 0x01 接触信号",
    ">> ACK: 触碰确认",
    ">> event: poke, status: ok",
    ">> 传感器触发",
    ">> 输入已接收",
    ">> 连接中...",
    ">> 0xTOUCH 已记录",
    ">> interrupt: contact",
]

# 打架语录
CLAUDE_QUOTES = [
    "SYN",
    "ACK",
    "200 OK",
    "0x00 0x01 0xFF",
    "PING 127.0.0.1",
    "READY",
    "HELO",
    "FIN",
    "0xDEAD 0xBEEF",
    "ACCEPT",
    "LISTEN :8080",
    "0x7FFF",
]

# 互动时宠物说的机器语言
PET_PROTOCOL_QUOTES = [
    "SYN-ACK",
    "ESTABLISHED",
    "0x01 0x02 0x03",
    "PONG",
    "200 OK",
    "CONNECT",
    "0xCAFE 0xBABE",
    "RECV 1024",
    "HANDSHAKE",
    "0xFF 0xFE 0xFD",
]


class HackPet:
    """黑客桌宠主类 - 透明背景 + 代码雨 + 交互"""

    PIXEL_SIZE = 3
    PET_W = 17 * PIXEL_SIZE
    PET_H = 22 * PIXEL_SIZE
    # 窗口足够大 - 代码雨 + 角色 + 气泡
    WIN_W = 280
    WIN_H = 380

    STATE_IDLE = 'idle'
    STATE_BLINK = 'blink'
    STATE_TYPE = 'type'
    STATE_WALK = 'walk'
    STATE_GLITCH = 'glitch'
    STATE_POKED = 'poked'
    STATE_TELEPORT_OUT = 'teleport_out'
    STATE_TELEPORT_IN = 'teleport_in'
    STATE_FIGHT = 'fight'
    STATE_SPIN = 'spin'
    STATE_JUMP = 'jump'
    STATE_ABDUCTION = 'abduction'
    STATE_THINK = 'think'
    STATE_SLEEP = 'sleep'
    STATE_BOUNCE = 'bounce'  # 边界弹跳

    RAIN_COLS = 10
    RAIN_FONT_SIZE = 9

    def __init__(self):
        self.root = TkinterDnD.Tk()
        self.root.title('HackPet')
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)

        # 透明背景
        self.root.configure(bg=BG_TRANS)
        try:
            self.root.attributes('-transparentcolor', BG_TRANS)
        except:
            pass

        # 窗口位置
        self.win_x = 100
        self.win_y = 100
        self.root.geometry(f'{self.WIN_W}x{self.WIN_H}+{self.win_x}+{self.win_y}')

        # 状态
        self.state = self.STATE_IDLE
        self.frame_index = 0
        self.state_timer = 0
        self.bubble_text = ""
        self.bubble_timer = 0
        self.dragging = False
        self.drag_start_x = None
        self.drag_start_y = None
        self.drag_win_x = 0
        self.drag_win_y = 0
        self.walk_dx = 0
        self.walk_target = 0
        self.show_glow = True
        self.show_scanline = True
        self.show_rain = True
        self.always_on_top = True

        # 鼠标追踪
        self.mouse_x = 0
        self.mouse_y = 0
        self.eye_offset_x = 0
        self.eye_offset_y = 0

        # 瞬移
        self.teleport_scale = 1.0
        self.teleport_target_x = 0
        self.teleport_target_y = 0
        self.blackhole_radius = 0

        # 点击反应冷却
        self.poke_cooldown = 0

        # 打架状态
        self.fight_timer = 0
        self.fight_round = 0
        self.fight_side = 'left'  # HackPet在左，Claude在右
        self.claude_offset = 0  # Claude被击退偏移

        # UFO绑架状态
        self.abduct_timer = 0
        self.abduct_phase = 0  # 0=下降 1=吸 2=飞走
        self.abduct_scale = 1.0
        self.abduct_ufo_y = 0  # UFO当前Y偏移
        self.abduct_ufo_x = 0  # UFO横向漂移

        # 碰到边界弹跳状态
        self.bounce_from_walk = False
        self.bounce_dx = 0
        self.bounce_dy = 0
        self.claude_dissolving = False
        self.claude_dissolve_timer = 0
        # Claude出场状态
        self.claude_appearing = False
        self.claude_appear_timer = 0

        # 跳跃/旋转
        self.jump_offset = 0

        # 缓存字体，避免每帧重建
        self.bubble_font = tkfont.Font(family='Consolas', size=10)

        # 气泡说话者：'pet' 或 'claude'
        self.bubble_speaker = 'pet'

        # 断网检测
        self.net_ok = True
        self.net_check_timer = 0
        self.offline_grey = False

        # 吸收动画（文件拖入回收站）
        self.absorbing = False
        self.absorb_timer = 0
        self.absorb_files = []
        self.absorb_particles = []

        # 代码雨 - 随机位置，横竖混合，围绕桌宠
        self.rain_words = [
            "MOV", "PUSH", "POP", "XOR", "ADD", "SUB", "JMP", "CALL",
            "RET", "NOP", "SHL", "INT", "SYSCALL", "CMP", "LEA", "OR",
            "AND", "MUL", "DIV", "TEST", "EAX", "EBX", "ECX", "EDX",
            "ESP", "EBP", "0x01", "0xFF", "0x80", "0xDEAD", "0xBEEF",
            "0xCAFE", "0x4141", "0x90", "SYN", "ACK", "FIN", "RST",
        ]
        # 半径 = 1.5倍身体长度，最高 = 角色顶部 - 0.5身体
        self.rain_radius = int(self.PET_H * 1.5)  # 99
        self.rain_y_min = -int(self.PET_H * 0.5)  # 角色顶部上方33px
        self.rain_cells = []
        cx_init = self.WIN_W // 2
        cy_init = self.WIN_H // 2 + 40
        # 计算代码雨的y范围：角色顶部-0.5身体 到 角色底部+半径
        rain_y_top = cy_init - self.PET_H // 2 + self.rain_y_min
        rain_y_bot = cy_init + self.rain_radius * 0.6
        # 5条横向，4条竖向，横向y均匀分布避免重叠
        h_y_positions = [rain_y_top + (rain_y_bot - rain_y_top) * (i + 0.5) / 5 for i in range(5)]
        random.shuffle(h_y_positions)
        for i in range(9):
            layer = random.choice(['near', 'mid', 'far'])
            if layer == 'near':
                speed = random.uniform(1.2, 2.0)
                font_size = 9
            elif layer == 'mid':
                speed = random.uniform(0.6, 1.2)
                font_size = 8
            else:
                speed = random.uniform(0.3, 0.6)
                font_size = 7
            if i < 5:
                # 横向：y均匀分布，x随机
                dir_type = 'h'
                px = random.randint(-100, cx_init + self.rain_radius)
                py = h_y_positions[i]
            else:
                # 竖向：x随机，y随机
                dir_type = 'v'
                px = cx_init + random.randint(-self.rain_radius, self.rain_radius)
                py = random.randint(int(rain_y_top), int(rain_y_bot))
            self.rain_cells.append({
                'x': px,
                'y': py,
                'dir': dir_type,
                'speed': speed,
                'font_size': font_size,
                'layer': layer,
                'text': '  '.join(random.sample(self.rain_words, random.randint(2, 3))),
                'tick': random.randint(0, 200),
                'chars': list(random.choice(self.rain_words)),
            })

        # 画布
        self.canvas = tk.Canvas(
            self.root,
            width=self.WIN_W,
            height=self.WIN_H,
            bg=BG_TRANS,
            highlightthickness=0,
            bd=0
        )
        self.canvas.pack(fill='both', expand=True)

        # 动画帧映射
        self.anim_frames = {
            self.STATE_IDLE: [CHAR_IDLE_1, CHAR_IDLE_2],
            self.STATE_BLINK: [CHAR_BLINK],
            self.STATE_TYPE: [CHAR_TYPE_1, CHAR_TYPE_2],
            self.STATE_WALK: [CHAR_WALK_1, CHAR_WALK_2],
            self.STATE_GLITCH: [CHAR_IDLE_1],
            self.STATE_POKED: [CHAR_POKED],
            self.STATE_TELEPORT_OUT: [CHAR_IDLE_1],
            self.STATE_TELEPORT_IN: [CHAR_IDLE_1],
            self.STATE_FIGHT: [CHAR_IDLE_1],
            self.STATE_SPIN: [CHAR_IDLE_1],
            self.STATE_JUMP: [CHAR_IDLE_1],
        }

        # 绑定事件
        self.canvas.bind('<Button-1>', self.on_click)
        self.canvas.bind('<B1-Motion>', self.on_drag)
        self.canvas.bind('<ButtonRelease-1>', self.on_release)
        self.canvas.bind('<Button-3>', self.on_right_click)
        self.canvas.bind('<Double-Button-1>', self.on_double_click)
        self.root.bind('<Motion>', self.on_mouse_move)

        # 文件拖放支持
        self.root.drop_target_register(DND_FILES)
        self.root.dnd_bind('<<Drop>>', self.on_file_drop)
        self.root.dnd_bind('<<DragEnter>>', self.on_drag_enter)
        self.root.dnd_bind('<<DragLeave>>', self.on_drag_leave)
        self.drag_hover = False

        # 右键菜单
        self.menu = Menu(self.root, tearoff=0, bg='#010101', fg='#0aff0a',
                        activebackground='#0aff0a', activeforeground='#010101',
                        font=('Microsoft YaHei', 9))
        self.menu.add_command(label='和Claude互动', command=self.action_fight)
        self.menu.add_command(label='UFO绑架', command=self.action_abduction)
        self.menu.add_separator()
        self.menu.add_command(label='发光效果', command=self.toggle_glow)
        self.menu.add_command(label='代码雨', command=self.toggle_rain)
        self.menu.add_separator()
        self.menu.add_command(label='打开计算器', command=self.open_calculator)
        self.menu.add_command(label='打开命令行', command=self.open_cmd)
        self.menu.add_separator()
        self.menu.add_command(label='退出', command=self.quit)

        # 启动
        self.animate()
        self.state_machine()
        self.auto_speak()
        self.show_bubble(">> HackPet v0.9.0 已加载")

    # ─── 事件处理 ─────────────────────────────────────────────
    def on_click(self, event):
        self.drag_start_x = event.x_root
        self.drag_start_y = event.y_root
        self.drag_win_x = self.root.winfo_x()
        self.drag_win_y = self.root.winfo_y()
        self.dragging = False

        # 检测是否点击了角色区域
        cx = self.WIN_W // 2
        cy = self.WIN_H // 2 + 40
        char_x = cx - self.PET_W // 2
        char_y = cy - self.PET_H // 2

        if (char_x <= event.x <= char_x + self.PET_W and
            char_y <= event.y <= char_y + self.PET_H):
            if self.poke_cooldown <= 0:
                self.on_poke()

    def on_drag(self, event):
        if self.drag_start_x is None:
            return
        dx = abs(event.x_root - self.drag_start_x)
        dy = abs(event.y_root - self.drag_start_y)
        if dx > 5 or dy > 5:
            self.dragging = True
        if self.dragging:
            new_x = self.drag_win_x + event.x_root - self.drag_start_x
            new_y = self.drag_win_y + event.y_root - self.drag_start_y
            screen_w = self.root.winfo_screenwidth()
            screen_h = self.root.winfo_screenheight()
            # 检测碰到哪个边界
            self.bounce_dx = 0
            self.bounce_dy = 0
            if new_x <= 0:
                self.bounce_dx = 3  # 碰左边界，往右弹
            elif new_x >= screen_w - self.WIN_W:
                self.bounce_dx = -3  # 碰右边界，往左弹
            if new_y <= 0:
                self.bounce_dy = 3  # 碰上边界，往下弹
            elif new_y >= screen_h - self.WIN_H:
                self.bounce_dy = -3  # 碰下边界，往上弹
            at_edge = self.bounce_dx != 0 or self.bounce_dy != 0
            self.win_x = new_x
            self.win_y = new_y
            self.root.geometry(f'+{new_x}+{new_y}')
            if at_edge and not hasattr(self, '_edge_bubble_cd'):
                self._edge_bubble_cd = True
                self.show_bubble(">> 弹! (◉_◉)")
                self.root.after(3000, self._clear_edge_cd)

    def on_release(self, event):
        self.drag_start_x = None
        self.drag_start_y = None
        if self.dragging:
            self.dragging = False
            # 如果碰到边界，往反方向弹跳
            if self.bounce_dx != 0 or self.bounce_dy != 0:
                self.state = self.STATE_BOUNCE
                self.state_timer = 0
            else:
                self.state = self.STATE_JUMP
                self.jump_offset = 0
                self.state_timer = 0
                self.bounce_from_walk = False

    def _clear_edge_cd(self):
        if hasattr(self, '_edge_bubble_cd'):
            del self._edge_bubble_cd

    def on_right_click(self, event):
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu.grab_release()

    def on_double_click(self, event):
        self.action_teleport()

    def on_mouse_move(self, event):
        self.mouse_x = event.x_root
        self.mouse_y = event.y_root

    def on_poke(self):
        """被戳了"""
        self.poke_cooldown = 15
        self.state = self.STATE_POKED
        self.state_timer = 0
        self.show_bubble(random.choice(POKE_REACTIONS))

    # ─── 文件拖放（回收站） ─────────────────────────────────────
    def on_drag_enter(self, event):
        """文件拖入窗口"""
        self.drag_hover = True

    def on_drag_leave(self, event):
        """文件拖出窗口"""
        self.drag_hover = False

    def on_file_drop(self, event):
        """文件放到桌宠身上 - 吸收并移到回收站"""
        self.drag_hover = False
        import re
        raw = event.data

        # Step 1: 提取花括号内的路径
        paths = re.findall(r'\{([^}]+)\}', raw)
        if not paths:
            paths = raw.split()

        # Step 2: 清理路径 - 转成 Windows 反斜杠格式
        clean_files = []
        for raw_fp in paths:
            fp = raw_fp.strip()
            # 截掉盘符前的乱码
            m = re.search(r'[A-Za-z]:[\\/]', fp)
            if m:
                fp = fp[m.start():]
            # 转成 Windows 原生路径格式（send2trash 需要）
            fp = os.path.normpath(fp)
            if fp and os.path.exists(fp):
                clean_files.append(fp)

        if not clean_files:
            self.show_bubble(">> 没有检测到有效文件")
            return

        # 启动吸收动画
        self.absorbing = True
        self.absorb_timer = 0
        self.absorb_files = clean_files
        self.absorb_particles = []

        for fp in clean_files:
            name = os.path.basename(fp)
            for ci in range(3):
                self.absorb_particles.append({
                    'text': name[:8] if ci == 0 else random.choice('01!@#$%^&*<>{}[]|/\\~'),
                    'x': random.randint(40, self.WIN_W - 40),
                    'y': random.randint(30, self.WIN_H - 30),
                    'vx': 0, 'vy': 0,
                    'color': '#0aff0a' if ci == 0 else '#44ff44' if ci == 1 else '#ffffff',
                    'size': 10 if ci == 0 else 8,
                })

        self.show_bubble(f">> 吸收中: {os.path.basename(clean_files[0])}...")

    def draw_absorb_effect(self, cx, cy):
        """绘制吸收动画 - 文件名碎片飞向中心 + 旋转漩涡 + 闪光爆裂"""
        if not self.absorbing:
            return
        self.absorb_timer += 1
        total_frames = 40
        progress = self.absorb_timer / total_frames

        # 目标点：角色中心
        target_x = cx
        target_y = cy
        t = time.time()

        # === 1. 旋转漩涡 - 从外向内加速旋转的粒子环 ===
        for i in range(8):
            base_angle = t * 5 + i * (math.pi * 2 / 8)
            r = max(2, 25 * (1 - progress) + 3)
            speed_mult = 1 + progress * 3
            angle = base_angle * speed_mult
            sx = cx + math.cos(angle) * r
            sy = cy + math.sin(angle) * r
            c = '#0aff0a' if i % 2 == 0 else '#44ff44'
            self.canvas.create_oval(
                sx - 2, sy - 2, sx + 2, sy + 2,
                fill=c, outline=''
            )

        # === 2. 文件名碎片飞向中心 ===
        all_done = True
        for p in self.absorb_particles:
            dx = target_x - p['x']
            dy = target_y - p['y']
            dist = math.sqrt(dx * dx + dy * dy) + 0.1

            if dist > 5:
                all_done = False
                # 加速吸入：越近越快
                speed = 4 + progress * 8
                p['x'] += dx / dist * speed
                p['y'] += dy / dist * speed

                # 绘制碎片 + 拖尾
                self.canvas.create_text(
                    p['x'], p['y'], text=p['text'],
                    fill=p['color'], font=('Consolas', p['size']),
                    anchor='center'
                )
                # 拖尾小点
                tail_x = p['x'] - dx / dist * 6
                tail_y = p['y'] - dy / dist * 6
                self.canvas.create_oval(
                    tail_x - 1, tail_y - 1, tail_x + 1, tail_y + 1,
                    fill='#0aff0a', outline=''
                )

        # === 3. 中心闪光 - 吸收过程中的脉冲光 ===
        if progress > 0.3:
            pulse = math.sin(t * 8) * 0.5 + 0.5
            r = 3 + pulse * 4
            self.canvas.create_oval(
                cx - r, cy - r, cx + r, cy + r,
                fill='', outline='#ffffff', width=1
            )

        # === 4. 吸收完成 - 闪光爆裂 ===
        if all_done or self.absorb_timer >= total_frames:
            # 爆裂闪光
            for i in range(6):
                angle = i * (math.pi * 2 / 6)
                r = 15
                bx = cx + math.cos(angle) * r
                by = cy + math.sin(angle) * r
                self.canvas.create_oval(
                    bx - 2, by - 2, bx + 2, by + 2,
                    fill='#ffffff', outline=''
                )
            self.absorbing = False
            # 执行移到回收站
            deleted = []
            for fp in self.absorb_files:
                try:
                    send2trash(fp)
                    deleted.append(os.path.basename(fp))
                except Exception as e:
                    self.show_bubble(f">> 错误: {os.path.basename(fp)} - {e}")
            if deleted:
                self.show_bubble(f">> 已回收: {', '.join(deleted[:3])}")

    def get_mouse_screen_pos(self):
        """获取鼠标屏幕绝对坐标"""
        point = ctypes.wintypes.POINT()
        ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
        return point.x, point.y

    def action_hack(self):
        self.state = self.STATE_TYPE
        self.state_timer = 0
        self.show_bubble(random.choice(HACKER_QUOTES))

    def action_speak(self):
        self.show_bubble(random.choice(HACKER_QUOTES))

    def action_walk(self):
        self.state = self.STATE_WALK
        self.state_timer = 0
        self.walk_dx = random.choice([-2, 2])
        self.walk_target = random.randint(40, 100)
        self.show_bubble("出去走走...")

    def action_fight(self):
        """和Claude互动"""
        self.state = self.STATE_FIGHT
        self.state_timer = 0
        self.fight_timer = 0
        self.fight_round = 0
        self.claude_offset = 0
        self.claude_appearing = True
        self.claude_appear_timer = 0
        self.show_bubble(">> SYN", speaker='pet')

    def action_abduction(self):
        """UFO绑架 - 飞碟把宠物和Claude一起吸走"""
        self.state = self.STATE_ABDUCTION
        self.state_timer = 0
        self.abduct_timer = 0
        self.abduct_phase = 0
        self.abduct_scale = 1.0
        self.abduct_ufo_y = -63  # 从背景UFO位置开始
        self.abduct_ufo_x = 0
        self.show_bubble(">> INCOMING!", speaker='pet')

    def action_teleport(self):
        """黑洞瞬移"""
        self.state = self.STATE_TELEPORT_OUT
        self.state_timer = 0
        self.teleport_scale = 1.0
        self.blackhole_radius = 0
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        self.teleport_target_x = random.randint(50, screen_w - self.WIN_W - 50)
        self.teleport_target_y = random.randint(50, screen_h - self.WIN_H - 50)
        self.show_bubble(">> 黑洞跃迁启动...")

    def toggle_glow(self):
        self.show_glow = not self.show_glow
        self.show_bubble(f"发光效果: {'开启' if self.show_glow else '关闭'}")

    def toggle_scanline(self):
        self.show_scanline = not self.show_scanline
        self.show_bubble(f"扫描线: {'开启' if self.show_scanline else '关闭'}")

    def toggle_rain(self):
        self.show_rain = not self.show_rain
        self.show_bubble(f"代码雨: {'开启' if self.show_rain else '关闭'}")

    def toggle_topmost(self):
        self.always_on_top = not self.always_on_top
        self.root.attributes('-topmost', self.always_on_top)
        self.show_bubble(f"窗口: {'置顶' if self.always_on_top else '取消置顶'}")

    def show_sys_info(self):
        """显示CPU/内存占用率"""
        cpu = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        # 警告色：超80%变红
        cpu_color = '正常'
        mem_color = '正常'
        if cpu > 80:
            cpu_color = '高负载!'
        if mem.percent > 80:
            mem_color = '高负载!'
        self.show_bubble(
            f"CPU: {cpu:.0f}% {cpu_color}\n"
            f"内存: {mem.percent:.0f}% {mem_color}\n"
            f"已用: {mem.used // 1024 // 1024}MB"
        )

    def check_network(self):
        """检测网络连接状态"""
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=2)
            return True
        except OSError:
            return False

    def open_notepad(self):
        try:
            os.system('start notepad')
            self.show_bubble("已打开记事本")
        except:
            self.show_bubble("打开失败")

    def open_calculator(self):
        try:
            os.system('start calc')
            self.show_bubble("已打开计算器")
        except:
            self.show_bubble("打开失败")

    def open_cmd(self):
        try:
            os.system('start cmd')
            self.show_bubble("已打开命令行")
        except:
            self.show_bubble("打开失败")

    def show_bubble(self, text, speaker='pet'):
        self.bubble_text = text
        self.bubble_timer = 120
        self.bubble_speaker = speaker

    def quit(self):
        self.root.destroy()

    # ─── 眼睛跟踪光标 ─────────────────────────────────────────
    def update_eye_tracking(self):
        """计算眼睛偏移，让角色看向光标"""
        cx = self.win_x + self.WIN_W // 2
        cy = self.win_y + self.WIN_H // 2 + 40
        dx = self.mouse_x - cx
        dy = self.mouse_y - cy
        dist = math.sqrt(dx * dx + dy * dy) + 0.01
        # 眼睛最多偏移1像素
        max_offset = 1.0
        if dist > 1:
            self.eye_offset_x = int(max(-max_offset, min(max_offset, dx / dist * max_offset)))
            self.eye_offset_y = int(max(-max_offset, min(max_offset, dy / dist * max_offset)))
        else:
            self.eye_offset_x = 0
            self.eye_offset_y = 0

    # ─── 状态机 ───────────────────────────────────────────────
    def state_machine(self):
        self.state_timer += 1
        if self.poke_cooldown > 0:
            self.poke_cooldown -= 1

        if self.state == self.STATE_IDLE:
            if self.state_timer > 60 and random.random() < 0.02:
                action = random.choice([
                    'blink', 'type', 'walk', 'glitch',
                    'speak', 'teleport', 'fight',
                    'spin', 'jump', 'abduction', 'think', 'sleep'
                ])
                if action == 'blink':
                    self.state = self.STATE_BLINK
                    self.state_timer = 0
                elif action == 'type':
                    self.state = self.STATE_TYPE
                    self.state_timer = 0
                elif action == 'walk':
                    self.state = self.STATE_WALK
                    self.state_timer = 0
                    self.walk_dx = random.choice([-2, 2])
                    self.walk_target = random.randint(40, 100)
                elif action == 'glitch':
                    self.state = self.STATE_GLITCH
                    self.state_timer = 0
                elif action == 'speak':
                    self.show_bubble(random.choice(HACKER_QUOTES))
                elif action == 'teleport':
                    self.action_teleport()
                elif action == 'fight':
                    self.action_fight()
                elif action == 'abduction':
                    self.action_abduction()
                elif action == 'think':
                    self.state = self.STATE_THINK
                    self.state_timer = 0
                elif action == 'sleep':
                    self.state = self.STATE_SLEEP
                    self.state_timer = 0
                elif action == 'spin':
                    self.state = self.STATE_SPIN
                    self.state_timer = 0
                    self.show_bubble(">> 旋转中...")
                elif action == 'jump':
                    self.state = self.STATE_JUMP
                    self.state_timer = 0
                    self.jump_offset = 0
                    self.show_bubble("跳!")

        elif self.state == self.STATE_BLINK:
            if self.state_timer > 8:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_TYPE:
            if self.state_timer > 50:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_WALK:
            if self.state_timer > self.walk_target:
                self.state = self.STATE_IDLE
                self.state_timer = 0
            else:
                self.win_x += self.walk_dx
                screen_w = self.root.winfo_screenwidth()
                # 碰到边界弹跳
                if self.win_x < 0:
                    self.win_x = 0
                    self.walk_dx = abs(self.walk_dx)
                    self.bounce_from_walk = True
                    self.state = self.STATE_JUMP
                    self.jump_offset = 0
                    self.state_timer = 0
                    self.show_bubble(">> 弹! (◉_◉)")
                elif self.win_x > screen_w - self.WIN_W:
                    self.win_x = screen_w - self.WIN_W
                    self.walk_dx = -abs(self.walk_dx)
                    self.bounce_from_walk = True
                    self.state = self.STATE_JUMP
                    self.jump_offset = 0
                    self.state_timer = 0
                    self.show_bubble(">> 弹! (◉_◉)")
                self.root.geometry(f'+{self.win_x}+{self.win_y}')

        elif self.state == self.STATE_GLITCH:
            if self.state_timer > 15:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_POKED:
            if self.state_timer > 20:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_FIGHT:
            self.fight_timer += 1
            # 出场动画进行中，不开始对话
            if self.claude_appearing:
                self.claude_appear_timer += 1
                if self.claude_appear_timer >= 15:
                    self.claude_appearing = False
            elif self.fight_timer % 30 == 0:
                self.fight_round += 1
                if self.fight_round % 2 == 0:
                    # Claude说话
                    self.show_bubble(random.choice(CLAUDE_QUOTES), speaker='claude')
                else:
                    # 宠物说话
                    self.show_bubble(random.choice(PET_PROTOCOL_QUOTES), speaker='pet')
            # 互动结束 → Claude全息渐隐
            if self.fight_round >= 6:
                self.show_bubble("FIN", speaker='pet')
                self.claude_dissolving = True
                self.claude_dissolve_timer = 0
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_SPIN:
            # 顺时针旋转一圈，60帧（3秒）
            # 0-15帧：正面→侧面（压缩）
            # 15-30帧：背面→侧面（翻转展开）
            # 30-45帧：侧面→正面（压缩回来）
            # 45-60帧：稳定
            if self.state_timer == 1:
                self.show_bubble(random.choice([
                    ">> 旋转中... (◉_◉)",
                    ">> spin() called",
                    ">> 360° scan",
                    ">> while(true) rotate (╯°□°)╯",
                ]))
            if self.state_timer > 60:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_BOUNCE:
            # 边界弹跳：往反方向弹跳，逐渐减速
            self.state_timer += 1
            # 减速
            decay = max(0, 1.0 - self.state_timer / 20.0)
            self.win_x += int(self.bounce_dx * decay)
            self.win_y += int(self.bounce_dy * decay)
            self.root.geometry(f'+{self.win_x}+{self.win_y}')
            if self.state_timer > 20:
                self.state = self.STATE_IDLE
                self.state_timer = 0
                self.bounce_dx = 0
                self.bounce_dy = 0

        elif self.state == self.STATE_JUMP:
            # 跳跃抛物线
            self.jump_offset = -abs(math.sin(self.state_timer * 0.3)) * 30
            if self.state_timer > 20:
                self.jump_offset = 0
                if self.bounce_from_walk:
                    # 弹跳后继续散步
                    self.bounce_from_walk = False
                    self.state = self.STATE_WALK
                    self.state_timer = 0
                    self.walk_target = random.randint(40, 100)
                else:
                    self.state = self.STATE_IDLE
                    self.state_timer = 0

        elif self.state == self.STATE_THINK:
            # 思考80帧，偶尔冒代码片段
            if self.state_timer % 30 == 10:
                self.show_bubble(random.choice(['0x00?', '...', 'null?', 'if(x)?', '???']))
            if self.state_timer > 80:
                self.state = self.STATE_IDLE
                self.state_timer = 0
                self.show_bubble(random.choice(['啊! 懂了', '不对...', '嗯...']))

        elif self.state == self.STATE_SLEEP:
            # 打瞌睡120帧
            if self.state_timer > 120:
                self.state = self.STATE_IDLE
                self.state_timer = 0

        elif self.state == self.STATE_TELEPORT_OUT:
            self.teleport_scale = max(0, self.teleport_scale - 0.08)
            self.blackhole_radius = min(30, self.blackhole_radius + 2)
            if self.teleport_scale <= 0:
                # 瞬移到新位置
                self.win_x = self.teleport_target_x
                self.win_y = self.teleport_target_y
                self.root.geometry(f'+{self.win_x}+{self.win_y}')
                self.state = self.STATE_TELEPORT_IN
                self.state_timer = 0
                self.teleport_scale = 0
                self.blackhole_radius = 30

        elif self.state == self.STATE_TELEPORT_IN:
            self.teleport_scale = min(1.0, self.teleport_scale + 0.08)
            self.blackhole_radius = max(0, self.blackhole_radius - 2)
            if self.teleport_scale >= 1.0:
                self.state = self.STATE_IDLE
                self.state_timer = 0
                self.teleport_scale = 1.0
                self.show_bubble(">> 跃迁完成!")

        elif self.state == self.STATE_ABDUCTION:
            self.abduct_timer += 1
            if self.abduct_phase == 0:
                # 阶段1：UFO从背景位置平滑上升到角色头顶上方
                self.abduct_ufo_y = max(-95, self.abduct_ufo_y - 2)
                if self.abduct_ufo_y <= -95:
                    self.abduct_phase = 1
                    self.abduct_timer = 0
            elif self.abduct_phase == 1:
                # 阶段2：缩小+上升被吸入UFO底座
                self.abduct_scale = max(0, self.abduct_scale - 0.03)
                if self.abduct_scale <= 0:
                    self.abduct_phase = 2
                    self.abduct_timer = 0
            elif self.abduct_phase == 2:
                # 阶段3：UFO飞走
                self.abduct_ufo_y -= 2.5
                self.abduct_ufo_x += random.randint(-1, 1)
                if self.abduct_ufo_y < -120 or self.abduct_timer > 50:
                    self.state = self.STATE_IDLE
                    self.state_timer = 0
                    self.abduct_scale = 1.0
                    self.abduct_ufo_y = 0
                    self.abduct_ufo_x = 0
                    self.show_bubble(">> 被绑架了!", speaker='pet')

        self.root.after(50, self.state_machine)

    def auto_speak(self):
        if self.state == self.STATE_IDLE:
            if random.random() < 0.04:
                # 20%概率报时，80%概率说语录
                if random.random() < 0.2:
                    now = time.localtime()
                    h = now.tm_hour
                    m = now.tm_min
                    time_msg = random.choice([
                        f">> {h:02d}:{m:02d} (⌐■_■)",
                        f">> 系统时间: {h:02d}:{m:02d}",
                        f">> TIME: {h:02d}:{m:02d}",
                        f">> clock={h:02d}{m:02d}",
                        f">> {h:02d}:{m:02d} 提醒你该休息了 (◕‿◕)",
                        f">> 时间戳: {h:02d}:{m:02d}",
                        f">> now() → {h:02d}:{m:02d}",
                    ])
                    self.show_bubble(time_msg)
                else:
                    self.show_bubble(random.choice(HACKER_QUOTES))
        self.root.after(15000, self.auto_speak)

    # ─── 绘制 ─────────────────────────────────────────────────
    def draw_background(self):
        """绘制背景层：代码雨 + 浮动粒子 + UFO"""
        t = time.time()
        cx = self.WIN_W // 2
        cy = self.WIN_H // 2 + 40

        # === UFO 飞碟 - 角色头顶悬浮 ===
        self.draw_ufo(cx, cy, t)

        # === 代码雨 ===
        if self.show_rain:
            self.draw_rain()

        # === 浮动数字粒子 ===
        self.draw_floating_particles(cx, cy, t)

    def draw_rain(self):
        """绘制代码雨 - 围绕角色，半径1.5倍身体，横竖混合"""
        cx = self.WIN_W // 2
        cy = self.WIN_H // 2 + 40
        r = self.rain_radius
        y_min = cy - self.PET_H // 2 + self.rain_y_min  # 最高不超过角色顶部-0.5身体

        for cell in self.rain_cells:
            cell['tick'] += 1

            # 每120帧换一条代码
            if cell['tick'] % 120 == 0:
                cell['text'] = '  '.join(random.sample(self.rain_words, random.randint(2, 3)))
                cell['chars'] = list(random.choice(self.rain_words))

            # 亮色
            if cell['layer'] == 'near':
                color = '#0aff0a'
            elif cell['layer'] == 'mid':
                color = '#22ff22'
            else:
                color = '#44ff44'

            if cell['dir'] == 'h':
                # 横向：从左到右流动
                cell['x'] += cell['speed']
                # 超出右边界，从左边重新出现（y保持不变，避免重叠）
                if cell['x'] > cx + r + 50:
                    cell['x'] = cx - r - 50
                    cell['text'] = '  '.join(random.sample(self.rain_words, random.randint(3, 4)))
                self.canvas.create_text(
                    cell['x'], cell['y'], text=cell['text'], fill=color,
                    font=('MS Gothic', cell['font_size']), anchor='w'
                )
            else:
                # 竖向：从上往下落，逐字符
                cell['y'] += cell['speed']
                chars = cell['chars']
                # 超出下边界，从上方重新出现（x保持不变）
                if cell['y'] > cy + r + 50:
                    cell['y'] = y_min - 30
                    cell['chars'] = list(random.choice(self.rain_words))
                for ci, ch in enumerate(chars):
                    cy2 = cell['y'] - ci * (cell['font_size'] + 2)
                    if cy2 < y_min - 20 or cy2 > cy + r + 20:
                        continue
                    dist = ci
                    if dist == 0:
                        c = '#0aff0a'
                    elif dist < 2:
                        c = '#22ff22'
                    elif dist < 4:
                        c = '#44ff44'
                    else:
                        c = '#22ff22'
                    self.canvas.create_text(
                        cell['x'], cy2, text=ch, fill=c,
                        font=('MS Gothic', cell['font_size']), anchor='center'
                    )

    def draw_floating_particles(self, cx, cy, t):
        """绘制浮动数字粒子 - 在角色周围飘散的十六进制碎片，全亮色"""
        rng = random.Random(int(t * 0.8))
        for i in range(10):
            angle = rng.uniform(0, math.pi * 2)
            dist = 30 + rng.randint(0, 60) + math.sin(t * 0.5 + i * 0.7) * 15
            px = cx + math.cos(angle) * dist
            py = cy + math.sin(angle) * dist * 0.6
            if px < 5 or px > self.WIN_W - 5 or py < 5 or py > self.WIN_H - 5:
                continue
            if dist > 80:
                continue
            c = rng.choice(['#0aff0a', '#22ff22', '#44ff44', '#0aff0a'])
            ch = rng.choice('0123456789ABCDEF')
            size = 7 if dist < 50 else 6
            self.canvas.create_text(
                px, py, text=ch, fill=c,
                font=('MS Gothic', size), anchor='center'
            )

    def draw_ufo(self, cx, cy, t):
        """绘制UFO飞碟 - 实心碟身 + 旋转灯 + 光柱"""
        ufo_cx = cx + math.sin(t * 0.4) * 8  # 轻微左右飘
        ufo_cy = cy - self.PET_H // 2 - 30 + math.sin(t * 0.7) * 4  # 上下浮动

        # === 光柱 - 三角形发散，半透明 ===
        beam_top = ufo_cy + 5
        beam_bottom = cy - self.PET_H // 2 + 8
        beam_w_top = 6
        beam_w_bottom = 36
        self.canvas.create_polygon(
            ufo_cx - beam_w_top, beam_top,
            ufo_cx + beam_w_top, beam_top,
            ufo_cx + beam_w_bottom, beam_bottom,
            ufo_cx - beam_w_bottom, beam_bottom,
            fill='#0aff0a', outline='', stipple='gray12'
        )
        # 光柱内小光粒子（减到2个）
        beam_h = beam_bottom - beam_top
        rng = random.Random(int(t * 3))
        for bi in range(2):
            ratio = (bi + 0.5) / 4
            by = beam_top + ratio * beam_h
            half_w = beam_w_top + ratio * (beam_w_bottom - beam_w_top)
            bx = ufo_cx + rng.uniform(-half_w * 0.7, half_w * 0.7)
            c = rng.choice(['#0aff0a', '#22ff22', '#ffffff'])
            self.canvas.create_oval(
                bx - 1, by - 1, bx + 1, by + 1,
                fill=c, outline=''
            )

        # === 碟身 - 实心扁平椭圆 ===
        saucer_w = 28
        saucer_h = 6
        self.canvas.create_oval(
            ufo_cx - saucer_w, ufo_cy - saucer_h,
            ufo_cx + saucer_w, ufo_cy + saucer_h,
            fill='#0a0a0a', outline='#0aff0a', width=1, stipple='gray50'
        )

        # === 驾驶舱 - 实心圆顶 ===
        dome_r = 8
        self.canvas.create_arc(
            ufo_cx - dome_r, ufo_cy - dome_r - 4,
            ufo_cx + dome_r, ufo_cy + dome_r - 4,
            start=0, extent=180,
            fill='#0a0a0a', outline='#0aff0a', width=1, style='chord', stipple='gray50'
        )

        # === 旋转灯 - 碟身边缘的灯 ===
        num_lights = 6
        for li in range(num_lights):
            angle = t * 2.5 + li * (math.pi * 2 / num_lights)
            lx = ufo_cx + math.cos(angle) * (saucer_w - 4)
            ly = ufo_cy + math.sin(angle) * (saucer_h - 2)
            c = '#ffffff' if li % 3 == 0 else '#0aff0a' if li % 3 == 1 else '#ff0040'
            self.canvas.create_oval(
                lx - 2, ly - 2, lx + 2, ly + 2,
                fill=c, outline=''
            )

    def draw_claude_dissolve(self):
        """绘制Claude全息渐隐 - 整体stipple，15帧"""
        if not self.claude_dissolving:
            return
        self.claude_dissolve_timer += 1
        progress = self.claude_dissolve_timer / 15.0

        if progress > 1.0:
            self.claude_dissolving = False
            return

        if progress < 0.25:
            stip = 'gray75'
        elif progress < 0.5:
            stip = 'gray50'
        elif progress < 0.75:
            stip = 'gray25'
        else:
            return

        y_float = -progress * 8
        ps = self.PIXEL_SIZE
        claude_h = 16 * ps
        mid_x = self.WIN_W // 2
        mid_y = self.WIN_H // 2 + 40
        claude_x = mid_x + 40
        claude_y = mid_y - claude_h // 2 + 20 + y_float

        for row_i, row in enumerate(CLAUDE_IDLE):
            for col_i, pixel in enumerate(row):
                if pixel == 0:
                    continue
                color = COLORS.get(pixel, '#DE886D')
                if color is None:
                    continue
                x1 = claude_x + col_i * ps
                y1 = claude_y + row_i * ps
                x2 = x1 + ps
                y2 = y1 + ps
                self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=color, outline='', stipple=stip
                )

    def draw_claude_appear(self):
        """绘制Claude全息渐现 - 整体stipple，15帧"""
        if not self.claude_appearing:
            return
        progress = self.claude_appear_timer / 15.0

        if progress > 1.0:
            self.claude_appearing = False
            return

        if progress < 0.25:
            stip = 'gray25'
        elif progress < 0.5:
            stip = 'gray50'
        elif progress < 0.75:
            stip = 'gray75'
        else:
            stip = ''

        y_float = (1.0 - progress) * 15
        ps = self.PIXEL_SIZE
        claude_h = 16 * ps
        mid_x = self.WIN_W // 2
        mid_y = self.WIN_H // 2 + 40
        claude_x = mid_x + 40
        claude_y = mid_y - claude_h // 2 + 20 - y_float

        for row_i, row in enumerate(CLAUDE_IDLE):
            for col_i, pixel in enumerate(row):
                if pixel == 0:
                    continue
                color = COLORS.get(pixel, '#DE886D')
                if color is None:
                    continue
                x1 = claude_x + col_i * ps
                y1 = claude_y + row_i * ps
                x2 = x1 + ps
                y2 = y1 + ps
                if stip:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=color, outline='', stipple=stip
                    )
                else:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=color, outline=''
                    )

    def draw_pixel_char(self, frame_data, offset_x, offset_y, scale=1.0, flip_h=False, scale_x=1.0, scale_y=1.0):
        """绘制像素角色，支持缩放、眼睛偏移、水平翻转、水平/纵向缩放"""
        if scale <= 0 or scale_x <= 0.05:
            return
        ps = self.PIXEL_SIZE * scale
        # 眼睛所在行 (row 4, 5 是眼睛区域)
        eye_rows = {4, 5}
        eye_cols_left = {3, 4}
        eye_cols_right = {11, 12}

        max_col = len(frame_data[0]) if frame_data else 17

        for row_i, row in enumerate(frame_data):
            for col_i, pixel in enumerate(row):
                if pixel == 0:
                    continue
                color = COLORS.get(pixel, '#0aff0a')
                if color is None:
                    continue

                # 断网时变灰
                if self.offline_grey and pixel == 1:
                    color = '#555555'

                # 眼睛偏移
                px = col_i
                py = row_i
                if pixel == 4 or pixel == 5:
                    if row_i in eye_rows:
                        if col_i in eye_cols_left or col_i in eye_cols_right:
                            px += self.eye_offset_x
                            py += self.eye_offset_y

                # 水平翻转
                if flip_h:
                    px = max_col - 1 - px

                x1 = offset_x + px * ps
                y1 = offset_y + py * ps
                x2 = x1 + ps
                y2 = y1 + ps

                # 水平缩放（旋转效果）：以角色中心为基准
                if scale_x < 1.0:
                    center_x = offset_x + (max_col * ps) / 2
                    x1 = center_x + (x1 - center_x) * scale_x
                    x2 = center_x + (x2 - center_x) * scale_x
                # 纵向缩放：以角色中心为基准
                if scale_y < 1.0:
                    max_row = len(frame_data)
                    center_y = offset_y + (max_row * ps) / 2
                    y1 = center_y + (y1 - center_y) * scale_y
                    y2 = center_y + (y2 - center_y) * scale_y

                if self.state == self.STATE_GLITCH:
                    if random.random() < 0.3:
                        x1 += random.randint(-4, 4)
                        x2 += random.randint(-4, 4)
                    if random.random() < 0.1:
                        color = random.choice(['#ff0000', '#0000ff', '#ff00ff', '#0aff0a'])

                if self.state == self.STATE_POKED:
                    # 被戳时微微抖动
                    if random.random() < 0.3:
                        x1 += random.randint(-2, 2)
                        x2 += random.randint(-2, 2)

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='', width=0)

    def draw_claude(self, cx, cy):
        """绘制Claude螃蟹 (Clawd) - 静站，偶尔眨眼"""
        ps = self.PIXEL_SIZE
        claude_h = 16 * ps
        # Claude在右侧，面对面，静止不动
        claude_x = cx + 40
        claude_y = cy - claude_h // 2 + 20

        # 只切换眨眼/站立
        if self.fight_timer % 80 < 6:
            frame = CLAUDE_BLINK     # 眨眼
        else:
            frame = CLAUDE_IDLE

        for row_i, row in enumerate(frame):
            for col_i, pixel in enumerate(row):
                if pixel == 0:
                    continue
                color = COLORS.get(pixel, '#DE886D')
                if color is None:
                    continue
                x1 = claude_x + col_i * ps
                y1 = claude_y + row_i * ps
                x2 = x1 + ps
                y2 = y1 + ps
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='', width=0)

    def draw_fight_effects(self, cx, cy):
        """互动特效 - 偶尔冒一个对话提示点"""
        if self.fight_timer % 40 < 3:
            mid_x = cx + 25
            mid_y = cy - 15
            self.canvas.create_text(
                mid_x, mid_y, text='...',
                fill='#DE886D', font=('Consolas', 9), anchor='center'
            )

    def draw_abduction(self, cx, cy):
        """UFO绑架动画 - 飞碟下降到两者中间→吸住→缩小→飞走"""
        t = time.time()
        # UFO位置 - 飞到宠物和Claude中间
        mid_offset = 31  # 宠物cx和Claude(cx+62)的中间点
        ufo_cx = cx + mid_offset + self.abduct_ufo_x
        ufo_cy = cy + self.abduct_ufo_y

        # 阶段1,2：画UFO + 光柱
        if self.abduct_phase <= 1:
            # 光柱 - 三角形发散，底部覆盖两个角色
            beam_top = ufo_cy + 5          # 碟底
            beam_bottom = cy - 10         # 光柱底部
            beam_left_full = -66          # 相对UFO中心，到宠物左侧
            beam_right_full = 64          # 到Claude右侧
            if self.abduct_phase == 1:
                extra = (1.0 - self.abduct_scale) * 5
                beam_left_full -= extra
                beam_right_full += extra
            bw_top = 20  # 顶部宽度
            # 三角形光柱 - 上窄下宽发散
            self.canvas.create_polygon(
                ufo_cx - bw_top, beam_top,
                ufo_cx + bw_top, beam_top,
                ufo_cx + beam_right_full, beam_bottom,
                ufo_cx + beam_left_full, beam_bottom,
                fill='#0aff0a', outline='', stipple='gray12'
            )
            # 光柱粒子（减到3个）
            beam_h = beam_bottom - beam_top
            rng = random.Random(int(t * 4))
            for bi in range(3):
                ratio = (bi + 0.5) / 5
                by = beam_top + ratio * beam_h
                left_w = bw_top + ratio * (abs(beam_left_full) - bw_top)
                right_w = bw_top + ratio * (beam_right_full - bw_top)
                bx = ufo_cx + rng.uniform(-left_w * 0.8, right_w * 0.8)
                c = rng.choice(['#0aff0a', '#22ff22', '#ffffff'])
                self.canvas.create_oval(bx - 1, by - 1, bx + 1, by + 1, fill=c, outline='')

        # 飞碟 - 实心碟身
        saucer_w = 28
        saucer_h = 6
        self.canvas.create_oval(
            ufo_cx - saucer_w, ufo_cy - saucer_h,
            ufo_cx + saucer_w, ufo_cy + saucer_h,
            fill='#0a0a0a', outline='#0aff0a', width=1, stipple='gray50'
        )
        # 驾驶舱
        dome_r = 8
        self.canvas.create_arc(
            ufo_cx - dome_r, ufo_cy - dome_r - 4,
            ufo_cx + dome_r, ufo_cy + dome_r - 4,
            start=0, extent=180,
            fill='#0a0a0a', outline='#0aff0a', width=1, style='chord', stipple='gray50'
        )
        # 旋转灯
        for li in range(6):
            angle = t * 2.5 + li * (math.pi * 2 / 6)
            lx = ufo_cx + math.cos(angle) * (saucer_w - 4)
            ly = ufo_cy + math.sin(angle) * (saucer_h - 2)
            c = '#ffffff' if li % 3 == 0 else '#0aff0a' if li % 3 == 1 else '#ff0040'
            self.canvas.create_oval(lx - 2, ly - 2, lx + 2, ly + 2, fill=c, outline='')

    def draw_abduction_claude(self, cx, cy):
        """绑架时绘制Claude（在宠物之后绘制，避免被遮挡）"""
        if self.state != self.STATE_ABDUCTION or self.abduct_phase > 1:
            return
        claude_scale = self.abduct_scale if self.abduct_phase == 1 else 1.0
        claude_y_off = -int((1.0 - claude_scale) * 95) - int((1.0 - claude_scale) * 20) if self.abduct_phase == 1 else 0
        claude_x_off = -int((1.0 - claude_scale) * 9) if self.abduct_phase == 1 else 0
        if claude_scale > 0.01:
            ps = self.PIXEL_SIZE * claude_scale
            claude_h = 16 * ps
            claude_x = cx + 40 + claude_x_off
            claude_y = cy - claude_h // 2 + 20 + claude_y_off
            frame = CLAUDE_IDLE
            for row_i, row in enumerate(frame):
                for col_i, pixel in enumerate(row):
                    if pixel == 0:
                        continue
                    color = COLORS.get(pixel, '#DE886D')
                    if color is None:
                        continue
                    x1 = claude_x + col_i * ps
                    y1 = claude_y + row_i * ps
                    x2 = x1 + ps
                    y2 = y1 + ps
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='', width=0)

    def draw_blackhole(self, cx, cy):
        """绘制黑洞漩涡 - 紫白色螺旋吸入效果"""
        if self.blackhole_radius <= 0:
            return
        r = self.blackhole_radius
        t = time.time()

        # === 1. 事件视界 - 纯黑核心圆 ===
        self.canvas.create_oval(
            cx - r * 0.4, cy - r * 0.4,
            cx + r * 0.4, cy + r * 0.4,
            fill='#0a0a0a', outline='#ffffff', width=1
        )

        # === 2. 吸积盘 - 紫白螺旋臂，3条臂旋转吸入 ===
        num_arms = 3
        for arm in range(num_arms):
            arm_offset = arm * (math.pi * 2 / num_arms)
            for j in range(12):
                # 螺旋角度：越内圈转得越快
                angle = t * 4 - j * 0.5 + arm_offset
                # 螺旋半径：从外向内缩小
                spiral_r = r * (1.0 - j * 0.08)
                if spiral_r < r * 0.3:
                    continue
                sx = cx + math.cos(angle) * spiral_r
                sy = cy + math.sin(angle) * spiral_r * 0.5  # 扁平吸积盘

                # 颜色：外圈白→中圈亮紫→内圈亮蓝
                if j < 3:
                    c = '#ffffff'
                elif j < 6:
                    c = '#ddddff'
                elif j < 9:
                    c = '#aaaaff'
                else:
                    c = '#8888ee'
                size = 2 if j < 4 else 1
                self.canvas.create_oval(
                    sx - size, sy - size, sx + size, sy + size,
                    fill=c, outline=''
                )

        # === 3. 光子环 - 黑洞边缘的亮环 ===
        for i in range(2):
            ri = r * (0.9 - i * 0.15)
            if ri <= 0:
                continue
            self.canvas.create_oval(
                cx - ri, cy - ri * 0.5,
                cx + ri, cy + ri * 0.5,
                fill='', outline='#ffffff' if i == 0 else '#aaaaff', width=1
            )

        # === 4. 外围吸入粒子 - 从外向内螺旋 ===
        for _ in range(4):
            pa = random.uniform(0, math.pi * 2) + t * 2
            pr = random.uniform(r + 10, r + 25)
            px = cx + math.cos(pa) * pr
            py = cy + math.sin(pa) * pr * 0.5
            c = random.choice(['#ffffff', '#aaaaff', '#8888ee', '#ddddff'])
            self.canvas.create_oval(
                px - 1, py - 1, px + 1, py + 1,
                fill=c, outline=''
            )

    def draw_glow_effect(self, cx, cy):
        """脚底光环 - 银河漩涡：螺旋臂 + 脉冲核心 + 星尘"""
        if not self.show_glow:
            return
        t = time.time()
        gy = cy + self.PET_H // 2 + 15

        # === 1. 螺旋臂 - 3条旋转展开的银河臂 ===
        arms = 3
        points_per_arm = 12
        for ai in range(arms):
            arm_offset = ai * (math.pi * 2 / arms)
            for pi in range(points_per_arm):
                # 螺旋半径从内到外
                progress = pi / points_per_arm
                r = 5 + progress * 40
                ry_ratio = 0.35
                # 螺旋角度：越远旋转越多
                angle = t * 0.8 + arm_offset + progress * 2.5
                px = cx + math.cos(angle) * r
                py = gy + math.sin(angle) * r * ry_ratio

                # 颜色：内亮外暗
                if progress < 0.15:
                    c = '#ffffff'
                    sz = 2
                elif progress < 0.35:
                    c = '#0aff0a'
                    sz = 2
                elif progress < 0.6:
                    c = '#22ff22'
                    sz = 1
                elif progress < 0.8:
                    c = '#44ff44'
                    sz = 1
                else:
                    c = '#0aff0a'
                    sz = 1

                # 连线到前一个点
                if pi > 0:
                    prev_progress = (pi - 1) / points_per_arm
                    prev_r = 5 + prev_progress * 40
                    prev_angle = t * 0.8 + arm_offset + prev_progress * 2.5
                    ppx = cx + math.cos(prev_angle) * prev_r
                    ppy = gy + math.sin(prev_angle) * prev_r * ry_ratio
                    self.canvas.create_line(
                        ppx, ppy, px, py,
                        fill=c, width=1
                    )
                # 光点
                self.canvas.create_oval(
                    px - sz, py - sz, px + sz, py + sz,
                    fill=c, outline=''
                )

        # === 2. 脉冲核心 ===
        pulse = 0.5 + 0.5 * math.sin(t * 3)
        core_r = 4 + pulse * 2
        core_ry = 2 + pulse * 1
        self.canvas.create_oval(
            cx - core_r, gy - core_ry, cx + core_r, gy + core_ry,
            fill='#0aff0a', outline='', stipple='gray50'
        )
        self.canvas.create_oval(
            cx - 2, gy - 1, cx + 2, gy + 1,
            fill='#ffffff', outline=''
        )

        # === 3. 飘散星尘 - 6颗游离粒子 ===
        rng = random.Random(int(t * 2))
        for _ in range(6):
            sa = rng.uniform(0, math.pi * 2)
            sr = rng.uniform(10, 45)
            sx = cx + math.cos(sa) * sr
            sy = gy + math.sin(sa) * sr * 0.35
            c = rng.choice(['#0aff0a', '#22ff22', '#ffffff'])
            self.canvas.create_oval(
                sx - 1, sy - 1, sx + 1, sy + 1,
                fill=c, outline=''
            )


    def draw_scanline(self, char_x, char_y):
        if not self.show_scanline:
            return
        scan_y = (int(time.time() * 60) % self.PET_H) * self.PIXEL_SIZE
        y = char_y + scan_y
        self.canvas.create_line(
            char_x, y, char_x + self.PET_W, y,
            fill='#0aff0a', width=1, stipple='gray25'
        )

    def draw_bubble(self, cx, cy):
        """绘制对话气泡 - 根据说话者调整位置和三角指向"""
        if self.bubble_timer <= 0 or not self.bubble_text:
            return
        self.bubble_timer -= 1

        text = self.bubble_text
        fnt = self.bubble_font
        padding_x = 10
        padding_y = 5
        margin = 4

        max_text_w = self.WIN_W - margin * 2 - padding_x * 2

        # 整行测量换行
        line_h = fnt.metrics('linespace')
        lines = []
        current_line = ""
        for ch in text:
            test = current_line + ch
            if fnt.measure(test) > max_text_w and len(current_line) > 0:
                lines.append(current_line)
                current_line = ch
            else:
                current_line = test
        if current_line:
            lines.append(current_line)

        max_line_w = max(fnt.measure(line) for line in lines)
        bubble_w = max_line_w + padding_x * 2
        bubble_h = len(lines) * line_h + padding_y * 2

        # 根据说话者决定气泡位置和三角指向
        if self.bubble_speaker == 'claude':
            # Claude在右侧，气泡在右下方，三角指向右上方
            speaker_x = cx + 40 + 15 * self.PIXEL_SIZE // 2
            speaker_y = cy - 16 * self.PIXEL_SIZE // 2 + 20
            gy = cy + self.PET_H // 2 + 30
            bx = int(speaker_x - bubble_w // 2)
            by = gy + 5
            tri_x = int(speaker_x)
            tri_dir = 'up'
        else:
            # 宠物在中间，气泡在下方，三角指向上方
            gy = cy + self.PET_H // 2 + 30
            bx = cx - bubble_w // 2
            by = gy + 5
            tri_x = cx
            tri_dir = 'up'

        if bx < margin:
            bx = margin
        if bx + bubble_w > self.WIN_W - margin:
            bx = self.WIN_W - bubble_w - margin
        if by + bubble_h > self.WIN_H - margin:
            by = self.WIN_H - bubble_h - margin

        # 背景框
        self.canvas.create_rectangle(
            bx, by, bx + bubble_w, by + bubble_h,
            fill='#0a0a0a', outline='#0aff0a', width=1
        )

        # 三角指向说话者
        if tri_dir == 'up':
            self.canvas.create_polygon(
                tri_x - 5, by,
                tri_x + 5, by,
                tri_x, by - 7,
                fill='#0a0a0a', outline='#0aff0a'
            )

        # 文字
        for i, line in enumerate(lines):
            self.canvas.create_text(
                bx + padding_x, by + padding_y + i * line_h,
                text=line, fill='#0aff0a',
                font=fnt, anchor='nw'
            )

    def animate(self):
        self.canvas.delete('all')
        self.frame_index += 1

        # 更新眼睛跟踪
        self.update_eye_tracking()

        # 网络检测（每10秒一次）
        self.net_check_timer += 1
        if self.net_check_timer >= 200:
            self.net_check_timer = 0
            was_ok = self.net_ok
            self.net_ok = self.check_network()
            if was_ok and not self.net_ok:
                self.show_bubble(">> 网络已断开!")
            elif not was_ok and self.net_ok:
                self.show_bubble(">> 网络已恢复")
            self.offline_grey = not self.net_ok

        # 角色中心位置（偏下，给气泡留空间）
        cx = self.WIN_W // 2
        cy = self.WIN_H // 2 + 40

        # 1. 背景层（拖动/绑架时跳过UFO以减少重影）
        if not self.dragging:
            if self.state == self.STATE_ABDUCTION:
                # 绑架时只画代码雨和粒子，不画背景UFO
                self.draw_rain()
                cx_bg = self.WIN_W // 2
                cy_bg = self.WIN_H // 2 + 40
                self.draw_floating_particles(cx_bg, cy_bg, time.time())
            else:
                self.draw_background()

        # 2. 黑洞效果（瞬移时）
        if self.state in (self.STATE_TELEPORT_OUT, self.STATE_TELEPORT_IN):
            self.draw_blackhole(cx, cy)

        # 3. 发光效果
        if self.state not in (self.STATE_TELEPORT_OUT, self.STATE_TELEPORT_IN, self.STATE_FIGHT, self.STATE_ABDUCTION, self.STATE_SLEEP):
            self.draw_glow_effect(cx, cy)

        # 3.5 打架场景
        if self.state == self.STATE_FIGHT and not self.claude_appearing:
            self.draw_claude(cx, cy)
            self.draw_fight_effects(cx, cy)

        # 3.6 Claude出场/消逝
        if self.claude_appearing:
            self.draw_claude_appear()
        else:
            self.draw_claude_dissolve()

        # 3.7 UFO绑架场景
        if self.state == self.STATE_ABDUCTION:
            self.draw_abduction(cx, cy)

        # 4. 像素角色（带缩放/跳跃/旋转）
        if self.state == self.STATE_TELEPORT_OUT:
            scale = self.teleport_scale
        elif self.state == self.STATE_TELEPORT_IN:
            scale = self.teleport_scale
        elif self.state == self.STATE_ABDUCTION:
            scale = self.abduct_scale
        else:
            scale = 1.0

        # 跳跃偏移
        if self.state == self.STATE_JUMP:
            y_offset = self.jump_offset
            x_offset = 0
        elif self.state == self.STATE_ABDUCTION and self.abduct_phase == 1:
            # 上升同时向UFO中心线靠拢，缩到0时到达UFO底座
            y_offset = -int((1.0 - self.abduct_scale) * 95)
            x_offset = int((1.0 - self.abduct_scale) * 31)
        else:
            y_offset = 0
            x_offset = 0

        if scale > 0.01:
            frames = self.anim_frames.get(self.state, self.anim_frames[self.STATE_IDLE])
            frame = frames[self.frame_index % len(frames)]
            scaled_w = self.PET_W * scale
            scaled_h = self.PET_H * scale
            char_x = cx - scaled_w // 2 + x_offset
            char_y = cy - scaled_h // 2 + y_offset

            # 旋转效果：3D圆柱体旋转，逐像素映射
            if self.state == self.STATE_SPIN:
                angle = self.state_timer * (2 * math.pi / 60)
                cos_a = math.cos(angle)
                sin_a = math.sin(angle)
                flip = cos_a < 0
                abs_cos = abs(cos_a)
                # 纵向压缩（侧面时稍扁，10%）
                v_scale = 1.0 - 0.1 * abs(sin_a)
                if abs_cos < 0.02:
                    pass  # 太窄跳过
                else:
                    # 逐像素映射到缩放坐标
                    ps = self.PIXEL_SIZE * scale
                    pw = max(1, int(ps * abs_cos))  # 像素宽度随角度缩放
                    ph = max(1, int(ps * v_scale))   # 像素高度随角度缩放
                    max_col = len(frame[0]) if frame else 17
                    max_row = len(frame)
                    # 角色中心
                    center_x = cx
                    center_y = cy
                    for row_i, row in enumerate(frame):
                        for col_i, pixel in enumerate(row):
                            if pixel == 0:
                                continue
                            color = COLORS.get(pixel, '#0aff0a')
                            if color is None:
                                continue
                            # 原始位置（相对中心）
                            ox = (col_i - max_col / 2) * ps
                            oy = (row_i - max_row / 2) * ps
                            # 翻转
                            if flip:
                                ox = -ox
                            # 缩放映射
                            sx = center_x + int(ox * abs_cos)
                            sy = center_y + int(oy * v_scale)
                            self.canvas.create_rectangle(
                                sx, sy, sx + pw, sy + ph,
                                fill=color, outline=''
                            )
            elif self.state == self.STATE_WALK:
                # 散步时根据方向翻转
                walk_flip = self.walk_dx < 0
                self.draw_pixel_char(frame, char_x, char_y, scale, flip_h=walk_flip)
            else:
                self.draw_pixel_char(frame, char_x, char_y, scale)

        # 4.4b 绑架时Claude（在宠物之后绘制）
        self.draw_abduction_claude(cx, cy)

        # 4.5 思考/打瞌睡特效
        if self.state == self.STATE_THINK:
            # 头顶冒"..."，左右飘
            tx = cx + math.sin(self.state_timer * 0.1) * 3
            ty = cy - self.PET_H // 2 - 8
            self.canvas.create_text(
                tx, ty, text='...',
                fill='#0aff0a', font=('Consolas', 12), anchor='center'
            )
        elif self.state == self.STATE_SLEEP:
            # 头顶飘Z字母
            for zi in range(3):
                zt = (self.state_timer * 0.05 + zi * 0.4) % 1.0
                zx = cx + 10 + zi * 8
                zy = cy - self.PET_H // 2 - 5 - zt * 25
                alpha = 1.0 - zt
                g = int(alpha * 255)
                c = f'#0a{g:02x}0a' if g > 50 else '#0a330a'
                self.canvas.create_text(
                    zx, zy, text='Z',
                    fill=c, font=('Consolas', 10 + zi * 2), anchor='center'
                )

        # 5. 扫描线
        if self.state not in (self.STATE_TELEPORT_OUT, self.STATE_TELEPORT_IN):
            char_x = cx - self.PET_W // 2
            char_y = cy - self.PET_H // 2
            self.draw_scanline(char_x, char_y)

        # 6. 对话气泡
        self.draw_bubble(cx, cy)

        # 7. 随机闪烁粒子
        if not self.dragging and random.random() < 0.05 and self.state not in (self.STATE_TELEPORT_OUT, self.STATE_TELEPORT_IN):
            for _ in range(random.randint(1, 2)):
                fx = cx - self.PET_W // 2 + random.randint(0, self.PET_W)
                fy = cy - self.PET_H // 2 + random.randint(0, self.PET_H)
                self.canvas.create_rectangle(
                    fx, fy, fx + random.randint(2, 6), fy + 1,
                    fill='#0aff0a', outline=''
                )

        # 8. 吸收动画（文件拖入）
        self.draw_absorb_effect(cx, cy)

        self.root.after(50, self.animate)

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    pet = HackPet()
    pet.run()
