"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...). Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Culture --
    "culture:folklore": "Name {count} of Kraków's legends and traditions from a picture, from the Wawel Dragon and Pan Twardowski to the Lajkonik and the szopka.",
    "culture:food": "Name {count} Kraków and Polish classics from a photo, from obwarzanek and zapiekanka to pierogi, oscypek and pączki.",
    "culture:sights": "Name {count} Kraków sights from a photo: Wawel Castle, St. Mary's Basilica, the Cloth Hall, Schindler's Factory and the synagogues of Kazimierz.",
    # -- Geography --
    "geography:districts": "Name {count} districts of Kraków from a photo and a small map of where they are, from the Old Town and Kazimierz to Podgórze and Nowa Huta.",
    "geography:green": "Name {count} of Kraków's parks and green spaces from a photo, from the Vistula and Błonia to Jordan Park and the zoo.",
    # -- Language --
    "language:english → polish": "Read the English, say it in Polish: {count} everyday words and phrases, from hello and thank you to cheers, then listen to how they sound.",
    "language:polish → english": "Hear and read the Polish, name the English: {count} everyday words and phrases, from cześć and dziękuję to na zdrowie and smacznego.",
    # -- Marta's tips --
    "marta’s tips": "Marta's favourite cafés, bars, food spots and a cinema in Kazimierz and around the Rynek: name {count}, from Hevre and Metal Wino to Kino Pod Baranami.",
    # -- People --
    "people": "Who is it? Recognise {count} famous cracovians, from Pope John Paul II and Copernicus to Wisława Szymborska, Stanisław Lem and Oskar Schindler.",
}
