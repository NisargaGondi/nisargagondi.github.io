---
title: Intelligent plant disease detection using twin attention optimal convolutional neural network
short: Plant disease detection
order: 3
authors: <a href="https://bmsce.ac.in/home/facultyProfile/502/Prameetha--Pai">Prameetha&nbsp;Pai</a>, <a href="https://bmsce.ac.in/home/facultyProfile/730/Namitha-SJ">Namitha&nbsp;S.&nbsp;J.</a>, <a href="https://bmsce.ac.in/home/facultyProfile/538/Sowmya--T">Sowmya&nbsp;T.</a>, <a href="https://scholar.google.com/citations?user=1NDC0oUAAAAJ">Amutha&nbsp;S.</a> and <b>Nisarga&nbsp;Gondi</b>.
venue: IAES International Journal of Artificial Intelligence, February 2026.
description: Finding diseases in rice leaves with a network that has to be taught to look at the spots and not at the soil.
art: leaf
art_alt: A robot kneels under a rice plant covered in brown spots and happily looks at the soil through a magnifying glass
links:
  - { name: Journal, url: "https://doi.org/10.11591/ijai.v15.i1.pp756-765" }
  - { name: PDF, url: "https://ijai.iaescore.com/index.php/IJAI/article/download/27623/14976" }
bibtex: |
  @article{pai2026plant,
    title   = {Intelligent plant disease detection using twin attention optimal
               convolutional neural network},
    author  = {Pai, Prameetha and S. J., Namitha and T., Sowmya and S., Amutha and
               Gondi, Nisarga},
    journal = {IAES International Journal of Artificial Intelligence (IJ-AI)},
    volume  = {15},
    number  = {1},
    pages   = {756--765},
    year    = {2026},
    doi     = {10.11591/ijai.v15.i1.pp756-765}
  }
# for Google Scholar and citation managers
by: [Prameetha Pai, Namitha S. J., Sowmya T., Amutha S., Nisarga Gondi]
issued: "2026-02-01"
scholar:
  publication_date: 2026/02/01
  journal_title: IAES International Journal of Artificial Intelligence (IJ-AI)
  issn: 2252-8938
  volume: 15
  issue: 1
  firstpage: 756
  lastpage: 765
  doi: 10.11591/ijai.v15.i1.pp756-765
  pdf_url: https://ijai.iaescore.com/index.php/IJAI/article/download/27623/14976
abstract: >-
  Farming is one of the most important ways for people in India to make a living. Rice is a staple food, and when farmers successfully harvest rice crops, pests often attack them, which costs agriculture a lot of money. There are now a lot of new AI-based ways to help with this problem in rice plants. But those ways don’t work very well because they take a long time and make mistakes when sorting things. This article talks about a new hybrid deep learning (DL) method for finding leaf diseases in rice plants. This process has four main steps: pre-processing, segmentation, feature extraction, and classification. A hybrid DL-based twin attention convolutional neural network (CNN) model classifies segmented images into healthy and unhealthy leaves. But this method has the problem of overfitting. An optimization method based on chaotic slime mould (CSM) solves this problem. The proposed method is compared with bidirectional long short-term memory (Bi-LSTM), recurrent neural network (RNN), deep neural network (DNN), and deep belief network (DBN). The suggested method has an overall accuracy of 99.56%, an F-measure of 99.21%, a sensitivity of 99.16%, a specificity of 98.56%, a precision of 99.26%, a mean absolute error (MAE) of 0.004, a mean squared error (MSE) of 0.004, and a root mean square error (RMSE) of 0.06.
---

This one finds diseases in rice leaves. Early runs kept failing in a simple way: the network looked at healthy leaf and background soil, because that is most of the picture, and disease spots are small and easy to average away. ==The model preferred dirt.==[^1] Once the attention maps lit up the spots instead of the veins, the jump in accuracy stopped feeling mysterious. That’s the part I stand behind.

[^1]: Fair.
