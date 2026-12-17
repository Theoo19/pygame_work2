from pygame import image, Surface, SRCALPHA

from .loaders import AssetLoader

__all__ = ["frames_from_image", "Images"]


def frames_from_image(filename, width, height, frame_count):
    """Load multiple surfaces from one image.

    :param filename: path to image
    :type filename: str
    :param width: width of one surface
    :type width: int
    :param height: height of one surface
    :type height: int
    :param frame_count: amount of surfaces to load from image
    :type frame_count: int
    :return: frame list
    :rtype: list of _Surface
    """
    image_frames = image.load(filename).convert_alpha()
    frames = list()
    img_width = image_frames.get_width()
    img_height = image_frames.get_height()

    if img_width == width:
        frame_count = min(frame_count, int(img_height / height))
        for y in range(frame_count):
            frame = Surface((width, height), SRCALPHA)
            frame.blit(frames, (0, -y * height))
            frames.append(frame)
    elif img_height == height:
        frame_count = min(frame_count, int(img_width / width))
        for x in range(frame_count):
            frame = Surface((width, height), SRCALPHA)
            frame.blit(frames, (-x * width, 0))
            frames.append(frame)
    else:
        for y in range(0, img_height, height):
            for x in range(0, img_width, width):
                frame = Surface((width, height), SRCALPHA)
                frame.blit(frames, (-x, -y))
                frames.append(frame)
                if len(frames) == frame_count:
                    break
            if len(frames) == frame_count:
                break
    return frames


Images = AssetLoader(lambda path: image.load(path).convert_alpha())
