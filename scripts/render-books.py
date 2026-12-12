"""Build the public book collection and its existing-site placements."""
import json
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
public = root / 'public'
origin = 'https://essexparanormal.com'
books = [book for book in json.loads((root / 'books.json').read_text()) if book['status'] == 'published']
featured = [book for book in books if book.get('featured')]
if len(featured) > 1:
    raise ValueError('Select at most one published featured book')
lead = featured[0] if featured else next(iter(books), None)
collection = '/#book-collection'
stylesheet = '<link rel="stylesheet" href="/books/author.css">' if lead else ''
script = '<script src="/books/author.js" defer></script>' if lead else ''


def update(path, name, anchor, content):
    source = path.read_text()
    begin, end = f'<!-- BEGIN {name} -->', f'<!-- END {name} -->'
    block = f'{begin}\n{content}\n{end}'
    pattern = re.escape(begin) + r'.*?' + re.escape(end)
    if begin in source:
        source, count = re.subn(pattern, lambda _: block, source, flags=re.S)
    else:
        count = source.count(anchor)
        source = source.replace(anchor, f'{block}\n{anchor}', 1)
    if count != 1:
        raise ValueError(f'Expected one {name} placement in {path}')
    path.write_text(source)


def image(book, side, lazy=True):
    original = escape(book[f'{side}Cover'], quote=True)
    variants = book.get(f'{side}Previews')
    source = ''
    if variants:
        source = (f'<source type="image/webp" srcset="{escape(variants[0])} 360w, '
                  f'{escape(variants[1])} 720w" sizes="(max-width: 480px) 72vw, 350px">')
    alt = escape(f'{book["title"]} — {side.lower()} cover')
    loading = ' loading="lazy"' if lazy else ''
    return (f'<picture>{source}<img src="{original}" width="1290" height="1918" '
            f'alt="{alt}"{loading} decoding="async"></picture>')


def purchases(book, short=False):
    links = []
    for edition in book['editions']:
        if not edition.get('amazonUrl'):
            continue
        label = 'Buy on Amazon' if short else f'Buy {book["title"].removeprefix("The ")} on Amazon'
        if not short and book['title'].startswith('The '):
            label = f'Buy {book["title"]} on Amazon'
        if len(book['editions']) > 1:
            label += f' ({edition["format"]})'
        links.append(f'<a class="author-buy" href="{escape(edition["amazonUrl"])}" rel="external">{escape(label)}</a>')
    return ''.join(links)


def paragraphs(items):
    return ''.join(f'<p>{escape(item)}</p>\n' for item in items)


def promo(book, event=False):
    heading = 'The Terrified Investigator — Book Collection' if event else 'From paranormal investigator to published author'
    intro = ('Meet Lewis McDiarmid at the Essex Paranormal stand and discover the Chislehurst Caves inspiration '
             'behind his debut supernatural thriller.' if event else 'Lewis McDiarmid takes readers into Chislehurst Caves in '
             'The Darkness Beneath, the first supernatural thriller in The Terrified Investigator series.')
    return f'''<section class="author-premiere author-promo" aria-labelledby="author-promo-title">
    <a class="author-promo-cover" href="{collection}">{image(book, 'front')}</a>
    <div>
        <p class="author-kicker">{escape(book['volumeLabel'])} · {escape(book['title'])}</p>
        <h2 id="author-promo-title">{heading}</h2>
        <p>{intro}</p>
        <div class="author-actions"><a class="author-secondary" href="{collection}">Discover the Book</a>{purchases(book, short=True)}</div>
    </div>
</section>'''


