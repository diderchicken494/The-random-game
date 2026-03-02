# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Al Moretti", color = "#3BCBE0")
define n = Character("Shadowy Narrator", color= "#7B3BE0")
define c = Character("Ciro Terrence", color= "#E01235")
define s = Character("Servent", color= "#E04512")
define g = Character("Guard", color = "#45B012")
define k = Character("Guard Captain", color= "#E0C512")
define d = Character("Dealer", color= "#E038C9")
define m = Character("Smuggler", color= "#1526D9")
define l = Character("Gang Leader", color= "#E09023")

scene bg main

# The game starts here.

label start:
    n "It is the 1930’s…in the Federation of America." 
    n "The discovery of a new, powerful element, Ununennium, in cities such as Chicago leads to a collaboration between fearful nations worried about the element's exploitation."
    n "Diplomatic talks fail, destruction ensues."
    n "Over several months, coordinated bombing campaigns decimated every major city; Chicago, and New York were reduced to rubble. Infrastructure was also destroyed, most died, but some survived."
    n "Survivors move to vast underground cities developed by the shrew elites, as the wealthy occupy the opulent buildings suspended on the cavern's roof, powered by scraps of the element that are embedded within the walls."
    n "The poor, meanwhile, live in the ramshackle buildings, scraps tossed down, and slum-like conditions await them as they become exploited by the rich."
    n "Hello..."


label part1:
    n "But wait, who are you that just said Hello?"
    show al happy
    with dissolve
    n "Oh!"
    n "It's not like I was looking for you or anything."
    show cyro normal at right
    with dissolve
    "Random Man" "You are in danger..."
    hide cyro normal
    with dissolve
    show al mad
    n "Who was that...?"


label scene1:

    scene bg main
    show al happy
    with dissolve

    # These display lines of dialogue.

    e "Hi, My name is Al Moretti."
    e "Living in this underground city is not fun."
    e "This Cave System that we call a \"City\" is in shambles."
    e "Our society has been like this for years. It's like we are..."
    e "Beneath The Surface."
    e "Where should I go today?"
    n "Select an option: \n What should Al Moretti do next?"

    menu:
        "Walk to the bar and get a drink!":
            $ location = "bar"
            jump bar
        "Go to the Gambling den and play some games!":
            $ location = "casino"
            jump gamble
    


label bar:
    if location == "bar":
        show bg black
        hide al normal
        with fade
        n "The underground cavern of Chicago has yet to fall, dim lights still powered by traces of Ununennium glow weakly above the slums as the elites hang far above."
        scene bg bar
        with fade
        show al normal
        e "I'm going to go to the bar and sit down to rest."
        show al mad
        show cyro normal at right
        with fade
        e "What? Who are you?"
        c "Names Ciro, you look like the perfect man to have a drink with and discuss business?"
        e "Should I talk to him? What should I do next?"

        menu:
            "Talk to him and have a drink":
                jump ciro1
            "Ignore him and run away":
                $ location = "casino"
                jump ignore

label ignore:
    e "I’ll take my chances with a card tonight instead..."
    c "Not a wise choice, stay here instead?"
    e "I'm going to walk off... See you never again."
    jump gamble
                
label ciro1:
    e "What kind of business?"
    e "I’m not interested in any scams of yours."
    c "Have you ever heard about the element Ununennium? Powers our lights and the rich hoards it."
    e "Never heard of it, and I don’t care really much about it."
    c "You can make a lot of riches off of this, and maybe even climb out of the slums!"
    n "Select an option: \n What should Al Moretti say next?"
    menu:
        "What's the catch of this business?":
            jump whatcatch
        "I'm listening to you.":
            jump ilisten

label whatcatch:
    c "If you get caught, you’ll probably just die. The elites are heartless with their elements; they need it to control us."
    e "Seems a bit dangerous though, is it really worth risking my life in this quaint operation of yours?"
    c "Would you prefer to stay in the slums instead?..."
    jump scene2

label ilisten:
    c "Pretty easy man, all you gotta do is steal some of that element from the rich, might be a little dangerous, but you’ll get rich in no time"
    e "You sure? Maybe..."
    show cyro mad at right
    c "Or you’ll just stay in the slums where you are and rot in here"
    jump scene2

