


#varsity 
#univers
#swamp_land

import pyfiglet
from rich.console import Console, Group
from rich.text import Text
from rich.align import Align
from rich.panel import Panel
from rich import box

console = Console()

# 1. Generate and center the ASCII art
ascii_art = pyfiglet.figlet_format("Raven Nyx", font="slant")
styled_art = Text(ascii_art, style="bold cyan")
centered_art = Align.center(styled_art)

# 2. Format features cleanly (removed excessive inner spaces)
key_features = (
    "[bold magenta]Key Features:[/bold magenta]\n"
    "• 🔒 [bold yellow]Noise Protocol Handshake:[/bold yellow] Secures channels via Noise NN Pattern handshake.\n"
    "• 🚀 [bold green]LAN & Tor Routing:[/bold green] Seamlessly switch between local networks and anonymous Tor routing.\n"
    "• 📁 [bold blue]Hybrid Capabilities:[/bold blue] Terminal-based group messaging and direct file-sharing protocols.\n"
    "• 🛑 [bold red]Zero-Footprint Architecture:[/bold red] Decentralized design. Server exit leaves zero logs behind.\n\n"
)

my_main = [centered_art, ]

# 3. Build a beautiful panel with a centered alignment layout
feature_panel = Group(
    Align.center(styled_art), 
    Text("\n"), 
    Align.left(key_features), # Left-align the lines *inside* the box so the list markdown markers stay aligned
)

# Print everything cleanly

subtitle = 'Raven-nyx is a lightweight, command-line interface (CLI) communication tool built for secure LAN and Tor-routed interactions.'

console.print(Panel(feature_panel,subtitle=subtitle,box=box.HEAVY_HEAD))

