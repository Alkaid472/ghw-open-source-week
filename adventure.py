# adventure.py
# A tiny choose-your-own-adventure game.
# Built with GitHub Copilot (Copilot Free chat) for MLH Global Hack Week: Open Source Week.

print("You wake in a forest. A cave glows to the east; a castle stands to the north.")
choice = input("Go to the (c)ave or the (n)orth castle? ").strip().lower()

if choice == "c":
    print("You find a sleeping dragon and tiptoe away. Ending: The Cautious Explorer")
elif choice == "n":
    print("The knight hands you a rusted key. Ending: The New Monarch")
else:
    print("You wander among the trees. Ending: Lost in the Woods")
