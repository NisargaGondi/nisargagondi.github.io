# nisargagondi.com

My site: research, projects, blog, glossary and résumé. It lives at <https://nisargagondi.com>.

It is built with Jekyll: one stylesheet, a few small scripts, and pixel art drawn with Python.

## See it on your computer

```bash
bundle install
```

```bash
bundle exec jekyll serve --drafts
```

Then open <http://localhost:4000>. Pushing to `master` publishes the site.

## Write a post

Add a file to `_posts` named with the date, such as `_posts/2027-01-15-a-short-name.md`.

```markdown
---
title: What the post is called
description: One sentence. It shows in the lists, in search results and when somebody shares the link.
art: vent
art_alt: What the picture shows, for people who can't see it
---

Plain Markdown from here on.
```

`art` is a picture from `assets/art`. Leave out `art` and `art_alt` and the post gets the robot at its desk. `vent` (a gray swan in the server room) and `shelf` (a wall of books) are spare, so use them for whatever comes next. The reading time and the “Email me” line at the end add themselves.

Three things work in posts, projects and papers:

```markdown
I'm staying in this area. ==My postdoc says so.==[^1]

[^1]: He's not wrong.
```

highlights the words and writes the note in the margin. On a phone the note goes in brackets.

```markdown
It fell for a [prompt injection](/glossary/#prompt-injection).
```

puts the glossary definition in the margin, once per page. On a phone it opens with a tap.

```markdown
![What the photo shows](/assets/photos/drone.jpg "The caption under it")
```

adds a photo with a caption.

Any page with two or more `##` headings gets the index on its left by itself: a line with a dot for each heading, spaced by how long the part is. Point at it to see the titles. Phones get a list of the parts above the text instead, in posts and on longer pages.

### Publishing a draft

Unfinished posts wait in `_drafts`, with no date in the name. The site on your computer shows them, marked “Draft”. The public site never does. Git ignores the folder, because anyone can read this repository, so Git is not backing it up either.

To publish one, delete the comment at the top of the file and move it:

```bash
mv _drafts/a-short-name.md _posts/2027-01-15-a-short-name.md
```

## Add everything else

| To add | Edit |
| --- | --- |
| A glossary word | `_data/glossary.yml`. The list sorts itself and finds the pages that use the word. |
| A paper | a new file in `_papers`, copied from `sed.md`. What is above `<!--more-->` also shows on the Research page. The rest, with the abstract and the citation, is on the paper's own page. |
| A project | a new file in `_projects`, copied from `jailvax.md`. The four lowest `order` numbers are on the home page. `with:` is a sentence about who else worked on it (links work there, as in `ericsson-qdt.md`), and `built:` is the list after “Built with”. Both can be left out. |
| A screenshot or a silent film | see `openrole.md`. `screen.html` takes a picture for day and one for night, each also for phones, and `film=` plays a film over them from `assets/film`. |
| A job | `_data/jobs.yml`, used by the home page and the résumé. `note` is the short version for the home page, with the one result worth remembering. |
| Education, skills | `_pages/cv.md` |
| The résumé PDFs | replace the files in `assets/pdf`, keeping their names |
| Another page | a new file in `_pages` with `layout: page`, a `title`, and a `permalink` such as `/uses/` |
| The line about looking for a job | search for "May 2027". It is in `index.html`, `_includes/footer.html`, `_pages/cv.md` and `_config.yml`, and on the plane's banner in `_art/city.py`. |
| Something the robot falls for | `assets/js/robot.js`. `TRICKS` holds what everybody says, and `HINTS` the words that decide which trick a visitor has typed. |

## The web address

nisargagondi.com is bought at Cloudflare, and GitHub Pages serves the site. Links to `nisargagondi.github.io` forward to it by themselves. Three things keep it working:

1. In this repository, Settings, then Pages: the name is under “Custom domain”, and “Enforce HTTPS” is on.
2. At Cloudflare, under DNS: these records, each one set to “DNS only”.

   | Type | Name | Value |
   | --- | --- | --- |
   | A | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, one record each |
   | AAAA | `@` | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153` and `2606:50c0:8003::153`, one record each |
   | CNAME | `www` | `nisargagondi.github.io` |
   | TXT | `@` | `v=spf1 -all` |
   | TXT | `_dmarc` | `v=DMARC1; p=reject;` |

   The two TXT records say that nobody sends email from this name, so nobody else can pretend to. Change them first if you ever want an address like that.

   Cloudflare adds one more by itself, called `board`. It belongs to the server behind the locked post, so leave it alone.

3. `url` in `_config.yml`. Every link, preview and feed follows it.

Before you ever take the site down, delete those records. A name that still points to GitHub without a site behind it can be picked up by somebody else. To rule that out for good, open your profile's Settings on GitHub, then Pages, and choose “Add a domain”: it shows one more record to add at Cloudflare.

## See who visits

1. Make a free account at [goatcounter.com](https://www.goatcounter.com) and pick a code. Your numbers will be at `https://yourcode.goatcounter.com`.
2. Write the code after `goatcounter:` in `_config.yml` and publish.
3. In each browser you use, open the site once with `#toggle-goatcounter` at the end of the address, so your own visits don't count.

It counts pages and where people came from, how often a résumé PDF is opened, and clicks on your email address. It uses no cookies, and the footer says that visits are counted. While the code is empty, none of this is on the site.

## Redraw the pictures

```bash
python3 -m pip install pillow numpy fonttools brotli
```

Every picture is a small grid of named colours, saved once for day and once for night. The page scales it up.

The picture on the home page, `assets/art/me-day.png` and `me-night.png`, has no script. It was pixelated from a photo that stays out of this public repository.

| Script | Draws |
| --- | --- |
| `_art/tiles.py` | the project, paper and post pictures. `python3 _art/tiles.py vent` redraws one. |
| `_art/city.py` | Pittsburgh in four seasons and six kinds of light, what falls from the sky, and the river |
| `_art/robot.py` | the robot and its faces, the gray swan, and the bridge in each season |
| `_art/door.py` | the robot at the door of the locked post. Run it after `robot.py`. |
| `_art/charts.py` | the charts, with their numbers |
| `_art/extras.py` | the 404 page, the icon and the pictures for shared links. Run it after the others. |

## Thanks

Set in Inria Serif, Inria Sans and Pixelify Sans, under the [Open Font License](assets/fonts/LICENSE.txt).
