---
title: My agents were overthinking (so was I)
description: One job used to take them up to forty minutes. Most of that was a setting I had never touched.
art: thinking
art_alt: A robot sits at a desk with its chin in its hand. The page in front of it says “Hi,” and nothing else. The thought above its head holds a solar system and a bar chart. The clock says three.
tags: [agents, engineering]
---
[OpenRole](/projects/openrole/) is the tool I built so I could stop doing my job search by hand. I give it a posting. It checks that the job is still there, finds the people behind it, drafts a note to each of them and tailors my résumé. The first version took fifteen to forty minutes for one job.

I was sure I knew why. It did everything in a line, so I would make it do everything at once. That’s also the fun kind of fix, because ==you get to draw a diagram==.[^1]

Then I timed one email.

## One short email

It’s the smallest thing the tool ever asks a model for: ninety words, to one person. No searching, no résumé.

{% include charts/email.html %}

Newer models think before they answer, and if you don’t say how hard, they assume the worst. I had never said. On a short email that costs about ten seconds. On a prompt with ten people and a whole job posting in it, a single call could sit there for minutes.

The fix is one parameter. Every call now says how hard to think: a little for research and writing, not at all for ==sorting things into piles==.[^2] Every draft goes through a checker anyway, which looks for template openers, claims with no source and the same sentence going to two colleagues. If the writing gets lazy, I hear about it.

## At once is harder than it sounds

Then I got to use my diagram. Once the posting checks out, three things can go side by side: the people and their notes, the résumé, and the application form.

I use LangGraph for this, and LangGraph runs parallel work in rounds. A round ends when everyone in it is done. The people side is a chain of small steps and the résumé is one big one. So the first small step goes out together with the résumé, finishes in a second, and then waits almost four minutes for the next round to start. ==It’s a group project.==[^3]

{% include charts/rounds.html %}

Side by side, in rounds, saves eighteen seconds. The layout at the bottom is the one that runs now. As far as the graph knows, each branch is a single step, and the small steps happen inside it where nobody has to wait for them.

A run is now exactly as long as its slowest branch, and the slowest branch is ==my own résumé==.[^4]

## Three smaller ones

- **Every prompt read my whole notebook first.** It searched all of my notes before each call. That took about fifteen seconds and brought back twelve thousand characters, most of them about other jobs. Now a prompt gets my notes on that job and nothing else.
- **A timeout that didn’t.** Web searches had a limit. The limit went off on time, and then Python waited for the search to finish anyway, because closing a thread pool waits for its threads unless you tell it not to.
- **A cancel button nobody heard.** The “stop” flag lives in a context variable, and threads in a pool don’t inherit those. I could press Cancel and the workers would carry on writing. Now each one gets a copy.

## Where I’m leaving it

One job takes two to four minutes now. Look at the chart again, though. With today’s step times, doing everything in a line would take five and a half minutes, so the diagram I was so pleased with is worth a minute and three quarters. The rest came from one setting and a few dumb waits.

If your agents are slow, time one call before you redraw anything. ==I had a diagram before I had a stopwatch.==[^5]

[^1]: It was a good diagram.
[^2]: GLM-5.3 refuses to switch it off. The lowest it goes is “a little”. I respect that.
[^3]: The résumé is the one who says it’s almost done.
[^4]: I’m choosing not to read into it.
[^5]: I also had a color scheme.
