---
title: Sizing a 5G cluster without the spreadsheet
short: Ericsson Quick Dimensioning Tool
order: 5
description: The Quick Dimensioning Tool sizes observability deployments for Ericsson’s 5G infrastructure in minutes. It used to take an afternoon.
where: Ericsson, Bangalore
when: March to July 2025
with: Mentored by [Vivekanandan Narasimhan](https://www.linkedin.com/in/vivek78/).
built: Python, JSON Schema and Helm
joke: This page is the alibi for a quiet patch on my GitHub.
art: ericsson
art_alt: A robot tailor with a tape measure fitting server racks in sizes S to XL
---

Ericsson’s cloud infrastructure is looked after from one screen, called OMC: faults, performance, logs and lifecycle. Before my internship, working out how big an observability deployment should be meant a guide, a calculator and an afternoon. Then you did it again, because the next cluster was slightly different and the guide was slightly not.

The Quick Dimensioning Tool does that afternoon for you. You describe the cluster and it picks one of more than 50 profiles. JSON Schema yells if you typo a field. Helm charts come out the other end, ready for OMC to deploy. To find the right size it walks a ==doubly linked list== of the profiles in order.[^1]

It took the job from hours to minutes, and it gives the same answer every time you ask. The code lives on Ericsson’s GitLab, which is why my public GitHub has a suspiciously quiet patch in 2025. This page is the alibi.

[^1]: Yes. A linked list paid rent.
