# The Five Seals: complete walkthrough

This guide takes a new player from the first screen to the ending, in the order the game expects. It covers every room, every secret and every boss, with a map for each area.

**Contents**

1. [Before you start](#1-before-you-start)
2. [How the game works](#2-how-the-game-works)
3. [The world at a glance](#3-the-world-at-a-glance)
4. [Part 1: The Sanctum to the Ember Temple](#part-1-the-sanctum-to-the-ember-temple)
5. [Part 2: Ember Temple (Fire)](#part-2-ember-temple-fire)
6. [Part 3: Trial Cave (Fire Mastery)](#part-3-trial-cave-fire-mastery)
7. [Part 4: Stone Temple (Earth)](#part-4-stone-temple-earth)
8. [Part 5: The east and the Sky Spire (Wind)](#part-5-the-east-and-the-sky-spire-wind)
9. [Part 6: Tide Temple (Water)](#part-6-tide-temple-water)
10. [Part 7: The Loom and the Unweaver](#part-7-the-loom-and-the-unweaver)
11. [After the ending](#after-the-ending)
12. [Secrets and optional extras](#secrets-and-optional-extras)
13. [Reference tables](#reference-tables)
14. [Quirks worth knowing](#quirks-worth-knowing)
15. [How this guide was checked](#how-this-guide-was-checked)

**Reading the maps.** North is up. Yellow numbers are the steps in the text. Every map uses the same symbols:

![Map legend](maps/legend.png)

Illusory tiles are drawn with a pink outline and in the colours they show while the Veil is up. In play they look like ordinary rock, wall or water until you raise the Veil. Enemies are drawn where they start, and items are drawn even when the game hides them until a room is cleared.

Overworld screens are named by column and row, like a chessboard: `A1` is the far northwest, `F4` the far southeast. The screen and room names are this guide's own. The game only names the seven areas.

---

## 1. Before you start

**Files.** Play `dist/FiveSeals.nes` in an NES emulator such as MesenCE, or open `dist/web.html` in a browser.

**Controls**

| NES button | Browser keys | What it does |
|---|---|---|
| D-pad | Arrow keys or WASD | Move |
| B | Z or J | Staff strike. Free, short range |
| A | X or K | Cast the selected Art |
| SELECT | Shift | Switch to the next Art you know |
| START | Enter | Pause screen with maps and a hint. Also closes messages |

In the browser, click the game screen first so it receives your keys. A gamepad works too.

**Three things to know before you press Start**

- **NEW GAME erases your save at once.** There is one save slot and no confirmation. If CONTINUE is on the title screen and you choose NEW GAME, the old save is overwritten the moment play begins.
- **The game saves in only two situations:** when you walk into a room with a save point (the Sanctum and the first room of each of the five dungeons), and when you pick up a relic (tome, seal, heart vessel or sigil). Turning the game off anywhere else loses what you did since the last save.
- **Dying costs you nothing.** You return to the last save point with full life and mana, and you keep every door, shortcut and item from before you fell.

## 2. How the game works

### The screen

The top of the screen shows your **life** (hearts), your **mana** bar, the **Art** you have selected, the name of the area, and four marks that fill in as you break the temple seals. Beside the Art's name, Veil shows ON or OFF and Fire shows LV1 or LV2.

Your robe changes colour with the selected Art: purple for Veil, red for Fire, orange-brown for Earth, green for Wind and blue for Water. This matters in the last fight.

### Life

- You start with 3 hearts. The limit is 8.
- Most hits cost half a heart. Touching a boss costs a full heart.
- After a hit you flash and can't be hurt for about a second.
- Each temple seal and each heart vessel adds one heart and refills your life.
- Defeated enemies drop a small heart a quarter of the time. It restores one heart.
- **Save points do not heal you.** The only full refills are a seal, a heart vessel, dying, or choosing CONTINUE.

### Mana

- The bar holds 64 points. Arts cost 4 to 10 each (see [the Arts table](#the-arts)).
- Mana comes back on its own, slowly: an empty bar takes about half a minute to refill.
- **Mana does not come back while the Veil is up.**
- Defeated enemies drop a mana orb a quarter of the time. It restores a quarter of the bar.
- Drops vanish after about eight seconds.
- The staff is free, so you can never be stuck without an attack.

### The Veil

You know the Veil from the start, and the whole game is built around it.

- Select Veil and press A to raise it. Press A again, with Veil still selected, to drop it.
- It costs 4 mana to raise and then drains the bar. A full bar lasts about 8 seconds (16 with Veil Mastery).
- **The Veil stays up when you switch Arts.** Raise it, press SELECT to choose Fire, and you can shoot while it is up. To drop it you must switch back to Veil and press A, or let the mana run out.
- While it is up:
  - illusory rocks, walls and bridges show their true colours and you can walk through or across them;
  - your Fire, Earth and Water shots pass through illusory walls too;
  - shades become visible and can be hit;
  - stalkers lose track of you and wander.
- If the mana runs out while you are standing inside an illusory wall, the Veil stays up until you step out. You can't get stuck in one.

### Rooms, doors and puzzles

- **Statues** (pale stone tablets) give a hint when you walk into them.
- **Shut doors** open in one of three ways: defeat every enemy in the room, light every brazier in the room, or solve a different room nearby. When that happens you'll read "Somewhere nearby, a great door grinds open."
- **Braziers go out if you leave before lighting all of them.** Light every brazier in a room in one visit. The same goes for clearing a room of enemies.
- Once a door is open it stays open.
- **Enemies return** every time you re-enter a screen.
- **Cleared obstacles stay cleared.** A burned bramble, broken wall, filled pit or quenched flame is gone for good and is saved with your game.
- Shots, yours and theirs, fly over water, lava, pits and chasms. **Enemy shots also pass through walls**, so a wall is no cover.
- You can walk out of a boss room at any time. The boss will be back at full health when you return.

### Getting around

There is no fast travel. The pause screen (START) shows:

- a map of every overworld screen you have visited, and of the dungeon you are in. Screens with an entrance, and boss rooms, are red. A blinking figure marks where you are;
- the Arts you know and the seals you have broken;
- a two-line hint for your next goal.

### Enemies

| Enemy | Looks like | Life | Behaviour | Tip |
|---|---|---|---|---|
| Blob | Blue slime | 2 | Wanders slowly | Two staff hits |
| Stalker | Pale walking figure | 3 | Walks straight at you | Raise the Veil and it forgets you |
| Shade | Ghost that flickers | 2 | Drifts at you through walls | Can only be hit while the Veil is up |
| Bat | Blue bat | 1 | Flies in diagonal zigzags over everything | One hit of anything |
| Eye turret | White block with an eye | 3 | Never moves. Fires at you about every 2 seconds | Kill it first, or keep moving |

The staff does 1 damage, so the "Life" column is also the number of staff hits. The staff cannot hurt bosses.

### The Arts

| Art | Found in | Mana | In a fight | In the world |
|---|---|---|---|---|
| Veil | You start with it | 4, then drains | Reveals shades, confuses stalkers | Opens illusory rocks, walls and bridges |
| Fire | Ember Temple | 8 (6 with mastery) | Fast bolt, 1 damage (2 with mastery), reaches 6 tiles (8½ with mastery) | Burns brambles, lights braziers |
| Earth | Stone Temple | 10 | Slow boulder, 2 damage, reaches 10 tiles. One at a time | Breaks cracked rock and brick, fills pits |
| Wind | Sky Spire | 8 | A dash of 3½ tiles. You can't be hurt during it, and it damages what you pass through | Crosses pits and chasms |
| Water | Tide Temple | 8 | Wide wave, 2 damage, reaches about 4 tiles | Puts out walls of flame |

You can have two shots in the air at once, but only one boulder. A shot that hits a boss it can't hurt is wasted, with a "tink" sound.

A dash that would end over a pit keeps going until it finds floor. If a wall stops it while you are still over the pit, you are put back where you started and lose half a heart. This can't kill you.

## 3. The world at a glance

![The whole overworld](maps/world.png)

| Marker | Place | When |
|---|---|---|
| 1 | The Sanctum: where you start, and a save point | Start |
| H | Heart vessel on the Hidden Isle | Any time. Needs only the Veil |
| 2 | Illusory rocks, the way to the Ember Temple | Part 1 |
| 3 | Ember Temple: Fire | Part 2 |
| 4 | Trial Cave: Fire Mastery (optional) | Part 3. Needs Fire |
| 5 | Stone Temple: Earth | Part 4. Needs Fire |
| 6 | Cracked rocks, the only way east | Part 5. Needs Earth |
| 7 | Sky Spire: Wind | Part 5. Needs Earth |
| 8 | Tide Temple: Water | Part 6. Needs Wind |
| 9 | The seal stone, which becomes the stair to the Loom | Part 7. Needs all four seals |

**The order is fixed.** Each temple is locked behind the Art from the one before: Fire burns the way to the Stone Temple, Earth breaks into the east and into the Sky Spire, Wind crosses to the Tide Temple, and the four seals open the Loom.

**Every dungeon follows the same pattern:**

1. Get out of the first room.
2. Find the tome in the northwest corner and learn the new Art.
3. Use it to reach the brazier vault in the northeast corner, and light every brazier there.
4. That opens the door to the boss in the middle of the north side.

---

## Part 1: The Sanctum to the Ember Temple

![West half of the overworld](maps/vale_west.png)

You begin in **the Sanctum (B3)** knowing only the Veil. The statue beside you **(1)** repeats the opening message. The round seal stone in the courtyard **(16)** does nothing yet.

1. **Go to Bramble Pass (D2).** Leave the Sanctum by the north road to the Crossroads (B2), then follow the road east through the Ruins (C2). The statue in the Ruins **(2)** tells you the Ember Temple is east and that a trial lies west "for those who bear the flame".
2. **Optional, and worth it now: the Hidden Isle heart.** From Bramble Pass go south twice, through Lake Road (D3) to the Hidden Isle (D4). The statue **(4)** says the lake keeps a secret path.
   - Stand on the grass at the west end of the water, level with the small island. Raise the Veil. Three tiles of water turn into a plank bridge **(5)**.
   - Cross east, step down onto the island and take the **heart vessel (6)**. You now have 4 hearts.
   - A shade drifts around this screen. With the Veil up you can hit it with the staff.
   - Raise the Veil again to cross back, then return north to Bramble Pass.
3. **Read the statue in Bramble Pass (3).** "The stone to the north is a lie."
4. **Walk through the illusory rocks (7).** Stand on the path at the top of the screen, raise the Veil, and walk north through the two rune-marked rocks. Drop the Veil on the other side to save mana.
5. **Enter the Ember Temple (8).** Follow the path north across Ember Gate (D1) into the doorway in the wall.

The brambles in the corners of Bramble Pass are scenery. The cracked rocks on its east edge **(15)** are for later.

## Part 2: Ember Temple (Fire)

![Ember Temple](maps/ember.png)

You arrive in the **Entrance**, which is a save point. The north door is shut and the two braziers beside it are cold. You can't light them yet.

**Get the Tome of Fire**

1. Take the **west door** into the **Guard room**. Defeat all four blobs with the staff. The north door opens **(1)**.
2. Go north into the **Shade maze**. It is three corridors separated by two walls, and each wall has an illusory section **(2)**:
   - from the bottom corridor, go to the **left**, raise the Veil, and walk up through the wall;
   - in the middle corridor, go to the **right** and walk up through the wall there;
   - in the top corridor, head for the door in the middle of the north wall.

   Two shades hunt you here. They pass through walls, and you can only hit them while the Veil is up.
3. In the **Tome of Fire** room, defeat the two stalkers and the blob. The **tome (3)** appears in the middle of the room. Take it. You now know **Fire**, and the game saves.

**Open the way to the boss**

4. Go back through the maze and the Guard room to the Entrance.
5. **Light both Entrance braziers (4)** with Fire. Stand in line with each one and shoot. The north door opens.
6. Go north into the **Lava hall**. Its own north door is shut. A pool of lava surrounds the east door.
7. **Cross the illusory bridge (5).** Stand just west of the lava, level with the east door. Raise the Veil and one lava tile becomes a bridge. Walk east across it and out through the east door.
8. In the **Bramble court**, ignore the bramble ring in the middle. Walk up the west side of the room to the top, then east along the top row until brambles block you. **Burn one bramble (6)** and go through the north door behind it.
9. In the **Brazier vault**, light all four braziers **(7)**:
   - the two lower ones are in the open;
   - the two in the top corners are boxed in by illusory wall. **Raise the Veil, press SELECT until Fire is chosen, and shoot along the top row.** The bolt passes straight through the illusory wall. Without the Veil it stops.
   - Light all four before you leave, or they go out.

   You'll read that a great door has opened.
10. Return the way you came: south to the Bramble court, west door, back across the illusory bridge. The Lava hall's **north door (8)** is now open.

**Another way round (A).** The Entrance's east door is open from the start, but a bramble just inside it blocks the way until you have Fire. Step into the doorway, burn it, and you are in the **Lava cells**, whose north door leads up into the Bramble court. This route needs neither the Entrance braziers nor the illusory bridge, and once the bramble is gone it is the quickest way back to the vault.

**Before the boss.** The Gale Warden takes 10 hits from basic Fire, which is more than one bar of mana. If you'd like an easier fight, leave now and do [Part 3](#part-3-trial-cave-fire-mastery) first. Fire Mastery halves the fight to 5 hits.

**Boss: the Gale Warden (9)**

| | |
|---|---|
| Weak to | Fire only |
| Life | 10 hits (5 with Fire Mastery) |
| Moves | Bounces diagonally around the room, faster at half health |
| Attack | Three shots in a fan, aimed at you, about every 2 seconds |

- Keep your distance and shoot when it lines up with you. Touching it costs a full heart.
- Step between the shots of the fan, or to one side of it.
- When your mana falls below about two thirds of the bar, each hit you land makes a mana orb appear at the bottom centre of the room. Grab it.
- If you run dry, keep dodging. Mana returns on its own.

When it falls, the **Ember Seal** appears. Taking it adds a heart, refills your life and saves the game.

Walk out the way you came in: south through the Lava hall to the Entrance, and down the stairs.

## Part 3: Trial Cave (Fire Mastery)

Optional, but it makes the rest of the game easier. You need Fire.

1. Go to **Trial Grove (A3)**, the screen directly west of the Sanctum.
2. A cave sits inside a clump of trees and brambles. Walk to the bramble on its **south** side **(9 on the west map)**, face north and burn it. Walk north into the cave **(10)**.

![Trial Cave](maps/trial.png)

3. Defeat everything: two blobs, two stalkers and a shade. **Raise the Veil to hit the shade.** With the Veil up, the stalkers also stop chasing you.
4. The **Flame Sigil (1)** appears in the middle. It gives **Fire Mastery**: bolts do double damage, cost 6 mana instead of 8, and fly faster and farther.
5. Leave by the stairs at the bottom **(2)**.

If you leave before clearing the room, the enemies all come back. The statue in the corner repeats the room's rule.

## Part 4: Stone Temple (Earth)

**Getting there.** The temple is in the **Old Wood (A1)**, the far northwest. From Trial Grove go north twice, past Still Lake (A2), where a statue **(11 on the west map)** explains mana. From the Sanctum, go north twice to North Glade (B1), then west.

The statue in the Old Wood **(12)** says stone sleeps behind the brambles. The cave **(14)** is fenced in by three of them **(13)**. Stand below the lowest one, face north, burn it, and walk north into the cave.

![Stone Temple](maps/stone.png)

**Open the first door and grab the heart**

1. In the **Entrance** (a save point), **light both braziers (1)**. The north door opens.
2. **Optional: the Heart vault.** Take the east door first. The room looks empty apart from two shades and a blob, but its east end is a box of illusory wall. Stand beside it **(2)**, raise the Veil and walk in for a **heart vessel**.

**Get the Tome of Earth**

3. Go north from the Entrance into the **Pit hall**. Pits fence off its east side. Take the **west door**.
4. In the **Eye room**, defeat the two eye turrets in the corners and the two stalkers. The north door opens **(3)**.
5. In the **Tome of Earth** room, defeat the two blobs and the bat. Take the **tome (4)**. You now know **Earth**.

**Reach the boss**

6. Return to the Pit hall. Stand beside the pit, level with the east door **(5)**, face east and cast Earth. The boulder fills one pit tile. Cross it and leave by the east door.
7. In the **Cracked gallery**, a cracked wall runs the whole width of the room. Stand below it in the middle **(6)**, face north and cast Earth. Walk through the gap and out the north door.
8. In the **Pit ring**, the pits in the middle are only an obstacle. Walk up the **west side** of the room to the tile just inside the west door. A single cracked brick blocks the door **(7)**. Stand directly east of it, face west, cast Earth, and go through.

**Boss: the Mire Serpent (8)**

| | |
|---|---|
| Weak to | Earth only |
| Life | 5 boulders |
| Moves | Slides slowly towards you, twice as fast at half health |
| Attack | Four shots outwards in a cross or an X, plus one aimed at you, about every 2½ seconds |

- It comes to you, so line up, cast, and step away. Boulders are slow, so cast from close range.
- You can only have one boulder out at a time.
- Five boulders cost 50 of your 64 mana. Don't waste casts.

Take the **Stone Seal**, then walk back out through the Pit ring, the Cracked gallery and the Pit hall.

## Part 5: The east and the Sky Spire (Wind)

**Break into the east.** Go back to **Bramble Pass (D2)**. On its east edge are three cracked rocks **(15 on the west map)**. Stand beside them, face east and cast Earth. Walk through into the eastern half of the vale.

![East half of the overworld](maps/vale_east.png)

Bats and eye turrets appear out here. The statue in **East Fork (E2)** **(1)** says the Sky Spire is north and the Tide Temple south. You can't enter the Tide Temple yet.

1. From East Fork go east to East Road (F2), then follow the road north to **Spire Gate (F1)**.
2. The statue **(2)** says the door is sealed behind cracked stone. Stand below the three cracked rocks **(3)**, face north, cast Earth, and walk up into the cave **(4)**.

![Sky Spire](maps/sky.png)

**Get the Tome of Wind**

1. In the **Entrance** (a save point), defeat the three bats. The north door opens **(1)**.
2. In the **Chasm hall**, a chasm two tiles wide cuts the room in half. Earth can't fill a chasm. Take the **west door (2)**.
3. In the **Pit gallery** **(3)**, a pit runs the width of the room, with two braziers beyond it:
   - stand below each brazier, face north and shoot Fire. The bolt flies over the pit and lights it;
   - when both are lit the north door opens;
   - stand below the pit in the middle of the room, face north, and cast Earth to fill one tile. Cross and go north.
4. In the **Tome of Wind** room, defeat the two stalkers, the bat and the eye turret. Take the **tome (4)**. You now know **Wind**.

**Reach the boss**

5. Return to the Chasm hall. Stand anywhere below the chasm **(5)**, face north and press A to **dash across**.
6. On the upper ledge, take the **east door (6)**.
7. In the **East landing**, the north door sits at the end of a short corridor with a chasm at its mouth. Walk down and around to stand directly **below** that chasm **(7)**, face north and dash. You land in the corridor. Walk north.
8. In the **Brazier vault**, light all four braziers **(8)**:
   - the two in the top corners sit behind chasm. Stand on the top row, near the middle, and shoot Fire west, then east. The bolt flies over;
   - the two in the middle are each boxed in by illusory wall. Stand between the two boxes, **raise the Veil, switch to Fire**, and shoot west, then east.
9. Go back south. You arrive in the corridor, so **dash south** over the chasm. Leave by the west door, which is on the upper row.
10. Back on the Chasm hall's upper ledge, the **north door (9)** is open.

**Boss: the Stone Colossus (10)**

| | |
|---|---|
| Weak to | Wind only: dash through it |
| Life | 6 dashes |
| Moves | Stands still, then charges at where you are and hits the wall, where it is stunned for about a second |
| Attack | One aimed shot about every 1⅓ seconds. The charge itself costs a full heart |

- **You can't be hurt while dashing**, so dash straight through it. You don't need to wait for it to be stunned, though that is the safest moment.
- After each hit it flashes and can't be damaged for half a second. Dash through, turn, wait a beat, dash back.
- At half health it charges faster and rests less.

Take the **Gale Seal**. To leave, dash south across the Chasm hall.

## Part 6: Tide Temple (Water)

**Getting there.** From Spire Gate follow the road south all the way: East Road (F2), Shore Road (F3), **Tide Gate (F4)**.

The stairs **(7 on the east map)** sit inside a square of chasm **(6)**. Walk down to just above the ring, face south and dash. You land on the stairs.

> **Coming back out later:** you appear just south of the stairs. Dash **south, east or west** to leave the ring. Dashing north carries you over the stairs and straight back into the temple.

![Tide Temple](maps/tide.png)

**Get the Tome of Water**

1. In the **Entrance** (a save point), defeat the two blobs and the eye turret. The north door opens **(1)**.
2. In the **Flame hall**, a wall of flame cuts off the east door. Take the **west door (2)**.
3. In the **Chasm gallery**, dash north over the chasm **(3)** and go through the north door.
4. In the **Tome of Water** room, defeat the two stalkers, the eye turret and the bat. Take the **tome (4)**. You now know **Water**.

**Reach the boss**

5. Return to the Flame hall. Stand beside the flame wall, level with the east door **(5)**, face east and cast Water. One tile of flame goes out. Walk through and out the east door.
6. In the **Flooded hall**, water fills the north half of the room. Stand below the water, in line with the left half of the north door. Raise the Veil and an **illusory bridge (6)** appears, one tile wide and three long. Cross it north and go through the door.
7. In the **Brazier vault**, light all four braziers **(7)**:
   - the two in the middle are in the open;
   - the two in the top corners are boxed in by flame, and flame stops Fire. Stand on the top row, cast **Water** along it to put out one flame, then cast **Fire** along the same line.
8. Go back south, raise the Veil to re-cross the bridge, and return to the Flame hall through the gap you made. The **north door (8)** is open.

**Boss: the Cinder Drake (9)**

| | |
|---|---|
| Weak to | Water only |
| Life | 6 waves |
| Moves | Bounces diagonally, faster than the Gale Warden, and faster again at half health |
| Attack | Five shots in a wide fan, about every 1½ seconds, then every second |

- The wave only reaches about four tiles, so you have to get fairly close. Cast as it comes towards you, then move off its line.
- The fan is wide. Dodge by moving a long way to one side, or by dashing through the shots with Wind: you can't be hurt mid-dash.
- Six waves cost 48 mana. Pick up the orbs that appear at the bottom of the room.

Take the **Tide Seal**. All four diamonds at the top of the screen are now lit.

## Part 7: The Loom and the Unweaver

**Getting there.** Walk back to **the Sanctum (B3)**: leave the Tide Gate ring by dashing south or sideways, go north to East Road (F2), west through East Fork (E2) and the gap in Bramble Pass (D2), on through the Ruins (C2) to the Crossroads (B2), and south.

As you enter the Sanctum you're told the four seals are broken. The seal stone in the courtyard **(16 on the west map)** has become a stair. Walk onto it from the east.

![The Loom](maps/loom.png)

The **Entrance** is a save point. The illusory pillars here and in the next room are decoration. The north door is already open.

The **Pillar hall** has three ways on: west to an optional upgrade, east to the puzzle that opens the boss door, and north to the boss.

**Optional but strongly recommended: Veil Mastery (west)**

1. Take the west door into the **West gallery (1)**. A cracked wall with a pit in its middle splits the room. Get past it any way you like: dash north over the pit, or break the wall or fill the pit with Earth.
2. On the far side, shoot Fire west along the brazier row, then east. Both braziers light and the north door opens.
3. In the **Veil Mastery** room, defeat the two stalkers, the eye turret and the shade (Veil up for the shade). Take the **Veil Sigil (2)**. The Veil now drains at half the rate.

**Open the boss door (east)**

4. Back in the Pillar hall, take the east door into the **East gallery**. Dash north over the chasm **(3)**.
5. Flame blocks the corridor to the north door **(4)**. Face north, cast Water, and go through.
6. In the **Brazier vault**, each of the three braziers **(5)** needs a different Art before Fire can reach it:
   - **top left**, behind illusory wall: raise the Veil, then shoot Fire west along the top row;
   - **top right**, behind flame: cast Water east along the top row, then Fire;
   - **middle**, inside a ring of cracked brick: break one brick with Earth, then shoot Fire through the gap.
7. Return south (dash back over the chasm) to the Pillar hall. The **north door (6)** is open.

Before going in, walk back to the Entrance to save, and let your mana refill with the Veil down.

**Final boss: the Unweaver (7)**

| | |
|---|---|
| Weak to | The Art that matches its current colour, and **only while your Veil is up** |
| Life | 6 hits from Earth, Water or mastered Fire. 12 from Wind or basic Fire |
| Moves | Stands still for about 2½ seconds (under 2 at half health), vanishes for a moment, and reappears in a random corner, sometimes the same one |
| Attack | Four shots outwards plus one aimed at you, each time it reappears and again every 1½ to 2 seconds |

How the fight works:

- **Without the Veil you can't hurt it,** and your shots pass straight through. Raise the Veil first.
- Its colour tells you what hurts it: **red is Fire, orange-brown is Earth, green is Wind, blue is Water.** These are the same colours your own robe turns. **Press SELECT until your robe matches the Unweaver.**
- Every time it reappears it picks a new colour at random. The colour it starts with (red) lasts only a second.
- While it is gone it can't hurt you and you can't hurt it.
- The Veil drains mana and stops it coming back, and every cast costs more. This fight is a race against your mana bar:
  - with Veil Mastery you get about twice as long;
  - when your mana is below about two thirds, each hit you land makes a mana orb appear at the bottom centre of the room;
  - if you run out, the Veil drops by itself. Back off, dodge, let the bar refill, and raise it again.
- Green (Wind) means dashing through it, which also keeps you safe from its shots.
- At half health it moves on sooner and fires more often.

A rhythm that works: stand near the middle of the room, watch which corner it appears in and what colour it is, press SELECT to match, hit it once, and get ready for the next corner.

When it falls, the **Veil Seal** appears. Touch it for the ending.

## After the ending

You return to the title screen. **CONTINUE** puts you back at your last save point with everything you earned, and the Unweaver is waiting again, so you can replay the final fight and ending as often as you like. Everything else in the world stays as you left it.

## Secrets and optional extras

| Secret | Where | What you need | Reward |
|---|---|---|---|
| Hidden Isle heart | Hidden Isle (D4), across an illusory bridge on the lake | Veil | Heart vessel |
| Stone Temple heart | Heart vault, east of the Stone Temple entrance, behind illusory wall | Veil (and Fire to reach the temple) | Heart vessel |
| Trial Cave | Trial Grove (A3), behind a bramble | Fire, and the Veil for the shade inside | Fire Mastery |
| Veil Mastery | West wing of the Loom | Earth or Wind, Fire, and the Veil | Veil drains half as fast |
| Ember Temple shortcut | Bramble at the west door of the Lava cells | Fire | A short loop from the Entrance to the Bramble court |

Smaller things that are easy to miss:

- **Fire, Earth and Water shots pass through illusory walls while the Veil is up.** Several brazier puzzles depend on it, and no statue tells you.
- **Your shots cross pits, chasms, water and lava.** You can light a brazier you can't reach.
- **The Veil makes stalkers lose you.** It is a cheap escape in a crowded room.
- **You can't be hurt while dashing,** including by boss shots.
- **Your robe is a colour key** for the final boss.
- **You already have the Hidden Isle heart's key at the start.** It can be your very first stop.
- **Braziers and room clears reset if you leave early**, but opened doors, cleared obstacles and collected items never do.

**Easter eggs.** I read all of the game's code, text and art looking for cheat codes, hidden rooms, secret button combinations and developer messages, and there are none. The secrets above are everything the game hides.

## Reference tables

### Checklist, in order

| # | Item | Place |
|---|---|---|
| 1 | Heart vessel (optional) | Hidden Isle (D4) |
| 2 | Tome of Fire | Ember Temple, northwest room |
| 3 | Fire Mastery (optional) | Trial Cave (A3) |
| 4 | Ember Seal | Ember Temple, Gale Warden |
| 5 | Heart vessel (optional) | Stone Temple, Heart vault |
| 6 | Tome of Earth | Stone Temple, northwest room |
| 7 | Stone Seal | Stone Temple, Mire Serpent |
| 8 | Tome of Wind | Sky Spire, northwest room |
| 9 | Gale Seal | Sky Spire, Stone Colossus |
| 10 | Tome of Water | Tide Temple, northwest room |
| 11 | Tide Seal | Tide Temple, Cinder Drake |
| 12 | Veil Mastery (optional) | The Loom, northwest room |
| 13 | Veil Seal | The Loom, the Unweaver |

### Bosses

| Boss | Dungeon | Weak to | Hits | Mana for the fight |
|---|---|---|---|---|
| Gale Warden | Ember Temple | Fire | 10 (5 with mastery) | 80 (30 with mastery) |
| Mire Serpent | Stone Temple | Earth | 5 | 50 |
| Stone Colossus | Sky Spire | Wind | 6 | 48 |
| Cinder Drake | Tide Temple | Water | 6 | 48 |
| Unweaver | The Loom | Matches its colour, Veil up | 6 to 12 | Varies, plus the Veil's drain |

A full bar is 64 mana. Bosses can't be damaged for half a second after each hit, and the staff never hurts them.

### What blocks you, and what clears it

| Obstacle | Cleared by | Stays cleared? |
|---|---|---|
| Illusory rock, wall or bridge | Veil, while it is up | No. It is solid again when the Veil drops |
| Bramble | Fire | Yes |
| Cold brazier | Fire | Only once every brazier in the room is lit |
| Cracked rock or brick | Earth | Yes |
| Pit (pale rim) | Earth fills it, Wind crosses it | Yes, if filled |
| Chasm (black) | Wind crosses it. Earth does nothing | No |
| Wall of flame | Water | Yes |
| Water and lava | Nothing. Look for an illusory bridge | |

### Hints on the pause screen

The pause screen always shows one of these nine hints, based on what you have:

| You still need | Hint |
|---|---|
| Fire | The Ember Temple lies north-east, past the veiled rocks. |
| Ember Seal | Defeat the Gale Warden in the Ember Temple. Use Fire. |
| Earth | Burn a path to the Stone Temple in the Old Wood (NW). |
| Stone Seal | Strike the Mire Serpent with the Art of Earth. |
| Wind | Break the cracked rocks east of Bramble Pass. Go north. |
| Gale Seal | Dash into the Stone Colossus to topple it. |
| Water | Dash across the southeast chasm to the Tide Temple. |
| Tide Seal | Quench the Cinder Drake with the Art of Water. |
| Nothing | Return to the Sanctum. The Loom waits beneath it. |

## Quirks worth knowing

These are things the game does that a player might not expect.

- **One heart upgrade is wasted.** You start with 3 hearts and there are six upgrades (four seals and two vessels), but the limit is 8. Whichever you collect last only refills your life.
- **NEW GAME overwrites the save without asking.**
- **Save points don't heal.** Dying does, and it has no penalty, so falling in battle is sometimes the quickest way to refill.
- **Enemy shots pass through walls.**
- **The Veil can only be dropped with Veil selected.** If you raised it and then switched Art, pressing A casts that Art.
- **Nothing in the Sanctum hints at the Loom** until all four seals are broken. The seal stone is just a solid block until then.
- **Statues repeat the message you saw on first entering a screen.** If you skipped one, walk into the statue.
- **The pause hint never changes after the fourth seal.** It still points you to the Sanctum while you are inside the Loom.
- **Leaving the Tide Temple and dashing north** takes you straight back in.

## How this guide was checked

Nobody has played this route on a controller from start to finish yet. What was checked instead:

- **The order.** A solver walked the map data tile by tile with every door locked until its room was solved. Each of the 43 steps on the route was reachable with exactly the Arts you'd have at that point, and each locked door stayed locked until its condition was met.
- **The walking routes.** Each route in the text ("Sanctum, north to the Crossroads, east through the Ruins...") was checked against the map data screen by screen, 25 routes in all, along with 4 that should be blocked without the right Art.
- **The instructions.** 27 of the specific directions in this guide ("stand here, face north, cast Earth, walk through") were replayed in the real game with real button presses, starting from the room in question. All 27 worked as written.
- **The brazier puzzles.** All six brazier rooms that open a door were solved in the real game in a single visit, casting exactly what this guide says, and the door each one opens was confirmed open.
- **The mechanics.** 19 more behaviours the guide relies on were tested in the real game, such as Fire passing through illusory wall only while the Veil is up, Fire crossing a pit to light a brazier, and NEW GAME overwriting the save.
- **The numbers** (life, damage, mana costs, timings) come from the game's source code. Timings assume 60 frames a second.

Boss fights were not played through by hand, so the tactics are derived from how each boss is programmed, not from experience.

The maps are drawn from the game's own data by `tools/maps.py`. Run it again after changing the world to keep them current.
