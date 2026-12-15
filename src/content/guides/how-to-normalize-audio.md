---
title: "Normalize Audio Online Free: Even Out Loudness (LUFS)"
h1: "How to Normalize Audio So Every File Sounds Equally Loud"
description: "Normalize audio online for free. Set a lecture, song or podcast to -14, -16 or -23 LUFS or a -1 dB peak, check the new level and save as MP3, WAV or M4A."
date: "2026-12-15"
tool: "audio-normalizer"
tools: ["volume-booster", "audio-joiner", "audio-compressor", "audio-converter"]
faqs:
  - q: "What does normalize audio mean?"
    a: "It means changing the level of a file so it reaches a set target. With loudness normalization the target is how loud the whole file sounds, measured in LUFS. With peak normalization the target is the single loudest point, here -1 dB."
  - q: "Which LUFS should I use for YouTube or a podcast?"
    a: "Spotify says it plays tracks at -14 LUFS by default, and -14 LUFS is the level most often quoted for YouTube, so pick Streaming for videos and music. Apple asks for about -16 LKFS for podcasts, so pick Podcast for voice."
  - q: "Why is my result a little below the target?"
    a: "The limiter keeps the loudest moments at or below -1 dB. If your file has a sharp knock or clap, the limiter holds that back and the overall loudness can land a bit under the target. In our test a -14 LUFS target gave -14.9 LUFS."
  - q: "Is normalizing the same as increasing the volume?"
    a: "No. The Volume Booster adds a fixed amount of dB that you choose. The Audio Normalizer works out the change for you, so files that start at different levels all end up at the same level."
---

To normalize audio, open **[Audio Normalizer](/audio-normalizer/)**, click **Choose audio file** and pick your recording. Choose a target, such as **Streaming (-14 LUFS)** or **Podcast (-16 LUFS)**, click **Normalize**, listen to the result and download it as MP3, WAV or M4A. It is free, and the file is processed in your browser, so it is never uploaded.

## What normalizing audio actually does

Every recording comes out at a different level. A class recorded from the back bench is quiet, a song downloaded from one site is loud, and a voice note from another phone is somewhere in between. Normalizing brings each file to the same agreed level, so listeners don't have to keep changing the volume.

The tool can do it two ways:

- **Loudness normalization** measures how loud the whole file sounds to a person, in LUFS (Loudness Units relative to Full Scale). Closer to 0 means louder. This is how streaming apps compare songs.
- **Peak normalization** only looks at the single loudest moment and raises the file until that moment reaches -1 dB.

## Which target to pick

| Target in the tool | Level | Use it for | What the platform says |
|---|---|---|---|
| Streaming | -14 LUFS | YouTube videos, Spotify, reels, music | Spotify plays tracks at -14 LUFS by default. YouTube does not publish a number, but -14 LUFS is the level most often quoted. |
| Podcast | -16 LUFS | Podcasts, lectures, voice notes, audiobooks | Apple Podcasts asks for about -16 dB LKFS, within 1 dB, with peaks no higher than -1 dB. |
| Broadcast | -23 LUFS | TV and radio work | -23 LUFS is the EBU R128 level used by European broadcasters. |
| Peak | Loudest point at -1 dB | Clean files with no sudden knocks or claps | No loudness target, only the peak is set. |

Rules change, and a channel, college or client may ask for something else. If you are sending audio to a broadcaster, a course portal or a podcast host, check their current instructions first.

## How to normalize an audio file

![Audio Normalizer showing a quiet lecture at -28.1 LUFS, the Podcast target selected and the result at -16.8 LUFS with a peak of -1.0 dB](/guides/img/how-to-normalize-audio.webp)

1. Open **[Audio Normalizer](/audio-normalizer/)** in Chrome, Safari or any modern browser.
2. Click **Choose audio file**, or drop the file on the box. MP3, WAV, M4A, AAC, OGG, FLAC, WMA and audio from videos are accepted.
3. Under **Original** you see the waveform and a line like **Loudest peak -6.4 dB · Loudness -28.1 LUFS**. Note these two numbers.
4. Under **Target**, click **Streaming**, **Podcast**, **Broadcast** or **Peak**.
5. Click **Normalize**.
6. A second waveform appears under **Result: listen before you download**, with the new peak and loudness. Press play and listen.
7. Under **Save as**, pick the **Format** (MP3, WAV or M4A) and, for MP3 or M4A, the **Quality**. **192 kbps (high)** is set by default.
8. Click **Download MP3** (the button text changes with the format). The file name gets **-normalized** added to it.

To try another target, click it and press **Normalize** again.

## Worked example: one quiet lecture, four targets

We used a 30 second recording called **class-lecture.mp3** (470 KB, mono, 128 kbps). The speech is soft, and there is one sharp knock at 12 seconds, like a hand hitting the desk near the microphone. The tool measured **Loudest peak -6.4 dB** and **Loudness -28.1 LUFS**. Here is what each target gave:

| Target | Peak after | Loudness after | How it sounded |
|---|---|---|---|
| Streaming (-14 LUFS) | -1.0 dB | -14.9 LUFS | Loud and clear, like a YouTube video |
| Podcast (-16 LUFS) | -1.0 dB | -16.8 LUFS | Clear and comfortable for voice |
| Broadcast (-23 LUFS) | -1.3 dB | -23.0 LUFS | Louder than before but still soft |
| Peak (-1 dB) | -1.0 dB | -22.7 LUFS | Barely better, the knock held it back |

**Peak** only lifted the speech to -22.7 LUFS, because that one knock reached -1 dB long before the voice got loud enough. Loudness targets ignore single spikes, which is why they suit real recordings. The Streaming and Podcast results also landed about 0.8 to 0.9 LUFS under target. The limiter keeps every peak at or below -1 dB, so with a strong knock in the file the overall level stops slightly short. That is normal, and much better than distortion.

Each MP3 download was 704 KB, because the default quality is 192 kbps and our original was 128 kbps.

## Normalize on a phone

No app is needed. On Android, open the site in Chrome, tap **Choose audio file** and pick the recording from **Files** or **Audio**. On an iPhone, use Safari; the finished file is saved in the **Downloads** folder of the **Files** app. To fix a WhatsApp voice note, save it to your phone first and then pick that file.

## Common mistakes and fixes

| Problem | Fix |
|---|---|
| Different files still sound uneven | Normalize every file to the same target, for example all to -16 LUFS for a lecture series. |
| You picked Peak and the voice is still quiet | Switch to **Podcast** or **Streaming**. A single loud click is stopping peak normalization. |
| You only wanted it a little louder | Use the [Volume Booster](/volume-booster/) and choose the exact dB yourself. See [how to increase audio volume](/guides/how-to-increase-audio-volume/). |
| The normalized MP3 is bigger than the original | Pick **128 kbps** under **Quality** before downloading. |
| Songs joined together jump in volume | Normalize each one first, then follow [how to join audio files](/guides/how-to-join-audio-files/). |

Normalizing does not remove background noise or hum. It raises or lowers the whole file, so any hiss gets louder along with the voice.
