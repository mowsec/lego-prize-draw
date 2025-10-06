#! /usr/bin/env python

import csv
import random
from pathlib import Path
from time import sleep
from typing import Dict, List, Optional, TypedDict, Union

import typer
from rich.console import Console

from art import text2art

# Initialize console and app
console = Console()
app = typer.Typer()

# ASCII art banner - using raw string to avoid escape sequence issues
BANNER = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣶⣶⣶⣶⣤⡀⠀⠀⢀⣠⣴⣶⣶⣾⣿⣿⣷⣶⣤⣀⠀⢀⣠⣴⣶⣶⣶⣶⣶⣶⣶⣤⣀⠀⠀⠀⢀⣠⣤⣶⣶⣶⣶⣶⣶⣤⣄⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⠿⠛⠛⠿⣿⣿⣄⣴⣿⣿⠿⠟⠛⠛⠛⠛⠛⠻⣿⣿⣿⣿⣿⠿⠟⠛⠛⠛⠛⠛⠿⢿⣿⣷⣄⣴⣿⣿⡿⠿⠛⠛⠛⠛⠻⢿⣿⣿⣄⠀
⠀⠀⠀⠀⠀⣰⣿⣿⠏⠀⠀⠀⠀⠀⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⡿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠙⣿⣿⣆
⠀⠀⠀⠀⣰⣿⣿⠏⠀⠀⠀⠀⠀⢰⣿⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⡟⠁⠀⠀⠀⠀⣀⣀⡀⠀⠀⠀⠀⢀⣿⡿⠃⠀⠀⠀⠀⢀⣀⠀⠀⠀⠀⠀⢸⣿⣿
⠀⠀⠀⢠⣿⣿⠏⠀⠀⠀⠀⠀⢀⣿⣿⣿⠃⠀⠀⠀⠀⢀⣶⣶⣶⣶⣾⣿⡟⠀⠀⠀⠀⠀⣼⣿⣿⠁⠀⠀⠀⠀⣼⣿⠁⠀⠀⠀⠀⣰⣿⣿⠇⠀⠀⠀⠀⢸⣿⣿
⠀⠀⢠⣿⣿⡏⠀⠀⠀⠀⠀⢀⣾⣿⣿⠏⠀⠀⠀⠀⠀⠚⠛⠛⠿⣿⣿⡟⠀⠀⠀⠀⠀⣼⣿⣿⣿⣦⣤⣤⣴⣾⣿⠃⠀⠀⠀⠀⢠⣿⣿⡿⠀⠀⠀⠀⠀⣾⣿⡟
⠀⠀⣾⣿⡟⠀⠀⠀⠀⠀⠀⣼⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡿⠁⠀⠀⠀⠀⣸⣿⠋⠉⠀⠀⠀⠉⢿⣿⡏⠀⠀⠀⠀⢀⣾⣿⣿⠃⠀⠀⠀⠀⢰⣿⣿⠇
⠀⣸⣿⣿⠁⠀⠀⠀⠀⠀⣼⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣿⠇⠀⠀⠀⠀⢠⣿⡇⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⣼⣿⣿⡏⠀⠀⠀⠀⠀⣾⣿⡟⠀
⢠⣿⣿⠇⠀⠀⠀⠀⠀⣼⣿⣿⣿⡏⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⣾⣿⣿⣶⠀⠀⠀⠀⠀⣾⡇⠀⠀⠀⠀⢠⣿⣿⡿⠀⠀⠀⠀⠀⣼⣿⣿⠁⠀
⣸⣿⣿⠀⠀⠀⠀⠀⠘⠛⠛⠿⣿⠃⠀⠀⠀⠀⠸⠛⠛⠛⠛⠻⣿⡇⠀⠀⠀⠀⠀⣿⣿⡿⠃⠀⠀⠀⠀⣰⣿⠀⠀⠀⠀⠀⢼⣿⡿⠁⠀⠀⠀⠀⣰⣿⣿⠃⠀⠀
⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣇⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⣴⣿⣿⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⣰⣿⣿⠃⠀⠀⠀
⢿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⡿⠃⠀⠀⠀⠀
⠘⢿⣿⣷⣤⣤⣤⣤⣤⣴⣾⣿⣿⣿⣿⣦⣤⣄⣀⣤⣤⣴⣾⣿⣿⣿⣿⣷⣤⣤⣄⣠⣤⣤⣶⣿⣿⡿⠋⠙⢿⣿⣷⣦⣤⣄⣀⣤⣤⣴⣾⣿⣿⠟⠁⠀⠀⠀⠀⠀
⠀⠀⠙⠻⠿⠿⣿⡿⠿⠿⠟⠋⠁⠉⠛⠿⢿⣿⣿⣿⠿⠿⠟⠋⠀⠈⠙⠻⠿⣿⣿⣿⡿⠿⠿⠛⠁⠀⠀⠀⠀⠙⠻⠿⢿⣿⣿⣿⡿⠿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀
  ____       _         ____                     
 |  _ \ _ __(_)_______|  _ \ _ __ __ ___      __
 | |_) | '__| |_  / _ \ | | | '__/ _` \ \ /\ / /
 |  __/| |  | |/ /  __/ |_| | | | (_| |\ V  V / 
 |_|   |_|  |_/___\___|____/|_|  \__,_| \_/\_/  
                                                                                                                       
A Lego Prize Draw CLI Tool                                                                                                  
"""

# Catchphrases during winner selection
CATCHPHRASES = [
    "Hmm, let me see...",
    "{num_entries} entries in total! Nice...",
    "Maybe this one...", 
    "Ooooh, or this one...",
    "Okay, I'm just gonna pick...",
    "Right... here we go!...",
]

# Default entries file path
DEFAULT_ENTRIES_FILE = "entries.csv"

class EntryRow(TypedDict, total=False):
    """Type definition for a row in the entries CSV file."""
    # We need to use valid Python identifiers; these will be mapped to the CSV columns
    first_name: str  # Maps to "First Name" in CSV
    last_name: str   # Maps to "Last Name" in CSV
    full_name: str   # Maps to a full name column if first/last aren't separate

@app.callback(no_args_is_help=True)
def main():
    """A silly CLI tool for picking winners of the prize draw at conferences."""
    pass


def get_entries(file_path: Union[str, Path] = DEFAULT_ENTRIES_FILE) -> List[str]:
    """
    Load entries from a CSV file with flexible column name handling.
    
    This function can handle various CSV formats with different column naming
    conventions for first and last names. It attempts to intelligently identify
    the correct columns regardless of exact naming.
    
    Args:
        file_path: Path to the CSV file containing entries
        
    Returns:
        List of participant names formatted as "First Name Last Name"
        
    Raises:
        FileNotFoundError: If the entries file doesn't exist
        ValueError: If necessary name columns cannot be identified
    """
    entries: List[str] = []
    
    # Convert to Path object if it's a string
    if isinstance(file_path, str):
        file_path = Path(file_path)
    
    if not file_path.exists():
        console.print(f"Error: Entries file '{file_path}' not found!", style="bold red")
        raise FileNotFoundError(f"Entries file '{file_path}' not found")
    
    # Possible column names for first name and last name
    first_name_patterns = ["first name", "firstname", "first", "given name", "given", "forename", "fname", "prenom"]
    last_name_patterns = ["last name", "lastname", "last", "surname", "family name", "lname", "nom de famille"]
    full_name_patterns = ["full name", "fullname", "name", "participant", "attendee", "person"]
    
    try:
        with open(file_path) as f:
            records = csv.DictReader(f)
            # Get the fieldnames from the CSV (they might be None if the file is empty)
            fieldnames = records.fieldnames or []
            
            # Create a mapping of normalized column names to actual column names
            column_mapping: Dict[str, str] = {}
            for field in fieldnames:
                normalized = field.lower().strip()
                column_mapping[normalized] = field
            
            # Find the best match for first name and last name columns
            first_name_col: Optional[str] = None
            last_name_col: Optional[str] = None
            full_name_col: Optional[str] = None
            
            # First try exact matches
            for pattern in first_name_patterns:
                if pattern in column_mapping:
                    first_name_col = column_mapping[pattern]
                    break
            
            for pattern in last_name_patterns:
                if pattern in column_mapping:
                    last_name_col = column_mapping[pattern]
                    break
                    
            for pattern in full_name_patterns:
                if pattern in column_mapping:
                    full_name_col = column_mapping[pattern]
                    break
            
            # If not found, try partial matches
            if first_name_col is None:
                for field in column_mapping.keys():
                    if any(pattern in field for pattern in first_name_patterns):
                        first_name_col = column_mapping[field]
                        break
            
            if last_name_col is None:
                for field in column_mapping.keys():
                    if any(pattern in field for pattern in last_name_patterns):
                        last_name_col = column_mapping[field]
                        break
                        
            if full_name_col is None:
                for field in column_mapping.keys():
                    if any(pattern in field for pattern in full_name_patterns):
                        full_name_col = column_mapping[field]
                        break
            
            # Fall back to "First Name" and "Last Name" if defined in EntryRow
            if first_name_col is None and "First Name" in fieldnames:
                first_name_col = "First Name"
            
            if last_name_col is None and "Last Name" in fieldnames:
                last_name_col = "Last Name"
            
            # Check if we found the required columns
            if (first_name_col is None or last_name_col is None) and full_name_col is None:
                available_cols = ", ".join(fieldnames)
                console.print(f"Could not identify name columns in CSV. Available columns: {available_cols}", style="bold red")
                raise ValueError(f"Could not identify name columns in CSV with columns: {available_cols}")
            
            # Report which columns we're using
            if first_name_col and last_name_col:
                console.print(f"Using '{first_name_col}' as first name and '{last_name_col}' as last name", style="dim")
            elif full_name_col:
                console.print(f"Using '{full_name_col}' as full name", style="dim")
            
            for row in records:
                # First try to use separate first/last name columns if available
                if first_name_col and last_name_col and first_name_col in row and last_name_col in row:
                    # Create a properly typed entry
                    entry: EntryRow = {
                        "first_name": row[first_name_col].strip(),
                        "last_name": row[last_name_col].strip()
                    }
                    # Use the typed entry to build the full name
                    full_name = f"{entry['first_name']} {entry['last_name']}"
                    entries.append(full_name)
                # Fall back to full name column if available
                elif full_name_col and full_name_col in row and row[full_name_col].strip():
                    # Create a properly typed entry
                    entry: EntryRow = {
                        "full_name": row[full_name_col].strip()
                    }
                    # Split the full name if we can - assume first name is the first word, rest is last name
                    name_parts = entry["full_name"].split()
                    if len(name_parts) > 1:
                        entry["first_name"] = name_parts[0]
                        entry["last_name"] = " ".join(name_parts[1:])
                    entries.append(entry["full_name"])
    except Exception as e:
        console.print(f"Error reading entries file: {str(e)}", style="bold red")
        raise
    
    # Report the number of entries found
    if not entries:
        console.print("Warning: No valid entries found in CSV file", style="bold yellow")
    
    return entries


def display_winner_animation(num_entries: int) -> None:
    """
    Display animation while selecting a winner.
    
    Args:
        num_entries: Total number of entries
    """
    # Using status context manager for spinner effect
    # We don't need to use the status variable directly
    with console.status("[bold blue]Selecting a winner now...", spinner="monkey"):
        for phrase in CATCHPHRASES:
            formatted_phrase = phrase.format(num_entries=num_entries)
            console.print(formatted_phrase)
            console.print()
            sleep(1)


def announce_winner(winner_index: int, entries_list: List[str]) -> str:
    """
    Announce the winner of the prize draw.
    
    Args:
        winner_index: Index of the winner in the entries list
        entries_list: List of participant names
    """
    console.print("\nThe winner of today's prize draw is...", style="bold blue")
    console.print(f"\nEntry number {winner_index}!", style="bold")
    console.print("\nLooking up the entry now...")
    sleep(3)

    winner_name = entries_list[winner_index - 1]

    Art = text2art(winner_name)

    console.print(Art)
    console.print(
        f"Congratulations! {winner_name} - You have won a Lego set of your choice!",
        style="bold green",
    )

    sleep(1)
    return winner_name


@app.command()
def pick_a_winning_number():
    """
    Run the prize draw anonymously to pick a winner for the Lego set.
    
    Accepts an integer for the total number of entries in the prize draw, and 
    picks a number at random. Manually call the winning name from the entries 
    by matching the winning number. 

    Args:
        num_entries: Number of entries to simulate
    """
    # Display banner and welcome message
    console.print(BANNER)
    console.print("Let's pick a winner for the Lego Prize draw!\n", style="bold green")

    # Do the draw:
    if typer.confirm("\nShould we do the draw now?", default=True):
        try:
            num_entries = typer.prompt("\nHow many entries do we have today?", type=int)

            console.print(f"\nOkay!... I will randomly select a number between 1 and {num_entries}!\n", style="bold yellow")

            # Pick a winner
            if typer.confirm("\nShould we pick one now?", default=True):
                # Random selection (adjust for zero-indexing)
                entries_list = [f"Entry # {i+1}" for i in range(num_entries)]
                
                while entries_list:
                    winner_index = random.randint(1, num_entries)

                    # Display animation and announce winner
                    display_winner_animation(num_entries)
                    winner_name = announce_winner(winner_index, entries_list)

                    # Remove the winner from the list
                    entries_list.pop(winner_index)
                    num_entries -= 1

                    if typer.confirm(f"\nIs {winner_name} here to collect their prize?"):
                        console.print(f"\nGreat! Please come to the front to claim your prize!", style="bold green")
                        sleep(1)
                        console.print("\nThank you for participating! Try again next time!", style="bold")
                        break
                    elif num_entries == 0:
                        console.print(
                            "\nNo more entries left! Thank you for participating!",
                            style="bold red",
                        )
                        break
                    else: 
                        console.print(
                            f"\nOh no! {winner_name} is not here. We'll have to pick another winner from the list...",
                            style="bold red",
                        )
            else:
                console.print("Fine then, bye!", style="bold red")
        except Exception as e:
            console.print(f"\nAn error occurred: {str(e)}", style="bold red")
    else:
        console.print("Fine then, bye!", style="bold red")

@app.command()
def pick_a_winning_name(
    entries_file: str = typer.Option(
        DEFAULT_ENTRIES_FILE, help="Path to the CSV file with entries"
    )
):
    """
    Run the prize draw to pick a winner by name for the Lego set.

    Accept a CSV file containing the entries from the prize draw and picks a 
    random winner by name. The CSV file can have flexible column names for
    first and last names.

    Args:
        entries_file: Path to the CSV file containing entries
    """
    # Display banner and welcome message
    console.print(BANNER)
    console.print("Let's pick a winner for the Lego Prize draw!\n", style="bold green")

    # Check entries
    if typer.confirm("\nShould we check the entries now?", default=True):
        try:
            entries_list = get_entries(entries_file)
            num_entries = len(entries_list)

            if num_entries == 0:
                console.print("\nNo entries found! Cannot continue.", style="bold red")
                return

            console.print(f"\nOkay!... I can see {num_entries} entries for today!\n", style="bold yellow")

            # Pick a winner
            if typer.confirm("\nShould we pick one now?", default=True):
                # Random selection (adjust for zero-indexing)

                while entries_list:
                    # TODO: Maybe use random.choice?
                    winner_index = random.randint(0, num_entries - 1)

                    # Display animation and announce winner
                    display_winner_animation(num_entries)
                    winner_name = announce_winner(winner_index, entries_list)

                    # Remove the winner from the list
                    entries_list.pop(winner_index)
                    num_entries -= 1

                    if typer.confirm(f"\nIs {winner_name} here to collect their prize?"):
                        console.print(f"\nGreat! Please come to the front to claim your prize!", style="bold green")
                        sleep(1)
                        console.print("\nThank you for participating! Try again next time!", style="bold")
                        break
                    elif num_entries == 0:
                        console.print(
                            "\nNo more entries left! Thank you for participating!",
                            style="bold red",
                        )
                        break
                    else: 
                        console.print(
                            f"\nOh no! {winner_name} is not here. We'll have to pick another winner from the list...",
                            style="bold red",
                        )
            else:
                console.print("Fine then, bye!", style="bold red")
        except Exception as e:
            console.print(f"\nAn error occurred: {str(e)}", style="bold red")
    else:
        console.print("Fine then, bye!", style="bold red")


if __name__ == "__main__":
    app()
