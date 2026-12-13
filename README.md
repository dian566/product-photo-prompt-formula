# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=badge&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/dian566/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/dian566/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) bounty on make.fun.

One reusable fill-in AI image prompt formula for turning any
small product into a studio-quality e-commerce photo, plus one
filled example, under 120 words in all. Every photographic
decision is a labelled slot with a working default -- product,
surface, background, lighting, camera angle, lens, style -- so
a seller swaps one or two words per bracket and pastes the
result into an image tool. The fixed tail (crisp edges, true
color, faint reflection, no hands/props/clutter/text, square
1:1) kills the failure modes that make generated product shots
look unusable in a listing. The example resolves the same slots
for a matte black ceramic mug on pale oak under one softbox --
a scene that could actually be shot on a table.

`main.py` writes the formula to `/output/entry.txt`
(program/v1 harness). Before writing, it holds the text to
the gate -- UTF-8, 1 to 780 characters, under 120 words --
and refuses any edit that drops a slot, the lens/angle
decisions, or the filled mug example.