label scene2:
    e "How do I steal this element? It seems pretty risky, so I'm not sure..."
    n "Select an option: \n What should Al Moretti say next?"
    menu:
        "I’ll go, but I want 75 percent":
            jump sevenfive
        "I’ll go, but you lead the way":
            jump leadway

# Choice A
label sevenfive:
    n "As Al negotiates a lion's share, Ciro discontented reluctantly splits 50/50, and as a consequence will remember your ambition..."
    show cyro normal at right
    c "75 percent?, you got to be on something if you want that much, but I’ll give you some credit, we’ll do 50/50."
    show al happy
    e "...Sure, I guess, 50/50’s still a lot."
    c "But remember, those who get too greedy, won’t get or live far..."
    c "Now, do you consider yourself a quiet or bold person? The guards patrolling the shipment will strike fast and are deadly."
    n "Select an option: What should Al Moretti do next?"
    menu:
        "Go quietly and sneak the shipment away (Less Risky)":
            jump quiet
        "Go very LOUDLY on your Heist (VERY RISKY!)":
            jump loud

label quiet:
    e "If you want me to do this, we do it the clean way, no noise, no bodies."
    c "Well it’s your choice, your funeral if it fails, lets go then"
    n "The deep tunnels beneath the ruins of Chicago are older than the war. Rusted rails twist through the darkness and the faint blue glow of Ununennium dusts light it up barely"
    c "See that cart above? That’s what we came for, enough to light the slums for a week and enough to get us filthy rich!"
    c "The guards will rotate every around half an hour, but they’re lazy down here."
    e "We’ll move during their rotation then, when they don’t expect it."
    
    n "Al and Ciro slip through the maintenance tunnel beside the bridge. The ground is damp and every step echoes faintly against the cavern walls."
    n "A guard walks past without noticing them. They reach the crate."
    c "Look at that glow. Pure dust. This alone could change everything for us."
    e "Then grab it before someone realizes it is missing. We disappear the same way we came in."
    
    n "They pry the crate open just enough to take several sealed containers. The Ununennium glows softly inside"
    n "Moments later they vanish back into the tunnels, leaving the guards none the wiser."
    n "For the first time since the cities burned, Al feels something close to hope."

    jump end1
    

label end1:
    scene bg main
    show al happy
    show cyro happy at right
    n "The heist spreads through the underground like a rumor no one can prove."
    n "Lights begin appearing in places that were once dark. People whisper about a new supply of Ununennium moving quietly through the slums."
    n "Months later, Al and Ciro stand on a narrow metal balcony overlooking the cavern city."

    c "Remember that first crate we stole? Hard to believe that started all this."
    e "You had the plan. I had the nerve. Seems like a good combination."
    n "For now, the underground belongs to them."
    $ end = 1
    jump ending

label loud:
    scene bg main
    show al normal
    show cyro normal at right
    with fade
    c "This time the shipments passing through an old mining tunnel, the security is light but you’ll be dead before they can interrogate you." 
    c "You’ll be going in fast with me, guns blazing, in fast out fast"
    menu:
        "Attack the Guards!":
            jump attack
        "Don't attack them and be a wimp...":
            jump loser

label loser:
    scene bg classroom
    show zeil angry
    with fade
    c "WHY YOU ACT SO WEAK!? Jimmy you are failure. 67 67 67."
    c "Let's try this again."
    jump loud


# Choice B
label leadway:
    c "No worries, follow me..."
    jump loud

