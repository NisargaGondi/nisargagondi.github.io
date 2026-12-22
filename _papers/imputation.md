---
title: Multi-Constraint Time Series Imputation
short: Filling gaps in sensor data
order: 2
authors: <b>Nisarga&nbsp;Gondi</b> and <a href="https://bmsce.ac.in/home/facultyProfile/31/Dr-Kayarvizhy-N">Kayarvizhy&nbsp;N.</a>
venue: IEEE INDIACom, Delhi, April 2025.
description: Twelve ways to fill the gaps in sensor data, tested on ten datasets. No single one wins everywhere. Run one after the other, the winners cut the error on Swiss river data by more than half.
art: gaps
art_alt: A robot on a stepladder paints missing dots into a line of river readings, with the Alps behind it
links:
  - { name: IEEE Xplore, url: "https://doi.org/10.23919/INDIACom66777.2025.11115894" }
  - { name: Summary, url: "https://github.com/NisargaGondi/DynamicIterativeImputation" }
bibtex: |
  @inproceedings{gondi2025imputation,
    title     = {Multi-Constraint Time Series Imputation},
    author    = {Gondi, Nisarga and N., Kayarvizhy},
    booktitle = {2025 12th International Conference on Computing for Sustainable
                 Global Development (INDIACom)},
    pages     = {1--6},
    year      = {2025},
    doi       = {10.23919/INDIACom66777.2025.11115894}
  }
# for Google Scholar and citation managers
by: [Nisarga Gondi, Kayarvizhy N.]
issued: "2025-04-02"
scholar:
  publication_date: 2025/04/02
  conference_title: 2025 12th International Conference on Computing for Sustainable Global Development (INDIACom)
  firstpage: 1
  lastpage: 6
  doi: 10.23919/INDIACom66777.2025.11115894
summary: >-
  Real sensor data breaks in several ways at once: too many gaps, too many readings, too many columns. Most methods for filling the gaps are tested against one of those at a time. We ran twelve methods on ten datasets, picked the least wrong one for each constraint, and let the winners work one after the other. On water readings from Swiss rivers that took the error from 0.371 to 0.148.
---

Sensors drop out, and something has to fill the gaps. I started this paper annoyed at a pattern I kept seeing: every method for doing that “won” somewhere, and the write-up quietly forgot the datasets where it lost. We ran twelve of them on ten datasets, and the lines crossed constantly. ==No single method owned the board.==[^1]

So I asked a narrower question. Under each constraint, which algorithm is least wrong, and can you run those winners one after the other so that each pass cleans up what the last one couldn’t?

On readings from Swiss rivers, you can. CDRec on its own was off by about 0.37 however long the series was. Give it data that another method, SPIRIT, had already been over, and the error dropped by more than half. A third pass with SoftImpute did the same again for its own constraint. It’s still the result I bring up when someone asks why I don’t just pick SoftImpute and move on.

{% include charts/imputation.html %}

[^1]: Everyone wins, which means nobody does.
