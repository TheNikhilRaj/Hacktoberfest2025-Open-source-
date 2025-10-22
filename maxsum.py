def maxSum(arr):
    n = len(arr)

    # Initialize result
    res = -float('inf')

    # Consider rotation beginning with i
    # for all possible values of i.
    for i in range(n):

        # Initialize sum of current rotation
        sum = 0

        # Compute sum of all values
        for j in range(n):

            # compute the rotated index
            index = (i + j) % n
            sum += j * arr[index]

        # Update the maximum value
        res = max(res, sum)

    return res

if __name__ == "__main__":
    arr = [8, 3, 1, 2]
    print(maxSum(arr))
