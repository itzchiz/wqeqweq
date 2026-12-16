import html

from pyscript import document

# List of last names that are invited to the party
my_list = [
    "Pabale", "Suarez", "Decierto", "Lee",
    "Balajadia", "Santos", "Juan", "Dela Cruz",
]


def check_name(event):
    """Run when the 'Check Invitation' button is clicked."""
    # Get what the user typed (strip() removes extra spaces)
    first = document.getElementById("first_name").value.strip()
    last = document.getElementById("last_name").value.strip()

    # Find the message box where the result will be shown
    message = document.getElementById("message")

    # Do nothing useful if a field is empty
    if not first or not last:
        message.innerHTML = "Please enter your first and last name."
        return

    # Make the text safe to show on the page
    first_safe = html.escape(first)
    full_name = f"{first_safe} {html.escape(last)}"

    # Check if the last name is in the list (ignoring capital letters)
    invited_names = [name.lower() for name in my_list]
    is_invited = last.lower() in invited_names

    # Show a message depending on the result
    if is_invited:
        message.innerHTML = f"You're on the list, {full_name}! See you there."
    else:
        message.innerHTML = f"Looks like you're not here, {first_safe}."

    # Clear the text fields so the user can try again
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""
