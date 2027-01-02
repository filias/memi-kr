"""memi kraków — practise your memory of Kraków."""

from pathlib import Path

from flask import redirect
from memi_engine import MemiConfig, create_app

import memi_kr.providers  # noqa: F401  (import registers the providers)
from memi_kr.descriptions import DESCRIPTIONS

# --------------------------------------------------------------------------- #
# Analytics — GoatCounter (privacy-friendly, no cookies).                      #
# kr has its own GoatCounter site so its stats stay separate from the other    #
# memi games. Shareable per-category landing pages (/food, /people, …) are now #
# provided by the engine, so they show up as their own pages in the dashboard. #
# --------------------------------------------------------------------------- #

GOATCOUNTER_CODE = "memi-kr"
_GOATCOUNTER_JS = (
    f'<script data-goatcounter="https://{GOATCOUNTER_CODE}.goatcounter.com/count"'
    ' async src="//gc.zgo.at/count.js"></script>'
)

# --------------------------------------------------------------------------- #
# Home card — Kraków's city limits in one colour above "pick a category".      #
# The engine has no setting for the empty card, so this rides on              #
# analytics_html (raw HTML at the bottom of every page, after app.js); loading #
# a category replaces the card's text, so the map goes with it.               #
# static/map-krakow.png: the boundary from OpenStreetMap (ODbL), one colour.  #
# --------------------------------------------------------------------------- #
_HOME_CARD_HTML = """
<style>
    #status.home { width: 100%; text-align: center; }
    #status .home-map, #done-art .home-map { display: block; width: 80%; margin: 0 auto 1.5rem; }
</style>
<script>
(function () {
    var status = document.getElementById('status');
    if (status && status.textContent.trim() === 'pick a category') {
        status.classList.add('home');
        status.insertAdjacentHTML('afterbegin', '<img class="home-map" src="/static/map-krakow.png" alt="Kraków">');
    }
})();
</script>
"""

