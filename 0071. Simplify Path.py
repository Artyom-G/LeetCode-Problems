# Time Complexity: O(m) (where m is # of dirs)
# Space Complexity: O(m)
# Approach: Stack
class Solution:
    def simplifyPath(self, path: str) -> str:
        dirs = path.split('/')
        stack = []
        for d in dirs:
            if d == "":
                continue
            elif d == "..":
                if len(stack) > 0:
                    stack.pop()
            elif d == ".":
                continue
            else:
                stack.append(d)
        return "/" + "/".join(stack)
