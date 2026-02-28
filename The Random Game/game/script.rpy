# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define Zeil = Character("Zeil", color= "#E03B8B")


# The game starts here.

label start:
    Zeil "During a video tutorial..."
    Zeil "Hi! This is Zeil."
    Zeil "I started \"Zeil learnings\" recently to share my game-making knowledge."

label sprites:
    Zeil "But wait, where are you?"
    show zeil delighted
    Zeil "Oh!"
    show zeil angry
    Zeil "It's not like I was looking for you or anything."
    show extra normal at right
    "Random Girl" "Tsundere..."
    hide extra normal
    Zeil "..."


label start2:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show zeil normal

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."
    e "Once you add a story, pictures, and music, you can release it to the world!"

    menu:
        "Let's go to the cafe!":
            $ location = "cafe"
            jump cafe
        "Let's go to the park!":
            $ location = "park"
            jump park
    


label cafe:
        if location == "cafe":
            scene bg classroom
            with fade
            show zeil angry
            e "Mm, this coffee is great!"

label park:
        if location == "park":
            scene bg room
            show zeil sad
            e "The weather is beautiful!"

            # This ends the game.

            return