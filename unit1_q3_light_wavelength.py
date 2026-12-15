# Visible Light Wavelength to Colour
wavelength = int(input("Enter visible light wavelength in nanometres (380 - 750): "))

if 380 <= wavelength <= 381:
    print("Colour: Near-Ultraviolet / Violet")
elif 382 <= wavelength <= 449:
    print("Colour: Violet")
elif 452 <= wavelength <= 484:
    print("Colour: Blue")
elif 485 <= wavelength <= 499:
    print("Colour: Cyan")
elif 500 <= wavelength <= 564:
    print("Colour: Green")
elif 565 <= wavelength <= 589:
    print("Colour: Yellow")
elif 592 <= wavelength <= 624:
    print("Colour: Orange")
elif 625 <= wavelength <= 750:
    print("Colour: Red")
elif 380 <= wavelength <= 750:
    print("Wavelength falls in a transition range within the visible spectrum.")
else:
    print("Input is outside the visible light spectrum (380 - 750 nm).")
