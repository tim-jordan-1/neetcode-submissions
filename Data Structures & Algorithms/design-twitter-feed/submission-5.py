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
        res = []

        heap = []

        # add user as an extra follower
        self.follows[userId].add(userId)
        
        # go through all the followers
        for followeeId in self.follows[userId]:

            # get the most recent tweet from each follower
            if self.msgs[followeeId]:
                index = len(self.msgs[followeeId]) - 1
                tweetId, time = self.msgs[followeeId][index]
                heap.append([time, tweetId, followeeId, index - 1])
        
        heapq.heapify_max(heap)


        while heap and len(res) < 10:
            time, tweetId, followeeId, index = heapq.heappop_max(heap)
            res.append(tweetId)

            if self.msgs[followeeId] and index >= 0:
                tweetId, time = self.msgs[followeeId][index]
                heapq.heappush_max(heap, [time, tweetId, followeeId, index - 1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
        
