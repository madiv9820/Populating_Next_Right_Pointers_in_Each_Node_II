
from typing import List, Optional
from node import Node

class BFS:
    @staticmethod
    def connect(root: Optional[Node]) -> Optional[Node]:

        # 🍃 An empty tree requires no connections.
        if root:
            # 🚦 Start BFS with the root node and a sentinel marking the level's end.
            queue: List[Node] = [root, None]

            while queue:
                # 📤 Process the next node in level-order traversal.
                currentNode: Node = queue.pop(0)

                if not currentNode:
                    # 🔄 The current level is complete.
                    # Stop if no nodes remain; otherwise, mark the next level's end.
                    if not queue:
                        break

                    queue.append(None)
                    continue

                # 🔗 Connect the current node to the next node in the queue.
                # The sentinel automatically makes the rightmost node point to None.
                currentNode.next = queue[0]

                # 🌱 Add existing children to the queue for the next level.
                if currentNode.left:
                    queue.append(currentNode.left)

                if currentNode.right:
                    queue.append(currentNode.right)

        # 🌳 Return the original root with all next pointers connected.
        return root
