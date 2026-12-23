# X-ray Image Enhancer

A simple Python program that compares basic image enhancement methods on an X-ray.

## How to run

```bash
pip install -r requirements.txt
python xray_enhancer.py your_image.png
```

It works with ordinary image files such as PNG or JPG (not DICOM) and saves `comparison.png`.

## Methods

Contrast stretching, histogram equalisation, median filtering, unsharp masking and inversion.

## Limitations

This is a learning project, not a diagnostic tool. Enhancement can exaggerate noise or hide subtle detail.

## Image source

Image: "Own work" by Stillwaterising, https://commons.wikimedia.org/wiki/User:Stillwaterising, licensed under [https://www.wikidata.org/wiki/Special:EntityPage/Q6938433].
