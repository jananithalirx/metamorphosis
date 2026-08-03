# state.py
# Holds the shell's current state: locked/unlocked and current workspace

class ShellState:
    def __init__(self):
        self.unlocked = False       # starts LOCKED
        self.current_dir = None     # no workspace selected yet

    def unlock(self):
        self.unlocked = True

    def set_workspace(self, path):
        self.current_dir = path

    def is_ready(self):
        """True only if unlocked AND a workspace has been set"""
        return self.unlocked and self.current_dir is not None