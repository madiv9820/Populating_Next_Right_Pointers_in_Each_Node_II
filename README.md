# [🌳 The Neighbourhood Connection – Linking Every Level! 🔗](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/description/?envType=study-plan-v2&envId=top-interview-150)

### 📖 The Story

Imagine students standing in different rows, where everyone wants to hold hands with the person immediately to their right! 🤝 But some rows have missing students, making the arrangement a little tricky.

### 🎯 The Challenge

Given a binary tree, connect each node to its immediate right neighbour at the same level using its `next` pointer. If no right neighbour exists, point it to `NULL` (`None`). Every connection must work, even when the tree has missing children! 🔗

#### 🧪 Examples

- **The Incomplete Tree 🌿** <br>
    ![](https://assets.leetcode.com/uploads/2019/02/15/117_sample.png)
    - **Input :** `root = [1,2,3,4,5,null,7]`
    - **Output :** `[1,#,2,3,#,4,5,7,#]`
    - **Explanation :** Connect nodes horizontally at each level. # marks the end of each level.

- **The Empty Tree 🍃**
    - **Input :** `root = []`
    - **Output :** `[]`
    - **Explanation :** No nodes exist, so no connections are needed.

#### 📌 Constraints

- **Number of nodes:** `[0, 6000]`.
- **Node values:** `-100 <= Node.val <= 100`.

#### 🚀 Follow-up
- Can you solve it using **O(1) auxiliary space**?
- Recursive solutions are acceptable; implicit stack space is excluded.

---
