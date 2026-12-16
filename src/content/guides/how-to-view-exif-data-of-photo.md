---
title: "View EXIF Data of a Photo: Date, Camera and Location"
h1: "How to View EXIF Data of a Photo: Date Taken, Camera and Location"
description: "See the hidden EXIF data in any photo for free: date taken, phone model, camera settings and GPS location. Works on phone and PC, no app or upload."
date: "2026-12-16"
tool: "exif-viewer"
tools: ["remove-exif-data", "heic-to-jpg", "compress-image", "resize-image"]
faqs:
  - q: "How can I see where a photo was taken?"
    a: "Open Photo Metadata Viewer on ZentaPDF and choose the photo. If it has GPS data, you will see a red Location found line with the coordinates and a see on map link that opens the spot in Google Maps."
  - q: "Why does my photo show no EXIF data?"
    a: "The data was probably removed before the file reached you. Photos sent as normal images on WhatsApp, screenshots and pictures saved from social media usually have little or no EXIF data left."
  - q: "Can I find the date a photo was taken?"
    a: "Yes, if the photo still has its EXIF data. Look at the Date taken row. It is shown in your browser's date format, so check whether the day or the month comes first."
  - q: "Is my photo uploaded to a server?"
    a: "No. The photo is read inside your browser on your own phone or computer, so it is not sent anywhere."
---

To view the EXIF data of a photo, open **[Photo Metadata Viewer](/exif-viewer/)**, click **Choose photos** and pick the picture. In a second you will see the phone or camera model, the date and time it was taken, the camera settings and, if it is there, the **GPS location** with a link to the map. It is free, works on a phone or computer and the photo stays on your device.

## What EXIF data is

When you take a photo, your phone saves some extra details inside the file along with the picture. This is called **EXIF data**, or photo metadata. You don't see it when you open the photo, but any EXIF viewer can read it.

People check it

- to find out when an old photo was really taken
- to see where a photo was taken, for example a property or site photo someone sent
- to check which phone or camera was used
- to make sure a photo has no location before they post it

## How to view EXIF data online

![Photo Metadata Viewer showing camera, date taken, settings and a red Location found line for one photo, and no metadata for a second photo](/guides/img/how-to-view-exif-data-of-photo.webp)

1. Open **[Photo Metadata Viewer](/exif-viewer/)** in Chrome, Edge, Firefox or Safari.
2. Click **Choose photos**, or drag photos into the box. You can add more than one. The box accepts JPG, PNG, WebP and HEIC photos.
3. Look at the line under the file name. A red **Location found** line means the photo has GPS data. A green **No GPS location in this photo** line means it does not.
4. Click **see on map** to open the location in Google Maps.
5. Read the table below it for the camera, date and settings. A line like **+ 7 more technical fields** means the file has more data than the table lists.
6. To check other photos, click **+ Add photos**. To clear the list, click **Start over**.

If you want a copy without this data, click **Remove all metadata** and then **Download clean photo**. Our guide on [removing EXIF data from photos](/guides/how-to-remove-exif-data-from-photos/) explains that part step by step.

## Worked example: reading a real result

We made a test photo with the same kind of data a phone saves and checked it with the tool. This is what it showed, and what each line means.

| Row in the tool | Value shown | What it means |
|---|---|---|
| Location found | 18.52017, 73.85675 | Latitude and longitude. This one is a spot in Pune |
| Camera make / model | samsung / Galaxy S23 | The phone that took the photo |
| Date taken | 10/5/2026, 6:42:10 PM | Date and time saved by the phone. Here the browser shows month first, so it is 5 October |
| Exposure (s) | 0.0083 | Shutter speed in seconds. 0.0083 is 1/120 of a second |
| Aperture (f/) | 1.8 | How wide the lens opened. A smaller number lets in more light |
| ISO | 50 | Light sensitivity. Low numbers mean bright light and less grain |
| Focal length (mm) | 5.4 | Real focal length of the small phone lens, not the "equivalent" number in phone adverts |
| Width / Height (px) | 4000 / 3000 | Size of the photo in pixels (12 megapixels) |

The second photo in the screenshot was a copy with its data already stripped, like what you usually get when a photo comes as a normal image on WhatsApp. For that one the tool showed **No hidden metadata found**.

## Why some photos show no EXIF data

If the tool says **No hidden metadata found** or **Only technical data found**, the data was never saved or was removed somewhere along the way. The usual reasons:

- WhatsApp and social media: photos sent as normal images on WhatsApp, and photos posted on most social apps, usually lose their EXIF data. A photo sent as a **document** on WhatsApp keeps the original file, so its data stays.
- Screenshots: a screenshot is not taken by the camera, so it has no camera settings or GPS.
- Location was off: if the camera app did not have location permission, the photo will have the date and camera details but no GPS.
- Edited or converted copies: some editing apps and converters do not keep metadata when they save a new file.

If you need the original details of a photo someone sent, ask for it as a document or by email.

## Other ways to see photo details

Your phone or computer can show some of this too. Menu names change a little between versions.

| Device | How to see the details | GPS shown? |
|---|---|---|
| Any phone or PC | [Photo Metadata Viewer](/exif-viewer/) | Yes, with map link |
| Windows | Right-click the photo, **Properties**, then the **Details** tab | Yes, as latitude and longitude |
| iPhone | Open the photo in Photos and swipe up, or tap the **i** button | Yes, as a small map |
| Android | Open the photo in Google Photos or Gallery and swipe up, or tap the three dots and **Details** | Yes, in most apps |
| Mac | Open in Preview, then **Tools** and **Show Inspector** | Yes, in a GPS tab when present |

The built-in options are fine for one photo. The online viewer is quicker when you have many photos to check.

## Can EXIF data be trusted?

EXIF data is a useful clue, not proof, because it can be wrong or changed:

- If the phone's date or time was set wrong, the **Date taken** will be wrong too.
- Apps exist that can edit the date, camera name or location inside a photo.
- Google Photos and some gallery apps may show a location they **estimated** or one added by hand, even when the file itself has no GPS data.

For a legal matter or an insurance claim, don't rely on EXIF data alone.

## Common problems

| Problem | What to do |
|---|---|
| The small preview of a HEIC photo is blank | Some browsers cannot show HEIC pictures, but the data is still read. To see and share the picture easily, convert it with [HEIC to JPG](/heic-to-jpg/) |
| "Some files were skipped because they are not images" | Only image files can be checked. Remove PDFs or videos from your selection |
| You want to share the photo safely | Remove the data with [Remove Photo Metadata](/remove-exif-data/), then [compress the photo](/compress-image/) if it is too big |
