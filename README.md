# `leetcode`

_Objective_: to solve the Neetcode 150 as drills for algorithmic problem solving for interviews, and for when I do COMP3821 and possibly get involved with competitive programming; and coding/reasoning skills I need for doing systems programming. 

(I have to say, in 2026 this seems rather quaint and old-fashioned to code by hand but I think even if I _were_ to get a LLM to generate code, I'd still need some way of quickly tellng if it was wrong, right? )

Main skills I am trying to drill 
1. Knowhow + heuristics of coming up with something that _might_ work. 
2. Can you prove your algorithm's correctness? 
3. (Eventually we need to move on to knowing about C++/implementation on hardware, but this is a separate issue, so I am just doing things in Python)

We'll come back to the original list. 

(See also separate document for recurring list of cutlery I find myself thinking about when solving these problems)



# Week 1: Sliding window 

| Problem | How to solve it | How to prove it | Timing | 
| --- | --- | --- | --- |
|https://leetcode.com/problems/longest-repeating-character-replacement/description/| Greedily try to extend the window to `s[i:j+1]`, without violating the invariant on it. <br><br>If adding `s[j]`, then the naive greedy solution is just to keep evicting at `i` until the invariant is recovered. <br><br> The invariant is that the window only requires $\leq k$ replacements. (EDIT: this is not greedy, you are bruteforcing endpoints) | `TODO: It's not apparent to me why this works` | |
|https://leetcode.com/problems/permutation-in-string/description/| Test every window end point. $O(1)$ hashtable trick with a `[0] * 26` array and using `ord()`||First pass incorrect algorithm: ~50mins (ran into indexing issues)| 

### Notes
~~I think some of this is actually a greedy algorithm.~~ It's not really greedy. What you're often doing is bruteforcing every possible window end, so this turns out to be $O(n)$ because there are $n$ end points. This is in fact how the proof works. 


You'll probably want to think about invariants you maintain on the window. 

# Week 2: Binary search 
| Problem | How to solve it | How to prove it | Timing | 
| --- | --- | --- | --- |
|https://leetcode.com/problems/binary-search/description/|Depends on whether you have inclusive or exclusive bounds`$[i, j]$ vs. $[i, j)$. This changes what you set as teh loop conition ($i < j$  because $j$ is never a valid index in first case vs. $i \leq j$ because referencing a single element array allows $[i, i]$.), and also changes what you do when updating $j$ (because in first case $j$ is inclusive, but in the second case it isn't)|`TODO`|Timing| 

### Notes 
Need to define your conventions carefully e.g. is the search space on $[i, j]$ or $[i, j)$? Since this will change how you update $j$ and set the loop condition.  