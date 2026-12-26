from collections import defaultdict, deque
import heapq

class Twitter:

    def __init__(self):

        # userid : set(following)
        self.followMap = defaultdict(set)
        
        # userId : [(count, tweetId)]
        self.tweetMap = defaultdict(deque)

        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        # add tweet to the start of the queue
        self.tweetMap[userId].appendleft((self.count, tweetId))
        self.count += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []

        # the user follows himself
        self.followMap[userId].add(userId)

        # get the most recent tweet from each user
        tweets = []
        for followee in self.followMap[userId]:
            if self.tweetMap[followee]:
                count, tweetId = self.tweetMap[followee][0]
                heapq.heappush_max(tweets, (count, tweetId, followee, 1))
        
        MAX_TWEETS = 10

        while len(res) < MAX_TWEETS and tweets:
            _, tweetId, followee, index = heapq.heappop_max(tweets)
            res.append(tweetId)
            if index < len(self.tweetMap[followee]):
                count, tweetId = self.tweetMap[followee][index]
                heapq.heappush_max(tweets, (count, tweetId, followee, index+1))
        return res



    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
        
