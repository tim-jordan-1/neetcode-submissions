class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # bottom up approach
        # DP(1)
        # DP(2) = 1 + DP(1)
        # DP(n) = coin in coins + DP (n - coin)
        # time complexity: n * amount where n = len(coins)

        dp_res = [-1] * (amount + 2)
        dp_res[0] = 0

        for val in range(1, amount + 1):
            options = []
            for coin in coins:
                b = val - coin
                if b == 0:
                    options.append(1)
                elif b > 0:
                    if dp_res[b] != -1:
                        options.append(1 + dp_res[b])
            if options:
                dp_res[val] = min(options)
            else:
                dp_res[val] = -1
        return dp_res[amount]



        def DP(n):

            # base condition
            if n == 0:
                dp_res[n] = 0
                return

            # iterate over each coin
            for coin in coins:
                # find complement value ofncoind
                b = amount - coin

                # if coin is exact amount, update dp_res with that value
                if b == 0:
                    dp_res[n] = coin
                    return
                
                # if coin is not exact amount, find DP of b + coin
                elif b > 0:
                    print(coin, b)
                    val = DP(b)
                    if val != -1:
                        dp_res[n] = coin + val
                        return
        DP(amount)
        return dp_res[amount]

        