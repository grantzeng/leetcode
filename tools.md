# Tools for solving algorithm problems by hand

> General know-how things I've observed myself thinking about when trying to solve an algorithmic problem. Sometimes, I feel like I only have a teaspoon in the drawer. This is a list of all the other tools I've come across. 


### Teaspoons

If it's an array, can you solve it in a single pass?

Designing loop invariants, maintaining loop invariants
- Classic problem is looking at binary search and how tricky it is to actually get right.

Trace your code on a small example 
- (I _know_ you don't like doing this and wish for some theoretical hammer to crack a problem but this is _useful_)
- You want examples that are **simple, yet characteristic** i.e. on some input space, you have some representative inputs of the equivalance classes of inputs. 
- I guess this also reminds me of QuickCheck in Haskell where it tries to find a smallest possible input that demonstrates what went wrong? 

Everyone hates thinking about edge cases. My mind tends to want to define them out of existence in the first place
- Can you _write_ your code, s.t. you don't _have_ to make exceptions for edge cases. 

Try the dumbest thing that could possibly work first, before anything else. 


### Hammers 
> Basically this is the algorithm design patterns from 3121

Try a greedy algorithm first. 
- "Greedable" =  throwing away candidates won't somehow rule out the optimum/you haven't path constrained yourself by discarding something. 
- The "greedy choice" I tend to think of as the "least opportunity cost choice" 

If's dynamic programming: `SRTBOT` 
- Typically I find myself having to design the top-down program first, before getting the faster bottom up (faster bottom up is just solving the problems in topological sorted order on the dependency graph of subproblems)

`TODO: add more patterns`

### Reasoning about loop indexing 
Ideally, you would try to find an abstraction that lets you avoid having to do this by hand, because it's very error prone. (e.g. in C++, you have STL algorithms, or in Python you have some functional programming constructs). 

Unfortunately, sometimes you can't. 

`TODO: Look up how to reason about indexing to get it correct and make notes here`


### Other showerthoughts 

Start with a correct but bad/inefficient algorithm, then improve it. 

For the bruteforce solution, combinatorics I find quite helpful to enumerate the search space. Since $\displaystyle \binom{n}{k} = \Theta(n^k)$ this also show just _how bad_ problems are when you try to bruteforce. 
> - This being said, I have heard that in operations research where you have mathematical programs, often this doesn't really matter as long as your input size is "small enough" to beat the combinatorial explosion. 
> - A mathematical program is like the OG bruteforce solution? e.g. SSSP could be solved as a LP, but Dijkstra is faster, obviously.  

If you have a frequency table use either `collections.Counter` or if only 26 letters, you can just use an array of size 26 (so it's `O(1)` in size)

If you are trying to traverse a grid, thinking of this in terms of a vector often helps r e.g. adding a vector `(dx, dy)` to current position `(x, y)` helps.  