def book_section(book, primary=False):
    slug = escape(book['slug'])
    title = escape(book['title'])
    series = escape(book['series'])
    edition_text = ' · '.join(escape(f'{e["format"]} · ISBN {e["isbn"]}') for e in book['editions'])
    date = book.get('publicationDate')
    date_html = f' · <time datetime="{escape(date)}">{escape(date)}</time>' if date else ''
    volume = escape(book.get('volumeLabel') or str(book['volume']))
    trailer = book.get('trailer')
    film = ''
    if trailer:
        transcript_link = f'<track kind="captions" src="{escape(trailer["captions"])}" srclang="en" label="English">' if trailer.get('captions') else ''
        film = f'''<section class="author-trailer" aria-labelledby="{slug}-trailer">
    <div><p class="author-kicker">{series}</p><h4 id="{slug}-trailer">Official book trailer</h4><p>Follow Essex Paranormal through blue-lit cave passages before the trailer reveals the cover of <em>{title}</em>.</p></div>
    <video controls playsinline preload="none" poster="{escape(trailer['poster'])}" width="{trailer['width']}" height="{trailer['height']}" aria-label="{title} official book trailer">
        <source src="{escape(trailer['url'])}" type="video/mp4">{transcript_link}
        <a href="{escape(trailer['url'])}">Open the book trailer</a>
    </video>
</section>'''
    letter = ''
    if announcement := book.get('announcement'):
        letter = f'''<section class="author-editorial author-letter" aria-labelledby="{slug}-announcement">
    <p class="author-kicker">A note from {escape(book['author'])}</p>
    <h4 id="{slug}-announcement">{escape(announcement['headline'])}</h4>
    {paragraphs(announcement['paragraphs'])}
    <p class="author-signature">{'<br>'.join(map(escape, announcement['signature']))}</p>
    <p class="author-tags">{escape(announcement['hashtags'])}</p>
    <div class="author-actions">{purchases(book)}</div>
</section>'''
    book_tagline = '<p class="author-tagline">The journey has only just begun…</p>' if primary else ''
    return f'''<article class="author-book" id="{slug}" aria-labelledby="{slug}-title">
    <div class="author-stage">
        <div class="author-opening">
            <p class="author-series">{series}</p>
            <h3 id="{slug}-title"><span>{volume} —</span> {title}</h3>
            <p class="author-subtitle">{escape(book['subtitle'])}</p>
            {book_tagline}
            <p>By {escape(book['author'])} · {' · '.join(map(escape, book['genres']))}</p>
            <p class="author-edition">{edition_text}{date_html}</p>
            <div class="author-actions">{purchases(book)}</div>
            <a class="author-jump" href="#{slug}-synopsis">Read the official synopsis</a>
        </div>
        <figure class="author-display" data-book-display>
            <div class="author-perspective">
                <div class="author-volume">
                    <a class="author-face author-front" href="{escape(book['frontCover'])}" aria-label="Enlarge front cover">{image(book, 'front')}</a>
                    <a class="author-face author-back" href="{escape(book['backCover'])}" aria-label="Enlarge back cover">{image(book, 'back')}</a>
                </div>
            </div>
            <figcaption class="author-cover-controls">
                <button type="button" data-book-face="front" aria-pressed="true" hidden>Front cover</button>
                <button type="button" data-book-face="back" aria-pressed="false" hidden>Back cover</button>
                <a href="{escape(book['frontCover'])}" data-book-enlarge>Enlarge front cover</a>
                <a href="{escape(book['backCover'])}" data-book-back-fallback>Enlarge back cover</a>
            </figcaption>
            <dialog class="author-cover-dialog" aria-label="Enlarged book cover">
                <form method="dialog"><button type="submit" autofocus>Close cover</button></form>
                <img width="1290" height="1918" alt="">
            </dialog>
        </figure>
    </div>
    {film.rstrip()}
    <section class="author-editorial" aria-labelledby="{slug}-synopsis">
        <h4 id="{slug}-synopsis">Official novel synopsis</h4>
        {paragraphs(book['synopsis'])}
    </section>
    {letter.rstrip()}
</article>'''


def metadata(book):
    editions = [{
        '@type': 'Book', 'isbn': edition['isbn'],
        'bookFormat': 'https://schema.org/Hardcover' if edition['format'] == 'Hardback' else edition['format'],
        **({'sameAs': edition['amazonUrl']} if edition.get('amazonUrl') else {})
    } for edition in book['editions']]
    book_url = origin + '/#' + book['slug']
    author_id = origin + '/#about'
    book_data = {
        '@type': 'Book', '@id': book_url, 'url': book_url, 'name': book['title'],
        'alternativeHeadline': book['subtitle'], 'author': {'@id': author_id},
        'genre': book['genres'], 'description': ' '.join(book['synopsis']), 'image': origin + book['frontCover'],
        'isPartOf': {'@type': 'BookSeries', 'name': book['series']}, 'position': book['volume'],
        'workExample': editions
    }
    if book.get('publicationDate'):
        book_data['datePublished'] = book['publicationDate']
    graph = {'@context': 'https://schema.org', '@graph': [book_data, {
        '@type': 'Person', '@id': author_id, 'name': book['author'], 'jobTitle': 'Author and founder of Essex Paranormal'
    }]}
    title = escape(f'{book["title"]} by {book["author"]} | Essex Paranormal')
    description = escape(f'Discover {book["series"]}: {book["title"]}, the debut supernatural thriller by {book["author"]}.')
    image_url = escape(origin + book['frontCover'])
    return f'''<meta property="og:type" content="website">
<meta property="og:url" content="{origin}/">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{image_url}">
<meta property="og:image:alt" content="{escape(book['title'])} front cover">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{image_url}">
<meta name="twitter:image:alt" content="{escape(book['title'])} front cover">
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>'''


home = public / 'index.html'
para = public / 'events/parameet-2027/index.html'
update(home, 'AUTHOR HEAD', '</head>', '\n'.join((stylesheet, script, metadata(lead))) if lead else '')
update(home, 'AUTHOR PROMO', '        <section id="upcoming-events"', promo(lead) if lead else '')
update(home, 'AUTHOR ROLES', '                        <div class="bio-content">', '''
<p class="author-profile-roles">Founder of Essex Paranormal · The UK’s Most Terrified Investigator · Published author</p>
<a class="author-jump author-profile-link" href="#book-collection">Explore the book collection</a>''' if lead else '')
update(home, 'AUTHOR COLLECTION', '                <div class="profile-layout">', f'''
<section class="author-premiere author-collection" id="book-collection" aria-labelledby="author-collection-title">
    <h2 id="author-collection-title">{escape(lead['series'])} — Book Collection</h2>
    {book_section(lead, primary=True)}
{''.join(book_section(book) for book in books if book is not lead)}
</section>''' if lead else '')
update(para, 'AUTHOR HEAD', '</head>', stylesheet)
update(para, 'AUTHOR PROMO', '    <section aria-labelledby="para-stand">', promo(lead, event=True) if lead else '')