label attack:
    n "The warehouse bridge hangs high above the cavern floor, suspended by rusted steel supports." 
    n "Dim Ununennium lamps glow along the rail tracks, casting long shadows across the tunnel."
    n "Two elite guards stand beside a heavy crate stamped with the federation seal."
    n "Al studies them for a moment."

    c "Two guards, one crate. Quiet would have been easier."
    e "We’re past quiet. Just be ready to move when it starts."

    n "Al steps out from the tunnel entrance before either guard can react."
    n "The first guard reaches for his rifle, but Al tackles him before he can fire. The second guard shouts and draws a pistol as Ciro rushes forward."
    n "A shot echoes through the cavern."

    show guard normal at left
    g "INTRUDERS!"
    
    n "The sound bounces across the tunnels like thunder. Somewhere deeper in the cavern, alarm bells begin ringing."
    n "Ciro knocks the second guard down and kicks the pistol away."

    c "Well, subtlety is gone. Grab the crate!"
    e "We’re not carrying the whole thing. Take the dust and run."

    n "Al smashes the crate open with a metal bar. Inside, sealed glass vials glow with bright Ununennium dust."
    n "Ciro stuffs several containers into a satchel."
    n "Footsteps echo in the tunnels. More guards are coming."

    c "We’ve got maybe thirty seconds. Which way?"

    n "Alarm bells echo through the cavern tunnels. The sound of boots and shouted orders grows louder as elite guards flood the mining corridors."
    n "Al and Ciro burst onto the narrow warehouse bridge suspended over the cavern."
    n "Below them, the slums glow faintly under scattered Ununennium lights."

    e "This way leads straight into guard patrols. We should take the tunnels."
    c "No time. If we cross the bridge we can reach the freight elevators."

    n "Before Al can respond, Ciro runs forward across the metal bridge."
    n "Halfway across, elite guards appear from the opposite side."
    n "Rifles rise. Ciro stops in the middle of the bridge, surrounded."

    k "Drop the bag! You're finished."

    n "Ciro glances back toward Al. The satchel of Ununennium is still in Al’s hands."
    n "For a moment the entire cavern feels silent."

    e "Oh No! We are stuck. What should I do next?"
    n "Select an option: What should Al Moretti do next?"
    menu:
        "Help Ciro and be a good friend!":
            jump cirogood
        "Betray Ciro and stop being friends :(":
            jump cirobad

label cirogood:
    e "Not leaving you here. Move when I fire."

    n "Al charges forward, tackling one guard as gunfire erupts across the bridge. Ciro grabs a dropped rifle and the two of them force their way through the line."
    n "Moments later they disappear into a maintenance tunnel. The heist becomes legend in the slums."
    jump end1

label cirobad:
    e "(Al Thinks:) One man can disappear. Two men attract attention."
    
    n "Al backs slowly into the tunnel as the guards focus on Ciro. The last thing Al hears is shouting and gunfire echoing across the bridge."
    n "He escapes into the deeper tunnels with the satchel of Ununennium. Ciro never follows."
    hide cyro
    with dissolve
    jump aftermath

label aftermath:
    scene bg main
    show al normal
    with fade
    n "Months and months pass."
    n "With the stolen Ununennium, Al builds a quiet smuggling operation. Generators, lights, and power begin appearing in the slums under his control."
    n "Eventually Al moves into a high suspended residence once owned by a fallen elite family."
    n "The cavern stretches below his balcony like a city of shadows."
    n "For the first time in years, Al lives above the slums."

    show goon normal at left
    s "Sir, someone wishes to see you. He refuses to give a name."

    show shadow normal at right
    n "A shadowy figure stands in the hallway beyond the door. Should we open the door or kill him?"

    menu:
        "Let the shadowy figure in":
            jump letin
        "Just kill the shadowy figure":
            jump killhim

label letin:
    e "Fine. Send him inside. I’ll deal with it myself."

    n "The door opens slowly."
    hide shadow normal
    show cyro mad at right
    with fade
    n "Ciro steps out of the shadows."
    n "Before Al can react, ... the gun fires. Al dies."
    hide al
    with dissolve

    c "MUA HA HA HA HA! The elements are mine now!"
    $ end = 2
    jump ending

label killhim:
    e "No visitors tonight. Handle it."

    n "Guards drag the body away moments later."
    n "Later that night Al walks into the hallway and notices the dead man’s face beneath the sheet."
    hide shadow normal
    show cyro mad at right
    with fade
    n "It is Ciro."
    n "The realization sits heavy in the quiet hallway."
    hide cyro
    with dissolve
    $ end = 3
    jump ending


# GAMBLING SECTION

label gamble:
        if location == "casino":
            scene bg casino
            with fade
            show al normal
            e "I like going to the gamling place! But who was that person I saw earlier..."
            e "It's very weird!"

            n "The gambling den is louder than the bar. Cards slam against wooden tables while miners and smugglers argue over piles of chipped coins."
            n "Al sits down at a blackjack table as a group of elite guards drags a bleeding man through the room."
            show guard normal at left
            with fade
            n "A glowing vial falls from the man’s pocket."
            n "Ununennium dust."

            d "Eyes on your cards. The house doesn’t like distractions."

            n "Across the room, a group of smugglers watch the guards leave. One of them approaches Al."
            hide guard normal
            show goon normal at left
            with fade

            m "You saw that dust, didn’t you?"
            m "There's real money moving through these tunnels."

            e "There's smuggling going on here what should I do?"
            n "Select an option: What should Al Moretti do next?"
            menu:
                "Join the smuggling gang!":
                    jump smuggle
                "Stay and gamble at the den!":
                    jump stay

