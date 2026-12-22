---
title: A drone for when GPS gives up
order: 4
home: Searches a disaster zone and finds people after the cell towers and GPS are gone. Seventh of 100 teams at SAE Aerothon 2024.
description: An autonomous drone that searches a disaster zone and finds people without GPS. Seventh of 100 teams in India at SAE Aerothon 2024.
where: BMS College of Engineering, for SAE Aerothon
when: "2024"
with: With team Dronuts.
built: YOLOv8 on a Raspberry Pi 4
joke: Team name, Dronuts. (yes.)
art: drone
art_alt: A drone shining its light on a person waving from the roof of a flooded house
---

Disasters take the cell towers and the GPS with them. The useful drone is the one that still flies after that. Ours was built to cover a zone and find people without trusting a satellite fix it had just lost. ==The team was called Dronuts.==[^1]

I worked on spotting people from the air, with YOLOv8 running on board, and on planning the path. A pretty route that assumes GPS is a route into the ground. On paper the mission was climb, cruise, a maze, a hover, and home. Hover looks easy until the airframe is the thing you have to bring back.

![Render of the drone: carbon-fiber arms, white 3D-printed joints and four landing feet](/assets/photos/drone.jpg "1.8 kg, and about 14 minutes in the air.")

![Stress simulation of the drone’s frame, mostly blue with green patches near the arms](/assets/photos/drone-stress.jpg "Stress on the frame. The simulation was optimistic.")

We came seventh of 100 teams in India. In an ML class a wrong prediction costs you a metric. On a drone it costs you the drone, so you learn to test, roughly one hard landing in.

[^1]: Yes.
