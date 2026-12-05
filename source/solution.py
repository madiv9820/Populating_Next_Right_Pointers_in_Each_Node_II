from typing import Optional
from node import Node
from .approaches import BFS

class Solution:
    def connect(self, root: Optional[Node]) -> Optional[Node]:
        return BFS.connect(root)
