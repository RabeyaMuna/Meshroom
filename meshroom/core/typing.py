import os
from typing import Union


# PathLike: A type that can be used to indicate a file system path.
PathLike = Union[os.PathLike, bytes, str]
