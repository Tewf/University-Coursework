"""Questions 8 and 10: padding to size, and the JSON record."""
import json
import os

from PIL import Image

from image_dataset.mapping import write_mapping
from image_dataset.resizing import copy_and_resize, resize_with_padding


def test_landscape_image_is_padded_top_and_bottom():
    image = Image.new("RGB", (400, 200), (255, 255, 255))
    result = resize_with_padding(image, 100, 100)
    assert result.size == (100, 100)
    # Scaled to 100 x 50 and centred: black bands above and below, white middle.
    assert result.getpixel((50, 5)) == (0, 0, 0)
    assert result.getpixel((50, 95)) == (0, 0, 0)
    assert result.getpixel((50, 50)) == (255, 255, 255)


def test_copy_leaves_the_source_untouched(tmp_path):
    source = os.path.join(tmp_path, "source.jpg")
    target = os.path.join(tmp_path, "target.jpg")
    Image.new("RGB", (300, 120), (10, 200, 30)).save(source, "JPEG")
    before = open(source, "rb").read()
    copy_and_resize(source, target, 64, 48)
    assert open(source, "rb").read() == before
    with Image.open(target) as image:
        assert image.size == (64, 48)
        assert image.format == "JPEG"


def test_mapping_reads_back_equal(tmp_path):
    mapping = {"images/a/x.jpg": "test/image_00001.jpg"}
    path = write_mapping(mapping, str(tmp_path))
    assert os.path.basename(path) == "mapping.json"
    with open(path, encoding="utf-8") as file:
        assert json.load(file) == mapping
