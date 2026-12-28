class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        #How do you determine two words are neighbors, can compare everything manually as a bruteforce
        #Use a dictionary to map each patter to a list of all the matching words

        #Build the adjacenty map
        if endWord not in wordList:
            return 0

        adj = {}
        wordList.append(beginWord)
        for eachWord in wordList:
            for char in range(len(eachWord)):
                #Want to create a pattern
                pattern = eachWord[:char] + "*" + eachWord[char+1 :]
                if pattern not in adj:
                    adj[pattern] = []
                adj[pattern].append(eachWord)

        #Initialize BFS, what do you usually need, a queue, visisted set and a startingpoint
        queue = collections.deque()
        visited = set()

        #How do I know the starting point, we are given that
        distance = 1
        queue.append(beginWord)
        visited.add(beginWord)


        while queue:
            #Process the current level
            for i in range(len(queue)):
                word = queue.popleft()

                #Have we reached the destination
                if word == endWord:
                    #Return whatever the current distance
                    return distance

                #Find neighbor of the current word
                for j in range(len(word)):
                    pat = word[:j] + "*" + word[j+1:]

                    for eachnei in adj[pat]:
                        if eachnei not in visited:
                            visited.add(eachnei)
                            queue.append(eachnei)
            distance += 1



        return 0