config = MemiConfig(
    title="memi kraków",
    # Details panel beside the card (Marta's notes + map) and a prominent
    # "know more" button, pinned to the bottom of the screen on phones.
    layout="enriched",
    subtitle="name the sights, food and people of Kraków",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Free picture quiz about Kraków: name its sights, districts, food, legends and famous people, and learn everyday Polish.",
    home_title="memi kraków — picture quiz about Kraków",
    category_title="{category} picture quiz — {title}",
    category_description="{category}: {count} cards to name from memory. {description}",
    category_intro="{count} cards in this category. Look at each picture and try to name it before you reveal the answer.",
    category_descriptions=DESCRIPTIONS,
    # IndexNow (Bing and others): public by design, served at /<key>.txt.
    indexnow_key="1b0213ab077d4c96906655385846cb2a",
    wikipedia_lang="en",
    favicon_color="#2a5caa",
    # Link-preview image for Slack, WhatsApp, etc. (1200×630, static/og.png).
    og_image="https://kr.memi.games/static/og.png",
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="sponsor",
    # The memi.games landing page, then every other public edition (memi
    # mallorca is private), in the landing page's order.
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi lisboa", "url": "https://lx.memi.games"},
        {"name": "memi slovensko", "url": "https://sk.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi pyrenees", "url": "https://py.memi.games"},
        {"name": "memi romania", "url": "https://ro.memi.games"},
    ],
    about_html="""
        <p>memi kraków is a memory practice game about Kraków, Poland's old
        royal capital: its sights, districts, food, legends, famous cracovians
        and everyday Polish &mdash; plus Marta's favourite places.</p>

        <h2>What's inside</h2>
        <ul>
            <li><strong>culture:</strong> landmarks, churches, museums and
            synagogues with their dates, Kraków food, and the city's legends.</li>
            <li><strong>geography:</strong> districts, each a photo with a small
            map of where it is, and the city's parks and green spaces.</li>
            <li><strong>people:</strong> famous cracovians and what ties them to
            the city.</li>
            <li><strong>language:</strong> everyday phrases, both ways &mdash;
            read the English and say the Polish, or read the Polish and name
            the English; then listen to how it sounds.</li>
            <li><strong>marta&rsquo;s tips:</strong> battle-tested cafés, bars,
            food, a bookshop and a cinema in Kazimierz and around the Rynek,
            from Marta and the team.</li>
        </ul>

        <h2>How to play</h2>
        <p>Pick a category, look at the picture and try to name it before revealing
        the answer. No accounts, no scores, no time limits &mdash; just you and your
        memory.</p>
        <ul>
            <li><strong>To learn:</strong> when you don't know one, reveal the answer
            and read about it &mdash; each time strengthens the link between the
            picture and the name.</li>
            <li><strong>To test yourself:</strong> once a category feels familiar, go
            through it and see how many you can name without revealing.</li>
        </ul>

        <h2>Play with your friends</h2>
        <p>Memi is more fun with someone else. Every card has a share button right
        next to its question:</p>
        <ul>
            <li><strong>ask a friend:</strong> sends the card without its answer.
            Your friend sees the picture and the question and has to name it before
            revealing it &mdash; send the one that stumped you, or one you bet
            they'll get wrong.</li>
            <li><strong>share the answer:</strong> once revealed, sends the card
            with its answer, to pass on something you've just learned.</li>
        </ul>
        <p>The link opens straight on that card, with its picture as the preview in
        WhatsApp, Signal, Slack and the like, and nobody needs an account. The
        address bar always holds a link to the category you're playing, too, so you
        can send a whole category.</p>
        <p>Some ideas: send someone a card a day, get ready for a trip together with
        the cards of the place you're going to, or play a category at the table,
        taking turns.</p>

        <h2>More features</h2>
        <ul>
            <li><strong>clues:</strong> shows the answer's first letter, then the
            next, and so on &mdash; for when the name is on the tip of your
            tongue.</li>
            <li><strong>on reveal:</strong> a short summary sits beside the card
            (below it on phones), with a map for some places; <em>know more</em>
            opens the whole Wikipedia article &mdash; or, for Marta's tips, the
            place's own page.</li>
            <li><strong>listen:</strong> on language cards, the speaker button says
            the Polish out loud.</li>
            <li><strong>report:</strong> flags a card whose picture doesn't match its
            answer (a wrong or broken picture), so it gets fixed.</li>
        </ul>

        <h2>Why it works</h2>
        <p>This is a simple form of <em>active recall</em> &mdash; pulling
        information out of memory instead of re-reading it. The <em>testing
        effect</em>, well documented in cognitive psychology, shows that retrieval
        practice builds more durable memory traces than re-exposure alone.</p>
        <p>Because each prompt is a picture, the game also leverages the
        <em>picture superiority effect</em>: images are encoded more richly than
        words and are easier to retrieve later. Naming the item is a form of
        <em>cued recall</em>, sitting between simple recognition (&ldquo;have I seen
        this before?&rdquo;) and unaided <em>free recall</em>.</p>
        <p>Short, frequent sessions outperform long ones &mdash; the <em>spacing
        effect</em>. A few minutes a day is enough.</p>
        <h2>Credits</h2>
        <p>Photos from <a href="https://commons.wikimedia.org/">Wikimedia
        Commons</a> and descriptions from
        <a href="https://www.wikipedia.org/">Wikipedia</a>, under their
        Creative Commons licences (district photo credits are listed
        <a href="https://github.com/filias/memi-kr/blob/main/memi_kr/static/districts/CREDITS.md">here</a>).
        Maps &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>
        contributors. Tips from Marta and the team.</p>
    """,
    # Injected at the bottom of every page (after the engine's app.js loads).
    analytics_html=_GOATCOUNTER_JS + _HOME_CARD_HTML,
    # The "all done" card shows the same map as the home card.
    done_html='<img class="home-map" src="/static/map-krakow.png" alt="Kraków">',
)

# static/ holds photos for cards with no usable Commons image (Marta's tips).
app = create_app(config, instance_static=str(Path(__file__).parent / "static"))


# Language was one category until it got two directions; links to it were
# already shared, so its old address opens the default one.
@app.route("/language")
def old_language_link():
    return redirect("/polish-english", code=301)

if __name__ == "__main__":
    app.run(debug=True, port=8091)
