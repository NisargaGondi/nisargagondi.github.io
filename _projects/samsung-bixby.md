---
title: Teaching Bixby which buzz matters
short: Samsung PRISM
order: 6
description: On-device sorting for phone notifications at Samsung PRISM, 93.15% accurate, so the coupons stop winning the lock screen.
where: Samsung PRISM, Bangalore
when: March to September 2024
built: Flutter, a random forest and ONNX
joke: The coupons won.
art: samsung
art_alt: A phone buried in coupon notifications, with one heart among them
---

Fourteen buzzes in one lecture. One was a friend. ==The other thirteen were coupons.==[^1]

A phone knows that something arrived. It doesn’t know whether you should look up. Samsung PRISM let me spend a semester teaching Bixby the difference, on the device, with the privacy rules that come with other people’s notifications.

A Flutter app collected more than 10,000 real ones, and a random forest sorted them into urgent, social, promo and noise with 93.15% accuracy. We shipped it as an ONNX model, so nothing had to leave the phone.

A random forest was the point, and I never apologized for it. A slightly smarter network that answers after you have already checked the lock screen isn’t smarter. Nobody asked the model to understand their life, just to stop the coupons from winning.

[^1]: The coupons won.
