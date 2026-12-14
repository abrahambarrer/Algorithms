
def min_size(n, sample_road):
    sample_road.sort()

    neighborhood_sizes = []

    for i in range(2, n-1):
        left = (sample_road[i] + sample_road[i-1]) / 2
        right = (sample_road[i] + sample_road[i+1]) / 2
        neighborhood_sizes.append(right - left)

    return min(neighborhood_sizes)

def main():
    n = int(input())
    sample_road = []

    for i in range(n):
        sample_road.append(int(input()))

    print(min_size(n, sample_road))

if __name__ == '__main__':
    main()