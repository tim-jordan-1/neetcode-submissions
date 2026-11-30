import heapq

class Twitter:

    def __init__(self):
        self.msgs = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.msgs[userId].append((tweetId, self.time))
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        followees = list(self.follows[userId])
        heap = self.msgs[userId]
        for id in followees:
            heap = heap + self.msgs[id]

        heap = heapq.nlargest(10, heap, lambda x: x[1])

        print(heap, [val for val, number in heap])

        return [val for val, number in heap]


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
        
