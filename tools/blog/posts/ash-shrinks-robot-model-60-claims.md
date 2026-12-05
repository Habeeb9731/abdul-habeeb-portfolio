---
title: Ash shrinks a robot model by 60% and claims it now fits on an edge board
excerpt: Multiverse Computing has compressed Physical Intelligence's π0.5 into two smaller models. Its own tests show higher scores and lower latency, but all the task results come from simulation.
date: 2026-12-05
published: 2026-12-05T06:15:38Z
tag: Models
cover: /public/resources/blog/ash-shrinks-robot-model-60-claims.jpg
cover_alt: Abandoned factory interior with rusted industrial robotic arms on pedestals, pulleys hanging from the ceiling, and peeling walls
cover_pos: center
cover_credit: https://pixabay.com/photos/robot-machine-pforphoto-lost-places-5126124/
---
A robot's control board already runs movement, perception and power management. Adding a large vision-language-action model (VLA), which turns camera images and an instruction into movements, leaves little room. The usual workaround is to send decisions to the cloud, but that adds delay and stops working when the network drops. [Multiverse Computing says](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) its new models, Ash-Droid and Ash-Libero, address this by being small enough to run on the robot.

## What was released

Ash is built by applying Multiverse's CompactifAI compression to π0.5, an open-source robot model from Physical Intelligence. The original has 3.62 billion parameters. Ash-Droid has 1.51 billion, and Ash-Libero has 1.46 billion, both about 60% smaller. Their weight files are about 3 GB, against 7.47 GB for the original.

Ash-Droid is the generalist, built on the DROID real-robot data. Ash-Libero is the specialist, built on the LIBERO simulated tabletop tasks. Both are on Hugging Face.

## The benchmark claims

All of these numbers are Multiverse's own runs of its models and the original, using the official benchmark code.

- **MolmoSpaces:** Ash-Droid scores 30.8% against 20.5% for the original. Multiverse says Ash-Droid never trained on MolmoSpaces data.
- **RoboLab:** 41.8% against 30.6%. Multiverse calculates that this would place Ash-Droid eighth of 21 entries on the public leaderboard.
- **LIBERO-PRO:** Ash-Libero scores 58.1% against 53.7%. A second team inside Multiverse reported 58.3% against 54.0% with a separate setup.

These gaps are small on LIBERO-PRO and moderate on the other two. They are still the company's measurements.

## Running on the edge

The most concrete claim is about hardware. On an NVIDIA Jetson Orin Nano Super with 8 GB of memory, Multiverse says the original did not fit with stock PyTorch and TensorRT at full precision. Both Ash models ran, at 230 ms and 221 ms per decision with TensorRT.

On data center and desktop GPUs, Ash takes roughly 40% to 52% less time per decision with TensorRT, and it uses about half the peak memory. On a Raspberry Pi 5 with INT8 quantization, Ash-Droid was 2.4 times faster than the original.

The post also cites a PyTorch team result showing π0.5 running on the same board, at about 450 ms and 5.4 GB, using a custom pipeline and different software. Multiverse notes the numbers are not directly comparable, and so should readers.

## What the post leaves out

The task results all come from simulation. Multiverse says a controlled comparison on a physical robot is still to be done. The post also says checkpoints were chosen using benchmark results rather than a separate held-out test, which makes the scores less clean as evidence.

Licensing matters for commercial use. The models are free for organisations with annual revenue below USD 20 million. Larger organisations can use them free only for non-commercial purposes, and must get a commercial license otherwise.

## My read

The edge result is the claim I find most useful. A model that fits on an 8 GB board and runs at about four decisions per second is a real change in what a small robot could carry. The benchmark gains are less certain. They are modest, measured by the company that built the model, and come only from simulated tasks. I would wait for independent runs on physical hardware before treating them as more than a good sign. If you are building on an edge board, the Jetson and Raspberry Pi numbers are the ones to test first on your own setup.
