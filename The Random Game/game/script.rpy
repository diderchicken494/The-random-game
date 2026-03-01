# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Al Moretti")
define Zeil = Character("Shadowy Elites", color= "#E03B8B")
define c = Character("Ciro Terrence", color= "E04512")


# The game starts here.

label start:
    Zeil "It is the 1930’s…in the Federation of America." 
    Zeil "The discovery of a new, powerful element, Ununennium, in cities such as Chicago leads to a collaboration between fearful nations worried about the element's exploitation."
    Zeil "Diplomatic talks fail, destruction ensues."
    Zeil "Over several months, coordinated bombing campaigns decimated every major city; Chicago, and New York were reduced to rubble. Infrastructure was also destroyed, most died, but some survived."
    Zeil "Survivors move to vast underground cities developed by the shrew elites, as the wealthy occupy the opulent buildings suspended on the cavern's roof, powered by scraps of the element that are embedded within the walls."
    Zeil "The poor, meanwhile, live in the ramshackle buildings, scraps tossed down, and slum-like conditions await them as they become exploited by the rich."
    Zeil "Hello..."


label part1:
    Zeil "But wait, where are you?"
    show zeil delighted
    with dissolve
    Zeil "Oh!"
    show zeil angry
    Zeil "It's not like I was looking for you or anything."
    show extra normal at right
    with dissolve
    "Random Girl" "Tsundere..."
    hide extra normal
    with dissolve
    Zeil "Who was that..."


label scene1:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg main

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show zeil normal

    # These display lines of dialogue.

    e "Hi, My name is Al Moretti."
    e "Living in this underground city is not fun."
    e "Where should I go today?"
    "Select an option:" "What should Al Moretti do next?"

    menu:
        "Walk to the bar and get a drink!":
            $ location = "bar"
            jump bar
        "Go to the Arcade and play some games!":
            $ location = "arcade"
            jump arcade
    


label bar:
    if location == "bar":
        scene bg classroom
        with fade
        show zeil normal
        e "I'm going to go to the bar and sit down to rest."
        show zeil angry
        show extra normal at right
        with fade
        e "What? Who are you?"
        c "Names Ciro, you look like the perfect man to have a drink with and discuss business?"
        e "should I talk to him? What should I do next?"

        menu:
            "Talk to him and have a drink":
                jump ciro1
            "Ignore him and run away":
                jump ending
                
label ciro1:
    e "What kind of business?"
    c "Have you ever heard about the element Ununennium? Powers our lights and the rich hoards it."
    e "Never heard of it, and I don’t care really much about it."
    c "You can make a lot of riches off of this, and maybe even climb out of the slums!"
    "Select an option:" "What should Al Moretti say next?"
    menu:
        "What's the catch of this business?":
            jump whatcatch
        "I'm listening to you.":
            jump ilisten

label whatcatch:
    c "If you get caught, you’ll probably just die. The elites are heartless with their elements; they need it to control us."
    jump scene2

label ilisten:
    c "Pretty easy man, all you gotta do is steal some of that element from the rich, might be a little dangerous, but you’ll get rich in no time"
    e "You sure? Maybe..."
    c "Or you’ll just stay in the slums where you are and rot in here"
    jump scene2

label scene2:
    e "How do I steal this element? It seems pretty risky, so I'm not sure..."
    "Select an option:" "What should Al Moretti say next?"
    menu:
        "I’ll go, but I want 75 percent":
            jump sevenfive
        "I’ll go, but you lead the way":
            jump leadway

label sevenfive:
    c "75 percent?, you got to be on something if you want that much, but I’ll give you some credit, we’ll do 50/50."
    e "...Sure, I guess, 50/50’s still a lot."
    c "But remember, those who get too greedy, won’t get or live far..."

label leadway:
    c "No worries, follow me..."

label arcade:
        if location == "arcade":
            scene bg gym
            with fade
            show zeil sad
            e "I like going to the arcade! But who was that person I saw earlier..."
            e "It's very weird!"
            jump ending

label ending:
    hide extra normal
    scene bg room
    show zeil normal
    with fade
    e "It was nice knowing you. Let's figure out this mystery of this person!"

    # This ends the game.

    return
