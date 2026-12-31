class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        sp, tp = 0, 0
        while sp < len(s) and tp < len(t):
            if s[sp] == t[tp]:
                sp += 1
                tp += 1
            else:
                sp += 1
        return len(t) - tp

"""
coaching
        s
coding
  t

abcde
 s
a
 t

z
 s
abcde
t
"""