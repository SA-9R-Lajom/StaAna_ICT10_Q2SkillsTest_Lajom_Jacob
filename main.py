from pyscript import document

# symbol: (name, atomic number, atomic mass, category)
elements = {
    "H": ("Hydrogen", 1, "1.008", "Nonmetal"),
    "He": ("Helium", 2, "4.0026", "Noble gas"),
    "Li": ("Lithium", 3, "6.94", "Alkali metal"),
    "Be": ("Beryllium", 4, "9.0122", "Alkaline earth metal"),
    "B": ("Boron", 5, "10.81", "Metalloid"),
    "C": ("Carbon", 6, "12.011", "Nonmetal"),
    "N": ("Nitrogen", 7, "14.007", "Nonmetal"),
    "O": ("Oxygen", 8, "15.999", "Nonmetal"),
    "F": ("Fluorine", 9, "18.998", "Halogen"),
    "Ne": ("Neon", 10, "20.180", "Noble gas"),
    "Na": ("Sodium", 11, "22.990", "Alkali metal"),
    "Mg": ("Magnesium", 12, "24.305", "Alkaline earth metal"),
    "Al": ("Aluminum", 13, "26.982", "Post-transition metal"),
    "Si": ("Silicon", 14, "28.085", "Metalloid"),
    "P": ("Phosphorus", 15, "30.974", "Nonmetal"),
    "S": ("Sulfur", 16, "32.06", "Nonmetal"),
    "Cl": ("Chlorine", 17, "35.45", "Halogen"),
    "Ar": ("Argon", 18, "39.95", "Noble gas"),
    "K": ("Potassium", 19, "39.098", "Alkali metal"),
    "Ca": ("Calcium", 20, "40.078", "Alkaline earth metal"),
    "Sc": ("Scandium", 21, "44.956", "Transition metal"),
    "Ti": ("Titanium", 22, "47.867", "Transition metal"),
    "V": ("Vanadium", 23, "50.942", "Transition metal"),
    "Cr": ("Chromium", 24, "51.996", "Transition metal"),
    "Mn": ("Manganese", 25, "54.938", "Transition metal"),
    "Fe": ("Iron", 26, "55.845", "Transition metal"),
    "Co": ("Cobalt", 27, "58.933", "Transition metal"),
    "Ni": ("Nickel", 28, "58.693", "Transition metal"),
    "Cu": ("Copper", 29, "63.546", "Transition metal"),
    "Zn": ("Zinc", 30, "65.38", "Transition metal"),
    "Ag": ("Silver", 47, "107.87", "Transition metal"),
    "Au": ("Gold", 79, "196.97", "Transition metal"),
}


def find_element(search):
    """Return the symbol that matches a symbol, name, or atomic number."""
    search = search.lower()

    for symbol, (name, number, mass, category) in elements.items():
        if search in (symbol.lower(), name.lower(), str(number)):
            return symbol

    return None


def show_result(message, text_class, background):
    """Show a colored message below the form."""
    result = document.getElementById("result")
    result.innerText = message
    result.classList.remove("d-none", "text-success", "text-danger")
    result.classList.add(text_class)
    result.style.backgroundColor = background


def check_element(event):
    """Read the user's input and display the matching element."""
    event.preventDefault()  # stops the form from reloading the page

    search = document.getElementById("element-input").value.strip()

    if not search:
        show_result("Please type an element first.", "text-danger", "#451d1d")
        return

    symbol = find_element(search)

    if symbol is None:
        show_result(f'"{search}" is not in the list.', "text-danger", "#451d1d")
    else:
        name, number, mass, category = elements[symbol]
        show_result(
            f"{name} ({symbol})\n"
            f"Atomic Number: {number}\n"
            f"Atomic Mass: {mass}\n"
            f"Category: {category}",
            "text-success",
            "#173b27",
        )