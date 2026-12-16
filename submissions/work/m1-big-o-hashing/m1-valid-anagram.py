def is_anagram(s, t):
    # Count each letter of s, then take away each letter of t.
  if "".join(sorted(s)) == "".join(sorted(t)) :
    return True
    
  return False


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
