def find_max(a, b):
    return max(a, b)

def knapsack(W, wt, val, n):

    dp = [[0 for _ in range(W + 1)]
          for _ in range(n + 1)]

    for i in range(n + 1):
        for w in range(W + 1):

            if i == 0 or w == 0:
                dp[i][w] = 0

            elif wt[i - 1] <= w:
                dp[i][w] = find_max(
                    val[i - 1] + dp[i - 1][w - wt[i - 1]],
                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][W]


def main():

    n = int(input("Enter number of items: "))

    print("Enter weights of items:")
    wt = list(map(int, input().split()))

    print("Enter values of items:")
    val = list(map(int, input().split()))

    W = int(input("Enter knapsack capacity: "))

    # Calculate maximum profit
    maxProfit = knapsack(W, wt, val, n)

    print("Maximum profit =", maxProfit)


# Step 4: Program Execution
if __name__ == "__main__":
    main()
