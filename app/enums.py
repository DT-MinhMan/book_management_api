from enum import Enum


class BookStatus(str, Enum):
    READING = "Reading"
    FINISHED = "Finished"
    WISHLIST = "Wishlist"