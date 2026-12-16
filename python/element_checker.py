"""Skills Test - Periodic Table Information Finder (Non-Metals).

The user types the symbol of a non-metal element. The program looks it
up in a dictionary and shows its name, atomic number and atomic mass.
"""

import html

from pyscript import document

# Dictionary of non-metal elements.
# Key   = element symbol
# Value = another dictionary with the name, atomic number and atomic mass
non_metals = {
    "H": {"name": "Hydrogen", "number": 1, "mass": 1.008},
    "He": {"name": "Helium", "number": 2, "mass": 4.0026},
    "C": {"name": "Carbon", "number": 6, "mass": 12.011},
    "N": {"name": "Nitrogen", "number": 7, "mass": 14.007},
    "O": {"name": "Oxygen", "number": 8, "mass": 15.999},
    "F": {"name": "Fluorine", "number": 9, "mass": 18.998},
    "Ne": {"name": "Neon", "number": 10, "mass": 20.180},
    "P": {"name": "Phosphorus", "number": 15, "mass": 30.974},
    "S": {"name": "Sulfur", "number": 16, "mass": 32.06},
    "Cl": {"name": "Chlorine", "number": 17, "mass": 35.45},
    "Ar": {"name": "Argon", "number": 18, "mass": 39.948},
    "Se": {"name": "Selenium", "number": 34, "mass": 78.971},
    "Br": {"name": "Bromine", "number": 35, "mass": 79.904},
    "Kr": {"name": "Krypton", "number": 36, "mass": 83.798},
    "I": {"name": "Iodine", "number": 53, "mass": 126.904},
    "Xe": {"name": "Xenon", "number": 54, "mass": 131.293},
    "Rn": {"name": "Radon", "number": 86, "mass": 222.0},
}


def search_element(event):
    """Run when the 'Search Element' button is clicked."""
    # Get the symbol and remove extra spaces
    typed = document.getElementById("symbol").value.strip()
    result = document.getElementById("result")

    # Ask the user to type something if the field is empty
    if not typed:
        result.innerHTML = "Please enter an element symbol."
        return

    # capitalize() makes "cl" or "CL" become "Cl" so it matches the keys
    symbol = typed.capitalize()

    # Check if the symbol is in the dictionary
    if symbol in non_metals:
        info = non_metals[symbol]
        result.innerHTML = f"""
            <table class="table result-table mb-0">
                <tr><th>Element Symbol</th><td>{symbol}</td></tr>
                <tr><th>Element Name</th><td>{info["name"]}</td></tr>
                <tr><th>Atomic Number</th><td>{info["number"]}</td></tr>
                <tr><th>Atomic Mass</th><td>{info["mass"]}</td></tr>
            </table>
        """
    else:
        # Not found: html.escape keeps the typed text safe to display
        safe_text = html.escape(typed)
        result.innerHTML = (
            f"Sorry, <strong>{safe_text}</strong> does not exist "
            "in the non-metals list."
        )
