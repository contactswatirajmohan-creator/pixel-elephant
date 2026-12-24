# Pixel elephant

A small pixel elephant that lives on your Mac desktop, behind your windows.

## What it does so far

- Stands, breathes, blinks and flicks an ear
- Goes for short strolls around wherever you put it
- Sits down to look at you, and naps
- Dangles its legs when you pick it up
- Talks in silent speech bubbles, and shares a fact or a book every two hours
- Keeps a diary, so it remembers its spot, what it has told you, and how long you were gone
- Introduces itself, and asks your name, goals and habits
- Double click for your habits: tick them off, look back at your week, and it reacts
- Has a map of your month: goals are places, steps are stones on the road, and the fog lifts as you go
- Helps you pick what matters this week, and what to do today
- Goes on an adventure after a really good week, and brings home a souvenir for the shelf
- Offers one small brave thing a day. Do it, and a door opens in the sky on your map
- Keeps a luck log: good things that happened, next to the doors you'd opened before them
- Has a life of his own, with a new episode most days
- Fetches ten world headlines from BBC News once a day, and then stops
- Shows every day as a picture that evolves as you tick. Each month has its own story: computers,
  elephants, flight, light, a star that turns into a black hole, and seven more
- Speaks up once when a task has a time, such as "call the bank 3pm"
- Lets you tick yesterday's habits late, because everybody forgets
- Lets you look back at any day, week or month, with the time you did things
- Sets off fireworks when you finish today's tasks, and sends you a postcard
- Has a world with eight places. Good habits and finished days earn the lanterns that open them
- Tells you a mystery, one page at a time, as you finish steps and tick habits
- Sits with you while you work, with its own tiny paperwork
- Can open by itself when you log in (right click to switch it on or off)
- Hops in front of your windows when you click "Find my elephant" in the Dock

## Run it

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python elephant.py
```

To make the Dock icon, run `.venv/bin/python make_app.py`, then drag `Find my elephant` into your Dock.

Drag it to move it. Right click for a menu. Click a fact to look it up on Wikipedia.

## The files

- `elephant.py`: how it behaves
- `elephant_art.py`: the pictures, one letter per pixel
- `lines.py`: everything it says, easy to edit
- `bubble.py`: the speech bubble
- `diary.py`: what it remembers, and the time away
- `meeting.py`: the window where you introduce yourselves
- `about_you.py`: keeps your answers
- `habits.py`: the rules for ticking off habits
- `habit_list.py`: how the habit list looks
- `scrolling.py`: a box for lists that are longer than the space they have
- `goals.py`: the rules for goals and steps
- `week.py`: the rules for planning your week
- `light.py`: the colours of the land by day, at sunset and at night
- `fact_cards.py`: a question and the point for every fact in the park
- `chain.py`: what belongs to what: life, year, month, week, day
- `chain_pages.py`: all your goals on one tree, and "What is it for?"
- `chain_picture.py`: the stairs he stands on, and one line of the tree
- `map_window.py`: the map window
- `progress_pages.py`: the first page, with everything summed up
- `planner_pages.py`: the Day page, with tasks on the left and habits on the right
- `days_picture.py`: the road with seven days that he walks along
- `goal_pages.py`: its goal pages: big goals, this month, and putting things away
- `calendar_pages.py`: the calendar, what belongs to what, and the page for habits
- `look_back.py`: adds up a week or a month
- `look_pages.py`: the pages for looking back
- `month_sets.py`: every month has its own pictures, and this picks the right ones
- `month_art.py`: the colours that they share, and how they're cut out
- `set_computers.py` and the other `set_` files: the pictures, real names and true facts
- `clock_words.py`: finds the time in a task's own words
- `day_pages.py`: the page for one single day
- `timeline.py`: notes the time you did things, and how long you sat together
- `world.py`: the rules for lanterns, places and postcards (change `NEEDS` to change how many)
- `world_places.py`: the eight places and their stories (spoilers, and add your own!)
- `world_pages.py`: the page for his world
- `world_map.py`: draws his world
- `fireworks.py`: draws the fireworks
- `months.py`: small sums with months
- `coins.py`: the rules for coins, buying and gifts
- `shop_things.py`: what the shops sell, and his gifts (spoilers, and add your own!)
- `shop_pages.py`: the pages for the shops and presents
- `street.py`: draws the street with the shops
- `shop_art.py`: pictures of treats, plants, hats and gifts
- `book_things.py`: the books, and what he thinks of them (add your own!)
- `reading.py`: how far he has got, and what you thought
- `jewel_art.py`: pictures of the jewels
- `book_pages.py`: the pages for the books that you gave him
- `your_books.py`: the books that you've read, and your notes on them
- `your_book_pages.py`: your shelf, and the page where you write your notes
- `bedtime.py`: the quilt, the nightcap, and when he gets up
- `life_pages.py`: what you want from life, on the note on his wall
- `park.py`: the rules for the park: one new fact a day from each friend
- `park_friends.py`: who they are, what they talk about, and all their facts
- `park_art.py`, `park_drawings.py`: what they look like, and the things to play on
- `park_map.py`: the park from the front
- `from_above.py`: his house, the shops and the park from above, and how he finds his way
- `outdoors.py`: what those two pictures share
- `park_pages.py`: the pages for the park, and for the street outside his door
- `secret_sky.py`: something behind the Moon
- `tales.py`: the stories he tells you in return (spoilers!)
- `house.py`: what's in his house
- `house_map.py`: draws the inside of it
- `sun.py`: when it gets light and dark where you are, worked out from the clock
- `house_pages.py`: the page for each thing in it
- `book_art.py`: pictures of the books
- `map_rows.py`: the rows on its left side, and the progress bars
- `map_page.py`: the page on its right side
- `breakdown.py`: ideas for breaking a big goal down, easy to edit
- `about.py`: the About page, easy to edit
- `copies.py`: keeps a daily copy of what you wrote, for 14 days
- `land.py`: draws the land, the places and the fog
- `story.py`: the rules and the pages of the story (spoilers!)
- `adventure.py`: the rules for adventures (change `GOOD_DAYS` to change what a really good week is)
- `souvenirs.py`: what he brings home, and the stories
- `things_art.py`: pictures of his bag, his sign and his souvenirs
- `letters.py`: the rules for letters, his and yours
- `his_letters.py`: what he writes, and his writing prompts (spoilers!)
- `letter_pages.py`: the letter pages of the map
- `luck.py`: the rules for brave things, doors and the luck log
- `dares.py`: the brave things, and what's behind each door
- `life.py`: his own life, one episode at a time (spoilers!)
- `news.py`: fetches ten headlines a day, and checks them
- `news_window.py`: the page of headlines
- `company.py`: the rules for "Sit with me"
- `safe_file.py`: saves files without losing the old one
- `pixels.py`: draws the elephant and the paper
- `login.py`: opens it when you log in
- `make_app.py`: makes the Dock icon
- `doorbell.py`: how the Dock icon calls an elephant that is already out
- `deck.py`: shuffles the lines so they don't repeat too soon
- `square.py`: the first experiment
- `mac_desktop.py`: keeps it on the desktop, behind other windows

The diary, your answers, your ticks, your goals and your luck log are in the `data` folder. They stay on your Mac and are never uploaded. Fetching the news sends nothing about you.