label smuggle:
    e "If there's profit in it, I'm listening. What’s the job?"

    n "Later that night the smugglers lead Al into an abandoned rail tunnel beneath the cavern."
    n "Wooden crates of stolen Ununennium sit stacked against the walls."
    n "The gang leader studies Al carefully."

    e "How much should I smuggle?"
    menu:
        "Take a small shipment.":
            e "Start small. No reason to draw attention."
            jump smuggle2
        "Steal as much as possible.":
            e "If we’re doing this, we do it big."
            e "One run could make us rich."
            jump smuggle2

label smuggle2:
    scene bg main
    show al normal
    show goon normal at left
    with fade
    n "Weeks pass and the smuggling operation grows."
    n "Generators begin lighting parts of the slums and the elites start noticing the missing shipments."
    n "Rumors spread that elite patrols are hunting whoever is stealing their Ununennium."

    l "They’re tightening security. We either slow down or push harder."

    e "This seems difficult. What should we do next?"
    menu:
        "Slow down operations":
            e "We survive longer if we stay careful. Let them cool off."
            jump smuggle3
        "Keep stealing aggressively":
            e "If we stop now we lose momentum. Take everything we can."
            jump smuggle3

label smuggle3:
    show guard normal at right
    with fade
    n "Elite soldiers begin raiding tunnels across the cavern."
    n "Several smugglers disappear overnight."
    n "The gang prepares for one final operation before the elites close every route."

    l "One more shipment. After that we disappear."

    e "This is getting very risky! What should I do next?"
    menu:
        "Help steal the shipment":
            jump smuggle4
        "Stay behind and manage the operation":
            n "While the gang attempts the final shipment, elite soldiers ambush the tunnels."
            n "They capture and execute the gang leader, believing he was the mastermind."
            n "They never realize Al was the one running the operation."
            n "Weeks later the smuggling network quietly rebuilds under new leadership."
            n "Al now controls the tunnels, the shipments, and the flow of Ununennium through the slums."
            n "Sometimes the smartest move in the underground is not to be the man holding the gun."
            n "It is to be the one nobody notices."
            $ end = 6
            jump ending

label smuggle4:
    e "One more job. Then we vanish."

    n "The final shipment draws too much attention."
    n "Elite soldiers surround the tunnels and cut off every escape route."
    n "Gunfire echoes through the cavern as the smuggling gang is wiped out."
    n "Al never sees the surface again."
    hide al
    with dissolve
    n "The elites reclaim the stolen Ununennium and the underground returns to darkness."
    $ end = 5
    jump ending


label stay:
    scene bg casino
    show al normal
    with fade
    e "I’ll stick with cards tonight. Less bullets that way."

    n "The cards come and go. Wins and losses blur together until the night fades into another dim cavern morning."
    n "Al leaves the gambling den with a few coins and nothing else."
    n "Days pass much like the one before. Work in the tunnels, cheap drinks at the bar, and long nights watching other men chase bigger risks."
    n "The smuggling gangs grow, the elites tighten their control, and the underground slowly changes."
    n "Al never becomes part of it."
    n "He survives, just another face in the endless slums beneath the cavern."
    $ end = 4
    jump ending

label ending:
    if end == 1:
        scene bg end1
        with fade
        play sound "getout.mp3"

    if end == 2:
        scene bg end2
        with fade
        play sound "getout.mp3"

    if end == 3:
        scene bg end3
        with fade
        play sound "getout.mp3"

    if end == 4:
        scene bg end4
        with fade
        play sound "getout.mp3"

    if end == 5:
        scene bg end5
        with fade
        play sound "getout.mp3"

    if end == 6:
        scene bg end6
        with fade
        play sound "getout.mp3"

    n "Thank you for playing this random game. Click anywhere to continue. GET OUT!"

    # This ends the game.

    return
