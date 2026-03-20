import re

from ui.menu import Menu
from ui.renderer import Renderer
import sys

player1 = sys.argv[1]
player2 = sys.argv[2]

menu = Menu()
menu.draw()
choice = menu.get_choice()

