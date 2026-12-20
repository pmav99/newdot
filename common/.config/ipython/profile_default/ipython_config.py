# Setup Traceback for dark themes
# https://github.com/ipython/ipython/pull/14138
# https://github.com/ipython/ipython/issues/14464
# https://stylishthemes.github.io/Syntax-Themes/pygments/
from IPython.core.ultratb import VerboseTB
from pygments.styles import get_style_by_name

VerboseTB.tb_highlight = "bg:#500060"
VerboseTB.tb_highlight_style = "monokai"
# VerboseTB.tb_highlight_style = "gruvbox-light"

c.TerminalInteractiveShell.editing_mode = 'vi'
c.TerminalInteractiveShell.emacs_bindings_in_vi_insert_mode = False
c.TerminalInteractiveShell.highlighting_style_overrides = get_style_by_name('night-owl').styles
c.InteractiveShell.ast_node_interactivity = "all"

c.InteractiveShell.history_length = 200000
c.InteractiveShell.history_load_length = 20000
#c.TerminalInteractiveShell.prompts_class = "IPython.terminal.prompts.ClassicPrompts"
