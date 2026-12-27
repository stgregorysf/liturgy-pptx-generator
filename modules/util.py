from dataclasses import dataclass

from modules import transliteration


@dataclass
class VersePair:
    reading_code: str  # e.g., "JHN 1:5"
    armenian_text: str
    niv_text: str
    # if true, this pair starts on a new, blank slide
    # any stuff before it is written to a previous slide
    first_on_slide: bool = False
    # if not set, the value of this is the transliteration
    # of armenian_text's characters
    transliterated_text: str | None = None

    def __post_init__(self):
        if self.transliterated_text is None:
            self.transliterated_text = transliteration.transliterate(
                self.armenian_text
            )
