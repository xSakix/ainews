+++
title = "Did the point move or did the camera?"
description = "Meta and Oxford researchers released CoWTracker2, which follows points through video and estimates whether they moved in the physical scene. Its most revealing test uses the points it decides to leave out."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
+++

The example that ships with CoWTracker2 opens a clip called dog.mp4. A developer can mark points on the animal and on its surroundings, then draw their trails through the video. The project includes a second way to display the same tracks. A point changes colour according to whether the model thinks its place in the world has changed since the frame in which the user picked it. Two marks travelling across the screen together need not get the same colour.

The distinction is familiar to anyone who has tried to film a moving subject. Turn a camera to follow an animal and the background slides across the image. Keep the animal centred and a mark on its body may barely shift on screen while the animal covers ground. Measuring the change in pixel coordinates is enough to draw a trail. It leaves open the question a camera operator or a reconstruction program might actually care about: which part of the view stayed put?

## Start with the point you need

In February, Zihang Lai and colleagues published CoWTracker, a system for estimating dense tracks by warping image features across frames. Dense tracking is a good fit when a program needs a field of correspondences over the image. Someone studying a particular corner, joint or mark may have a much smaller shopping list. They may also first notice that mark halfway through a clip. A grid chosen on the opening frame need not contain the location they mean.

For the December paper, Lai, Tom Monnier and Andrea Vedaldi let a user specify the frame as well as the horizontal and vertical coordinates. The tracker can work back towards the beginning and forward towards the end. Its positions can fall between pixels. That is a degree of precision in how the result is represented. Whether that position coincides with the feature a person intended is an empirical question, and the authors test it against labelled tracks.

Following just one point creates a problem of its own. A small patch on one side of an object can resemble a patch on the other side. The tracker samples features where it currently estimates the point to be and compares them with features at the original location. It revises its estimate over several iterations. If the estimate has strayed to another similar patch, evidence from that patch alone may give it little reason to move back.

The authors give the tracker neighbours. Alongside the requested points, it follows a grid of supporting points that provide local context. Their changing arrangement gives the model evidence a single mark would lack. The person selecting a target still gets a track for the exact point they asked about. They do not have to study an entire field of trajectories to find the nearest substitute. In the dog example an optional mask makes the sampling grid finer on the animal and coarser on the background.

## Four things a dot can tell you

Position is only one output. The software also estimates visibility, confidence and physical movement relative to the reference frame. Visibility matters when a foreground object passes in front of a mark. A coordinate can still be returned for that time, but the display need not draw it as an observation. Motion has its own probability. In the released predictor a value of at least 0.5 sets the moving flag. The underlying score is available to an application that needs to know how close a decision was.

The public benchmark table answers several different questions. On four two-dimensional tracking tests, CoWTracker2 averages 73.3 on Average Jaccard, up from 71.3 for CoWTracker. Those figures concern locating and tracking points through images. A reader looking for the probability that a moving flag is correct cannot take 73.3 as that probability. Nor does a flag supply the depth of a point. It says something about a change of state without telling a user how many centimetres away the point is.

To test three-dimensional tracking, the researchers supplied depth from a separate reconstruction model. On the first 48 frames of their TAPVid-3D evaluation, replacing one source of depth with another changed average APD3D from 37.7 to 40.6 while leaving the tracker the same. A lab trying to reproduce that result has to specify both pieces. Running the released 3.9 GB tracking checkpoint alone returns pixel positions and motion information. Its model card estimates about 20 GB of GPU memory to process a hundred frames.

Another experiment turns the question around. Given the image tracks, can a program estimate where the camera was? A stationary point offers a constraint: its changing position on screen has to make sense for the camera positions the program proposes. A point attached to a moving animal can violate that constraint even when its image coordinates are perfectly accurate. In the authors’ camera-pose experiment the solver ignores points marked as moving. Across five dynamic datasets the resulting system averaged 86.8 on the reported three-degree AUC measure. In that experiment one of the most useful things the tracker could do with a well-followed point was tell the next program to discard it.

## References

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
