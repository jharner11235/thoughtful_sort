def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Sorts packages depending on mass and dimensions.

    Parameters:
        width: float
            The width of the package. Cannot be equal to or less than 0.
        height: float
            The height of the package. Cannot be equal to or less than 0.
        length: float
            The length of the package. Cannot be equal to or less than 0.
        mass: float
            The mass of the package. Cannot be equal to or less than 0.

    Returns:
        str
            One of: "STANDARD", "SPECIAL", "REJECTED"
    """
    # Check for logical values
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("A package's dimensions or mass cannot be less than or equal to 0.")

    # Implement defaults
    is_bulky, is_heavy = False, False

    # Check if bulky or heavy
    if width >= 150 or height >= 150 or length >= 150 or width * height * length >= 1_000_000:
        is_bulky = True
    if mass >= 20:
        is_heavy = True

    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"
